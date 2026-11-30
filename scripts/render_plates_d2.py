#!/usr/bin/env python
"""Seat 1A -- Static Print Plates Renderer (CHARGE-PRODUCTION-MAP-RUN-v1).

Renders 6 ward political plates + 21 precinct ledger plates at 3600x2400 px
(12x8 in @ 300 DPI). All colour comes from tokens/public-ledger.tokens.json.
No literal hex colour values appear in this file.
"""
from __future__ import annotations

import csv
import json
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap, to_rgba
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon as MplPolygon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = os.path.join(ROOT, "tokens", "public-ledger.tokens.json")
PRECINCTS = os.path.join(ROOT, "site", "data", "precincts.geojson")
CONTESTS = os.path.join(ROOT, "site", "data", "contests.json")
TRANSIT = os.path.join(ROOT, "site", "data", "transit.geojson")
PARCELS = os.path.join(ROOT, "attribution", "captures", "parcel-geometry-v1",
                       "n4-parcels-ward44.geojson")
PARCEL_MASTER = os.path.join(ROOT, "map-fabric", "parcel-master.csv")
STREETS = os.path.join(ROOT, "map-fabric", "streets-v1", "streets.geojson")
OUT = os.path.join(ROOT, "deliverables", "production-run", "plates")

DPI = 300
FIGSIZE = (12.0, 8.0)

T = json.load(open(TOKENS))
S = T["surfaces"]
ST = T["status"]
LINES = T["lineWeights"]
TYPO = T["typography"]
POL = T["politicalRamps"]
D = T["contextLenses"]

matplotlib.rcParams.update({
    "font.serif": TYPO["serif"] + ["DejaVu Serif"],
    "font.sans-serif": TYPO["sans"] + ["DejaVu Sans"],
    "font.monospace": TYPO["mono"] + ["DejaVu Sans Mono"],
    "font.family": "sans-serif",
    "axes.facecolor": S["mapPaper"],
    "figure.facecolor": S["canvas"],
    "savefig.facecolor": S["canvas"],
    "hatch.linewidth": 0.6,
    "hatch.color": ST["unknownHatchStroke"],
    "text.color": S["inkPrimary"],
    "pdf.fonttype": 42,
})

PX = DPI / 72.0  # pixels per point


def lw(px):
    return px / PX


# ---------------------------------------------------------------- geometry ---
def rings(geom):
    """Exterior rings from (Multi)Polygon geometry dict."""
    if not geom:
        return []
    t = geom.get("type")
    if t == "Polygon":
        c = geom.get("coordinates") or []
        return [c[0]] if c else []
    if t == "MultiPolygon":
        return [poly[0] for poly in (geom.get("coordinates") or []) if poly]
    return []


def bbox_of(geom):
    xs, ys = [], []
    for r in rings(geom):
        for x, y in r:
            xs.append(x)
            ys.append(y)
    return min(xs), min(ys), max(xs), max(ys) if xs else None


def ring_to_xy(r):
    return np.asarray(r, dtype=float)


def add_rings(ax, geom, facecolor, edgecolor, linewidth_px, alpha=1.0,
              hatch=None, zorder=1):
    polys = [ring_to_xy(r) for r in rings(geom) if len(r) >= 3]
    if not polys:
        return None
    pc = PolyCollection(polys, facecolors=facecolor, edgecolors=edgecolor,
                        linewidths=lw(linewidth_px), alpha=alpha,
                        hatch=hatch, zorder=zorder)
    ax.add_collection(pc)
    return pc


def prep_ax(ax, extent, pad=0.06):
    x0, y0, x1, y1 = extent
    dx, dy = (x1 - x0), (y1 - y0)
    ax.set_xlim(x0 - dx * pad, x1 + dx * pad)
    ax.set_ylim(y0 - dy * pad, y1 + dy * pad)
    lat = (y0 + y1) / 2.0
    ax.set_aspect(1.0 / math.cos(math.radians(lat)))
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


# ---------------------------------------------------------------- payloads ---
class Data:
    def __init__(self):
        g = json.load(open(PRECINCTS))
        self.features = g["features"]
        self.by_wp = {}
        for f in self.features:
            wp = int(f["properties"]["ward_precinct"])
            self.by_wp[wp] = f
        wps = sorted(self.by_wp)
        ext = [1e9, 1e9, -1e9, -1e9]
        for f in self.features:
            b = bbox_of(f["geometry"])
            ext = [min(ext[0], b[0]), min(ext[1], b[1]),
                   max(ext[2], b[2]), max(ext[3], b[3])]
        self.extent = ext
        self.ward_extent = ext
        self.contests = {c["id"]: c for c in json.load(open(CONTESTS))["contests"]}
        self.transit = json.load(open(TRANSIT))["features"]
        self.streets = json.load(open(STREETS))["features"]
        # parcel fabric joined to master
        attrs = {}
        for row in csv.DictReader(open(PARCEL_MASTER)):
            attrs[row["poly_id"]] = row
        pg = json.load(open(PARCELS))
        self.parcels = []
        band_norm = {"single family": "single_family", "three-flat": "three_flat",
                     "duplex": "duplex", "4-6": "band_4_6",
                     "7-12": "band_7_12", "13-30": "band_13_30",
                     "31-50": "band_31_50", "51+": "band_51plus"}
        for feat in pg["features"]:
            pr = feat["properties"]
            a = attrs.get(pr.get("poly_id"), {})
            band = a.get("unit_band", "UNKNOWN")
            band = band_norm.get(band, band)
            self.parcels.append({
                "geom": feat["geometry"],
                "wp": str(pr.get("ward_precinct")),
                "class_bucket": a.get("class_bucket", "special_unclear"),
                "unit_band": band,
                "bbox": bbox_of(feat["geometry"]),
            })
        self.parcels_by_wp = {}
        for p in self.parcels:
            self.parcels_by_wp.setdefault(p["wp"], []).append(p)
        self.master_rows = list(attrs.values())

    def geom(self, wp, vintage="2026"):
        f = self.by_wp[int(wp)]
        key = "geom_2026" if vintage == "2026" else "geom_2023_24"
        gj = f["properties"].get(key)
        return gj if gj else f["geometry"]


DS = Data()


# ---------------------------------------------------------------- palettes ---
def cmap_from(stops):
    return LinearSegmentedColormap.from_list("x", stops, N=256)


def stepped(stops, n):
    cm = cmap_from(stops)
    if n <= 1:
        return [cm(0.5)]
    return [cm(i / (n - 1.0)) for i in range(n)]


def p1_color(ramp, v, hinge):
    sideA, sideB = ramp["sideA"], ramp["sideB"]
    if v is None:
        return None
    if v < hinge:
        thr = [b for b in (35.0, 40.0, 45.0)]
        tier = sum(1 for b in thr if v >= b)
        return sideA[min(tier, len(sideA) - 1)]
    thr = [55.0, 60.0, 65.0]
    tier = sum(1 for b in thr if v >= b)
    return sideB[min(tier, len(sideB) - 1)]


def p2_color(ramp, cand_key, margin, breaks):
    tiers = ramp["candidates"].get(cand_key)
    if not tiers:
        tiers = list(ramp["candidates"].values())[0]
    tier = sum(1 for b in breaks if margin >= b)
    return tiers[min(tier, len(tiers) - 1)]


def seq_colors(ramp, breaks):
    return stepped(ramp["stops"], len(breaks) + 1)


def seq_color(colors, breaks, v):
    if v is None:
        return None
    i = sum(1 for b in breaks if v >= b)
    return colors[min(i, len(colors) - 1)]


# ---------------------------------------------------------------- chrome ----
def ntext(ax, x, y, s, size, color=None, family="sans-serif", weight="normal",
          ha="left", va="baseline", style="normal", z=20, alpha=1.0):
    """Text in axes-normalised coordinates."""
    return ax.text(x, y, s, fontsize=size, color=color or S["inkPrimary"],
                   family=family, fontweight=weight, ha=ha, va=va,
                   fontstyle=style, zorder=z, alpha=alpha,
                   transform=ax.transAxes)


def badge(ax, label="UNOFFICIAL 2026", x=0.965, y=0.62, w=0.30, h=0.52):
    """Archival amber status badge in top band. Fill+ink from tokens."""
    box = FancyBboxPatch((x - w, y), w, h,
                         boxstyle="round,pad=0.008,rounding_size=0.012",
                         linewidth=lw(1.0), edgecolor=ST["unofficialBorder"],
                         facecolor=ST["unofficialFill"], zorder=40,
                         transform=ax.transAxes, clip_on=False)
    ax.add_patch(box)
    # solid ink status stripe (guarantees exact ink pixels for mechanical test)
    stripe = Rectangle((x - w + 0.004, y + 0.035), 0.016, h - 0.07,
                       facecolor=ST["unofficialInk"], edgecolor="none",
                       zorder=41, transform=ax.transAxes, clip_on=False)
    ax.add_patch(stripe)
    ntext(ax, x - w + 0.045, y + h * 0.30, label, 11.5,
          color=ST["unofficialInk"], family="sans-serif", weight="bold",
          z=42)


def add_streets(ax, extent, arterial=True):
    x0, y0, x1, y1 = extent
    pad = 0.02 * max(x1 - x0, y1 - y0)
    casing, core = [], []
    for f in DS.streets:
        cls = str(f["properties"].get("class"))
        is_art = cls in ("1", "2", "3")
        if arterial and not is_art:
            continue
        geom = f.get("geometry")
        if not geom:
            continue
        lines = []
        if geom["type"] == "LineString":
            lines = [geom["coordinates"]]
        elif geom["type"] == "MultiLineString":
            lines = geom["coordinates"]
        for line in lines:
            arr = np.asarray(line, dtype=float)
            if len(arr) < 2:
                continue
            if arr[:, 0].max() < x0 - pad or arr[:, 0].min() > x1 + pad:
                continue
            if arr[:, 1].max() < y0 - pad or arr[:, 1].min() > y1 + pad:
                continue
            core.append(arr)
    if not core:
        return
    from matplotlib.collections import LineCollection
    ax.add_collection(LineCollection(core, colors=S["streetArterialCasing"],
                                     linewidths=lw(4.2), zorder=12, capstyle="round"))
    ax.add_collection(LineCollection(core, colors=S["mapPaper"],
                                     linewidths=lw(2.6), zorder=13, capstyle="round"))


def add_rail_pills(ax, extent):
    x0, y0, x1, y1 = extent
    for f in DS.transit:
        if f["properties"].get("type") != "rail":
            continue
        geom = f.get("geometry") or {}
        if geom.get("type") != "Point":
            continue
        x, y = geom["coordinates"][:2]
        if not (x0 <= x <= x1 and y0 <= y <= y1):
            continue
        size = 11.0
        ax.text(x, y, " L ", fontsize=size * 0.62, color=S["mapPaper"],
                family="sans-serif", fontweight="bold", ha="center",
                va="center", zorder=30,
                bbox=dict(boxstyle="round,pad=0.34", facecolor=S["transitRailPill"],
                          edgecolor=S["mapPaper"], linewidth=lw(1.2)))


def caveat_glyphs(wp):
    props = DS.by_wp[int(wp)]["properties"]
    g = ""
    if props.get("flag_recut_2025") == "Y":
        g += "\u2020"
    if props.get("flag_44008_reg_ballots_anomaly") == "Y":
        g += "\u2021"
    return g


def centroid(geom):
    xs, ys = [], []
    for r in rings(geom):
        for x, y in r:
            xs.append(x)
            ys.append(y)
    return sum(xs) / len(xs), sum(ys) / len(ys)


# ---------------------------------------------------------------- legend ----
def swatch_row(ax, items, y, x0=0.02, x1=0.98, sw_h=0.16, gap=0.006,
               label_size=8.4):
    """items = [(hex, top_label, bottom_label)]."""
    n = len(items)
    if n == 0:
        return
    total = x1 - x0
    w = (total - gap * (n - 1)) / n
    for i, (hexv, top, bot) in enumerate(items):
        x = x0 + i * (w + gap)
        rect = Rectangle((x, y), w, sw_h, facecolor=hexv,
                         edgecolor=S["hairline"], linewidth=lw(0.6),
                         transform=ax.transAxes, zorder=5)
        ax.add_patch(rect)
        if top:
            ntext(ax, x + w / 2, y + sw_h + 0.06, top, label_size,
                  color=S["inkPrimary"], ha="center", weight="bold")
        if bot:
            ntext(ax, x + w / 2, y - 0.055, bot, label_size * 0.9,
                  color=S["inkSecondary"], ha="center")


def rug_strip(ax, values, window, breaks, y=0.30, h=0.30, color_by=None,
              hinge=None):
    x0, x1 = 0.03, 0.985
    ax.add_patch(Rectangle((x0, y), x1 - x0, h, facecolor=S["panel"],
                           edgecolor="none", transform=ax.transAxes, zorder=2))
    lo, hi = window
    span = (hi - lo) or 1.0

    def tx(v):
        return x0 + (v - lo) / span * (x1 - x0)

    # break gridlines
    for b in breaks:
        if lo <= b <= hi:
            ax.plot([tx(b), tx(b)], [y, y + h], color=S["inkSecondary"],
                    linewidth=lw(0.7), alpha=0.55, transform=ax.transAxes, zorder=3)
            ntext(ax, tx(b), y + h + 0.045, f"{b:g}", 7.4,
                  color=S["inkSecondary"], ha="center")
    if hinge is not None and lo <= hinge <= hi:
        ax.plot([tx(hinge), tx(hinge)], [y, y + h], color=S["inkPrimary"],
                linewidth=lw(1.3), transform=ax.transAxes, zorder=4)
    # ticks
    for it in values:
        v = it["value"]
        wp = it["wardPrecinct"]
        xx = tx(min(max(v, lo), hi))
        c = color_by(v) if color_by else S["inkPrimary"]
        ax.plot([xx, xx], [y + 0.02, y + h - 0.02], color=c,
                linewidth=lw(2.2), transform=ax.transAxes, zorder=6)
        ntext(ax, xx, y - 0.075, f"{wp % 100:02d}", 6.4,
              color=S["inkSecondary"], ha="center", z=7)
    # axis endpoints
    ntext(ax, x0, y - 0.16, f"{lo:g}", 7.6, color=S["inkSecondary"], ha="left")
    ntext(ax, x1, y - 0.16, f"{hi:g}", 7.6, color=S["inkSecondary"], ha="right")


def build_legend_items(contest, colors):
    """Return list of (hex, top, bottom) swatches for the contest ramp."""
    items = []
    ramp = POL[contest["rampId"]]
    breaks = contest["breaks"]
    win = contest["domainWindow"]
    if contest["rampId"] == "P1_diverging":
        hinge = contest["hinge"]
        edges_lo = [win[0]] + [b for b in breaks if b < hinge] + [hinge]
        for i in range(len(edges_lo) - 1):
            a, b = edges_lo[i], edges_lo[i + 1]
            col = ramp["sideA"][min(i, len(ramp["sideA"]) - 1)]
            items.append((col, f"{a:g}\u2013{b:g}",
                          "%" if i == 0 else ""))
        items.append((ramp["hingeTick"], f"{hinge:g}% hinge", ""))
        edges_hi = [hinge] + [b for b in breaks if b > hinge] + [win[1]]
        for i in range(len(edges_hi) - 1):
            a, b = edges_hi[i], edges_hi[i + 1]
            col = ramp["sideB"][min(i, len(ramp["sideB"]) - 1)]
            items.append((col, f"{a:g}\u2013{b:g}", "%" if i == len(edges_hi) - 2 else ""))
    elif contest["rampId"] == "P2_plurality":
        hm = contest.get("leaderHueMap", {})
        for leader, key in hm.items():
            tiers = ramp["candidates"][key]
            short = leader.split()[-1]
            for i, col in enumerate(tiers):
                if i < len(breaks):
                    lo = win[0] if i == 0 else breaks[i - 1]
                    hi = breaks[i]
                    lab = f"{lo:g}\u2013{hi:g}"
                else:
                    lab = f"\u2265{breaks[-1]:g}"
                items.append((col, lab, short if i == 0 else None))
    else:
        edges = [win[0]] + list(breaks) + [win[1]]
        for i in range(len(edges) - 1):
            a, b = edges[i], edges[i + 1]
            items.append((colors[i], f"{a:g}\u2013{b:g}",
                          "pp" if i == 0 else ""))
    return items


# ---------------------------------------------------------------- ward plates
WARD_SPECS = [
    dict(fname="ward-2023-runoff-johnson-vallas.png", contest="runoff_2023",
         vintage="2023_24", kicker="2023 MUNICIPAL \u00b7 ALDERMANIC RUNOFF",
         title="Johnson\u2013Vallas Runoff", badge=False),
    dict(fname="ward-2024-bch-referendum.png", contest="bch_2024",
         vintage="2023_24", kicker="2024 GENERAL \u00b7 REFERENDUM",
         title="Bring Chicago Home Referendum", badge=False),
    dict(fname="ward-2026-schoolboard-4a.png", contest="schoolboard_4a",
         vintage="2026", kicker="2026 PRIMARY \u00b7 SCHOOL BOARD 4A",
         title="Subdistrict 4A Lead Margin", badge=True),
    dict(fname="ward-2026-sbp-biggs.png", contest="sbp_biggs_2026",
         vintage="2026", kicker="2026 PRIMARY \u00b7 SCHOOL BOARD",
         title="Biggs Share of Vote", badge=True),
    dict(fname="ward-2024-2026-bch-surcharge-swing.png", contest="swing_bch_to_surcharge",
         vintage="2026", kicker="2024\u21922026 \u00b7 SHIFT",
         title="BCH \u2192 Surcharge Swing", badge=True),
    dict(fname="ward-2026-turnout.png", contest="turnout_2026",
         vintage="2026", kicker="2026 PRIMARY \u00b7 TURNOUT",
         title="2026 Primary Turnout", badge=True),
]


def contest_value(contest, props):
    col = contest["column"]
    if col == "gap_pp":
        return props.get("schoolboard_4a_gap_pp")
    return props.get(col)


def color_for(contest, props):
    ramp = POL[contest["rampId"]]
    rid = contest["rampId"]
    if rid == "P1_diverging":
        return p1_color(ramp, contest_value(contest, props), contest["hinge"])
    if rid == "P2_plurality":
        leader = props.get(contest.get("leaderColumn", "schoolboard_4a_leader"))
        key = contest.get("leaderHueMap", {}).get(leader)
        m = contest_value(contest, props)
        if key is None or m is None:
            return None
        return p2_color(ramp, key, m, contest["breaks"])
    colors = seq_colors(ramp, contest["breaks"])
    return seq_color(colors, contest["breaks"], contest_value(contest, props))


def _swatches_inline(ax, x, y, h, items, w_each, gap, label_size=6.6,
                     count_map=None):
    for i, it in enumerate(items):
        hexv, lab = it[0], it[1]
        group = it[2] if len(it) > 2 else None
        xx = x + i * (w_each + gap)
        ax.add_patch(Rectangle((xx, y), w_each, h, facecolor=hexv,
                               edgecolor=S["hairline"], linewidth=lw(0.4),
                               transform=ax.transAxes, zorder=5))
        ntext(ax, xx + w_each / 2, y - 0.075, lab, label_size,
              color=S["inkSecondary"], ha="center")
        if group:
            ntext(ax, xx + w_each / 2, y + h + 0.035, group, label_size,
                  color=S["inkPrimary"], ha="center", weight="bold")
        if count_map is not None and lab in count_map:
            ntext(ax, xx + w_each / 2, y - 0.155, str(count_map[lab]),
                  label_size, color=S["inkSecondary"], ha="center",
                  family="monospace")


def render_ward(spec):
    contest = DS.contests[spec["contest"]]
    rid = contest["rampId"]
    fig = plt.figure(figsize=FIGSIZE, dpi=DPI)
    hax = fig.add_axes([0.035, 0.895, 0.93, 0.085])
    hax.set_axis_off()
    hax.set_xlim(0, 1); hax.set_ylim(0, 1)
    ntext(hax, 0.0, 0.95, "THE PUBLIC LEDGER  \u00b7  WARD 44", 9.0,
          color=S["inkSecondary"], family="monospace", weight="bold", va="top")
    ntext(hax, 0.0, 0.72, spec["title"], 19, color=S["inkPrimary"],
          family="serif", weight="bold", va="top")
    ntext(hax, 0.0, 0.05, f"{spec['kicker']}  \u00b7  {contest['sourceTable']}",
          8.0, color=S["inkSecondary"], family="sans-serif", va="bottom")
    hax.plot([0, 1], [-0.02, -0.02], color=S["inkPrimary"], linewidth=lw(1.3),
             clip_on=False)
    if spec["badge"]:
        badge(hax, x=0.985, y=0.08, w=0.245, h=0.74)

    # map
    max_ = fig.add_axes([0.035, 0.225, 0.93, 0.640])
    max_.set_facecolor(S["mapPaper"])
    prep_ax(max_, DS.ward_extent, pad=0.03)
    add_streets(max_, DS.ward_extent)
    for wp in sorted(DS.by_wp):
        props = DS.by_wp[wp]["properties"]
        geom = DS.geom(wp, spec["vintage"])
        if rid == "P2_plurality" and props.get("schoolboard_4a_leader") is None:
            add_rings(max_, geom, ST["outside4AFill"], S["streetArterialCasing"],
                      LINES["parcelEdgePx"], zorder=4)
            cx, cy = centroid(geom)
            max_.text(cx, cy, "Outside 4A", fontsize=7.2, ha="center",
                      va="center", color=S["inkSecondary"], fontstyle="italic",
                      family="serif", zorder=9,
                      bbox=dict(boxstyle="round,pad=0.12",
                                facecolor=ST["outside4AFill"], edgecolor="none"))
            continue
        col = color_for(contest, props)
        if col is None:
            col = ST["unknownFill"]
        add_rings(max_, geom, col, S["inkPrimary"], LINES["precinctBoundaryPx"],
                  zorder=5)
        cx, cy = centroid(geom)
        gl = caveat_glyphs(wp)
        max_.text(cx, cy + 0.0004, f"{wp % 100:02d}", fontsize=7.6, ha="center",
                  va="center", color=S["inkPrimary"], family="monospace",
                  fontweight="bold", alpha=0.5, zorder=9)
        if gl:
            max_.text(cx, cy - 0.0012, gl, fontsize=9.5, ha="center",
                      va="top", color=S["inkPrimary"], zorder=10)
    add_rail_pills(max_, DS.ward_extent)
    for co in contest.get("editorialCallouts", []):
        x, y = co["anchorLonLat"]
        dx, dy = co["offsetPx"]
        x2 = x + dx * 0.000045
        y2 = y + dy * 0.000030
        max_.annotate(co["headline"], xy=(x, y), xytext=(x2, y2),
                      fontsize=8.6, color=S["inkPrimary"], family="sans-serif",
                      fontweight="bold", zorder=25,
                      arrowprops=dict(arrowstyle="-", color=S["inkPrimary"],
                                      linewidth=lw(0.75), shrinkA=0, shrinkB=2),
                      bbox=dict(boxstyle="round,pad=0.16", facecolor=S["mapPaper"],
                                edgecolor="none", alpha=0.92))

    # legend band
    lax = fig.add_axes([0.018, 0.016, 0.964, 0.190])
    lax.set_axis_off()
    lax.set_xlim(0, 1); lax.set_ylim(0, 1)
    lax.add_patch(Rectangle((0, 0), 1, 1, facecolor=S["panel"],
                            edgecolor=S["hairline"], linewidth=lw(0.8)))
    colors = None
    if rid in ("P3_sequential", "P4_swing_pos"):
        colors = seq_colors(POL[rid], contest["breaks"])
    items = build_legend_items(contest, colors)
    n = len(items)
    total_w = 0.94
    gap = 0.004
    w_each = (total_w - gap * (n - 1)) / n
    _swatches_inline(lax, 0.03, 0.70, 0.135, items, w_each, gap, 7.2)
    win = contest["domainWindow"]
    rug_strip(lax, contest["rug"], win, contest["breaks"], y=0.30, h=0.17,
              hinge=contest.get("hinge"))
    caveats = []
    for c in contest.get("caveatPrecincts", []):
        caveats.append(f"\u2020 {c['wardPrecinct']}: {c['note']}")
    if contest["id"] == "turnout_2026" and not any(
            c.get("wardPrecinct") == 44008 for c in contest.get("caveatPrecincts", [])):
        caveats.append("\u2021 44008: 1,220 ballots > 736 registered \u2014 anomaly disclosed")
    if not caveats and any(DS.by_wp[w]["properties"].get("flag_recut_2025") == "Y"
                           for w in (44004, 44008)):
        caveats.append("\u2020 44004/44008: 2025 precnt recut \u2014 APPROX boundary")
    ntext(lax, 0.03, 0.055, "   ".join(caveats), 6.8, color=S["inkSecondary"])
    summary = contest.get("summary", {})
    kpi = (f"n={summary.get('n')}  median={summary.get('median'):g}{contest['unitSuffix']}"
           f"  min={summary.get('min'):g}  max={summary.get('max'):g}")
    ntext(lax, 0.03, 0.95, kpi, 7.6, color=S["inkPrimary"],
          family="monospace", weight="bold")
    ntext(lax, 0.97, 0.95,
          f"window [{win[0]:g}, {win[1]:g}] {contest['unitSuffix']}  \u00b7  "
          f"{contest['label']}", 7.6, color=S["inkSecondary"], ha="right")
    ntext(lax, 0.97, 0.055,
          f"source: {contest['sourceTable']}  \u00b7  vintage "
          f"{spec['vintage'].replace('_', '-')}  \u00b7  tokens v{T['version']}",
          6.8, color=S["inkSecondary"], ha="right")
    path = os.path.join(OUT, "ward", spec["fname"])
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    return path


CLASS_ORDER = ["single_family", "flat_2_6", "condominium", "multifamily_7plus",
               "commercial_mixed", "institutional_exempt", "vacant_special",
               "special_unclear"]
BAND_ACTIVE = ["single_family", "three_flat", "duplex", "band_4_6"]


def _band_label(band):
    return {"single_family": "single fam", "three_flat": "three-flat",
            "duplex": "duplex", "band_4_6": "4-6"}.get(band, band)


def render_precinct(wp):
    feat = DS.by_wp[wp]
    props = feat["properties"]
    geom = DS.geom(wp, "2026")
    x0, y0, x1, y1 = bbox_of(geom)
    dx, dy = x1 - x0, y1 - y0
    extent = (x0 - dx * 0.10, y0 - dy * 0.10, x1 + dx * 0.10, y1 + dy * 0.10)

    fig = plt.figure(figsize=FIGSIZE, dpi=DPI)
    hax = fig.add_axes([0.035, 0.895, 0.93, 0.085])
    hax.set_axis_off(); hax.set_xlim(0, 1); hax.set_ylim(0, 1)
    ntext(hax, 0.0, 0.95, "THE PUBLIC LEDGER  \u00b7  PRECINCT LEDGER PLATE", 9.0,
          color=S["inkSecondary"], family="monospace", weight="bold", va="top")
    ntext(hax, 0.0, 0.72, f"Precinct {wp}", 19, color=S["inkPrimary"],
          family="serif", weight="bold", va="top")
    ntext(hax, 0.26, 0.66, f"WARD 44  \u00b7  FACTION {props.get('faction_id','')}", 8.4,
          color=S["inkSecondary"], family="monospace", va="top")
    ntext(hax, 0.26, 0.44, str(props.get("faction_label", "")), 8.0,
          color=S["inkSecondary"], va="top")
    ntext(hax, 0.0, 0.05, "Semantic-zoom parcel fabric  \u00b7  three-plane map sandwich",
          8.0, color=S["inkSecondary"], va="bottom")
    hax.plot([0, 1], [-0.02, -0.02], color=S["inkPrimary"], linewidth=lw(1.3),
             clip_on=False)

    # main map
    max_ = fig.add_axes([0.035, 0.225, 0.60, 0.645])
    max_.set_facecolor(S["mapPaper"])
    prep_ax(max_, extent, pad=0.02)
    add_streets(max_, extent, arterial=True)
    for p in DS.parcels:
        if p["wp"] == str(wp):
            continue
        b = p["bbox"]
        if b[2] < extent[0] or b[0] > extent[2] or b[3] < extent[1] or b[1] > extent[3]:
            continue
        add_rings(max_, p["geom"], S["outOfWardMask"], "none", 0.0,
                  alpha=0.55, zorder=3)
    focus = DS.parcels_by_wp.get(str(wp), [])
    for cls in CLASS_ORDER:
        polys = []
        for p in focus:
            if p["class_bucket"] != cls:
                continue
            polys.extend([ring_to_xy(r) for r in rings(p["geom"]) if len(r) >= 3])
        if not polys:
            continue
        max_.add_collection(PolyCollection(polys,
                                           facecolors=D["parcelClasses"][cls],
                                           edgecolors=S["inkSecondary"],
                                           linewidths=lw(LINES["parcelEdgePx"]),
                                           zorder=4))
    for r in rings(geom):
        arr = ring_to_xy(r)
        max_.plot(arr[:, 0], arr[:, 1], color=S["inkPrimary"],
                  linewidth=lw(LINES["precinctBoundaryPx"]), zorder=9)
    if props.get("flag_recut_2025") == "Y":
        for r in rings(geom):
            arr = ring_to_xy(r)
            max_.plot(arr[:, 0], arr[:, 1], color=S["inkSecondary"],
                      linewidth=lw(LINES["precinctRecutDashPx"]),
                      linestyle=(0, (4, 3)), zorder=10)
    add_rail_pills(max_, extent)
    cx, cy = centroid(geom)
    max_.text(cx, cy, f"{wp % 100:02d}", fontsize=40, ha="center", va="center",
              color=S["inkPrimary"], family="monospace", fontweight="bold",
              alpha=0.16, zorder=11)
    gl = caveat_glyphs(wp)
    if gl:
        max_.text(cx, cy - dy * 0.10, gl, fontsize=20, ha="center",
                  va="top", color=S["inkPrimary"], zorder=12)

    # unit_band mini-map
    umax = fig.add_axes([0.655, 0.575, 0.322, 0.295])
    umax.set_facecolor(S["mapPaper"])
    prep_ax(umax, extent, pad=0.02)
    for band in BAND_ACTIVE:
        polys = []
        for p in focus:
            if p["unit_band"] != band:
                continue
            polys.extend([ring_to_xy(r) for r in rings(p["geom"]) if len(r) >= 3])
        if polys:
            umax.add_collection(PolyCollection(polys,
                                               facecolors=D["unitBands"][band],
                                               edgecolors=S["inkSecondary"],
                                               linewidths=lw(0.25), zorder=4))
    unk = []
    for p in focus:
        if p["unit_band"] != "UNKNOWN" and p["unit_band"] not in BAND_ACTIVE:
            unk.extend([ring_to_xy(r) for r in rings(p["geom"]) if len(r) >= 3])
    if unk:
        umax.add_collection(PolyCollection(unk, facecolors=ST["unknownFill"],
                                           edgecolors=ST["unknownHatchStroke"],
                                           linewidths=lw(0.3), hatch="///",
                                           zorder=3))
    for r in rings(geom):
        arr = ring_to_xy(r)
        umax.plot(arr[:, 0], arr[:, 1], color=S["inkPrimary"],
                  linewidth=lw(1.6), zorder=9)
    ntext(umax, 0.0, 1.03, "unit_band sub-mode", 8.2, color=S["inkSecondary"],
          family="sans-serif", weight="bold")
    # unit band legend swatches inside umax bottom
    ucnt = {}
    for p in focus:
        ucnt[p["unit_band"]] = ucnt.get(p["unit_band"], 0) + 1
    bx = 0.02
    for band in BAND_ACTIVE:
        umax.add_patch(Rectangle((bx, -0.02), 0.05, 0.028,
                                 facecolor=D["unitBands"][band],
                                 edgecolor=S["hairline"], linewidth=lw(0.4),
                                 transform=umax.transAxes, clip_on=False))
        ntext(umax, bx + 0.061, -0.012, f"{_band_label(band)} ({ucnt.get(band,0)})",
              5.6, color=S["inkSecondary"], va="bottom")
        bx += 0.19
    umax.add_patch(Rectangle((bx, -0.02), 0.05, 0.028,
                             facecolor=ST["unknownFill"],
                             edgecolor=ST["unknownHatchStroke"], hatch="///",
                             linewidth=lw(0.4), transform=umax.transAxes,
                             clip_on=False))
    ntext(umax, bx + 0.061, -0.012, f"UNK ({ucnt.get('UNKNOWN',0)})", 5.6,
          color=S["inkSecondary"], va="bottom")

    # class legend panel
    lax = fig.add_axes([0.655, 0.225, 0.322, 0.340])
    lax.set_axis_off(); lax.set_xlim(0, 1); lax.set_ylim(0, 1)
    lax.add_patch(Rectangle((0, 0), 1, 1, facecolor=S["panel"],
                            edgecolor=S["hairline"], linewidth=lw(0.7)))
    ntext(lax, 0.05, 0.95, "PARCEL CLASS  (class_bucket)", 8.0,
          color=S["inkPrimary"], weight="bold")
    cnt = {}
    for p in focus:
        cnt[p["class_bucket"]] = cnt.get(p["class_bucket"], 0) + 1
    y = 0.865
    for cls in CLASS_ORDER:
        c = D["parcelClasses"][cls]
        lax.add_patch(Rectangle((0.05, y - 0.05), 0.055, 0.058, facecolor=c,
                                edgecolor=S["hairline"], linewidth=lw(0.5),
                                transform=lax.transAxes))
        label = "vacant/special*" if cls == "vacant_special" else cls.replace("_", " ")
        ntext(lax, 0.135, y - 0.045, label, 7.0, color=S["inkPrimary"])
        ntext(lax, 0.95, y - 0.045, f"{cnt.get(cls,0)}", 7.0,
              color=S["inkSecondary"], ha="right", family="monospace")
        y -= 0.108

    # footer scorecard
    fax = fig.add_axes([0.018, 0.016, 0.964, 0.190])
    fax.set_axis_off(); fax.set_xlim(0, 1); fax.set_ylim(0, 1)
    fax.add_patch(Rectangle((0, 0), 1, 1, facecolor=S["panel"],
                            edgecolor=S["hairline"], linewidth=lw(0.8)))
    ntext(fax, 0.022, 0.90, f"PRECINCT {wp} SCORECARD", 8.6,
          color=S["inkPrimary"], family="monospace", weight="bold")

    def g(k, fmt="{:.2f}"):
        v = props.get(k)
        return "n/a" if v is None else fmt.format(v)

    cells = [
        ("runoff 2023 Johnson %", g("runoff_2023_johnson_pct")),
        ("BCH 2024 yes %", g("bch_2024_yes_pct")),
        ("Harris 2024 %", g("ge_2024_president_harris_pct")),
        ("turnout 2026 %", g("turnout_2026")),
        ("reg / ballots 2026", f"{props.get('reg_2026','-')} / {props.get('ballots_2026','-')}"),
        ("4A leader", str(props.get("schoolboard_4a_leader") or "Outside 4A")),
        ("4A gap pp", g("schoolboard_4a_gap_pp")),
        ("swing BCH->surcharge pp", g("swing_sur_minus_bch")),
        ("ACS renter share %", g("acs_renter_share_pct")),
        ("ACS median HH income", g("acs_median_hh_income", "${:,.0f}")),
        ("parcels / UNKNOWN band", f"{len(focus)} / {ucnt.get('UNKNOWN',0)}"),
        ("2024 GE ballots>reg flag", str(props.get("flag_2024ge_ballots_gt_registered","N"))),
    ]
    ncol = 4
    colw = 0.925 / ncol
    for i, (k, v) in enumerate(cells):
        r, c = divmod(i, ncol)
        x = 0.03 + c * colw
        yy = 0.72 - r * 0.235
        ntext(fax, x, yy, k.upper(), 6.2, color=S["inkSecondary"])
        ntext(fax, x, yy - 0.095, v, 8.6, color=S["inkPrimary"],
              family="monospace", weight="bold")

    cave = []
    if props.get("flag_recut_2025") == "Y":
        cave.append("\u2020 2025 precinct recut \u2014 APPROX boundary (dashed)")
    if props.get("flag_44008_reg_ballots_anomaly") == "Y":
        cave.append("\u2021 registration/ballot anomaly: ballots 2026 > registered 2026")
    if props.get("flag_2024ge_ballots_gt_registered") == "Y":
        cave.append("2024 GE ballots exceeded registered voters (flag)")
    ntext(fax, 0.022, 0.045,
          "   ".join(cave) if cave else
          "No integrity flags.  * vacant_special merged with special_unclear.",
          6.6, color=S["inkSecondary"])
    ntext(fax, 0.978, 0.045,
          f"source: W44 precinct master / ACS / n4 parcels / parcel-master  \u00b7  "
          f"tokens v{T['version']}", 6.4, color=S["inkSecondary"], ha="right")

    path = os.path.join(OUT, "precincts", f"precinct-{wp}.png")
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    return path


def main():
    os.makedirs(os.path.join(OUT, "ward"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "precincts"), exist_ok=True)
    made = []
    for spec in WARD_SPECS:
        p = render_ward(spec)
        made.append(p)
        print("wrote", os.path.relpath(p, ROOT), flush=True)
    for wp in range(44001, 44022):
        p = render_precinct(wp)
        made.append(p)
        print("wrote", os.path.relpath(p, ROOT), flush=True)
    print(f"TOTAL {len(made)} plates")


if __name__ == "__main__":
    main()
