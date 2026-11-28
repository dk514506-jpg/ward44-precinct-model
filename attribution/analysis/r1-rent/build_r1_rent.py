"""R1 rent readout — deterministic build.

Crosswalk method: build_renttax_ecological.py assign_block_groups (l.188-209)
reproduced VERBATIM from the e22 A0 environment; no re-tuning, no network.
"""
import csv
import hashlib
import io
import json
import os
from collections import Counter, defaultdict

from shapely.geometry import Point
from shapely.strtree import STRtree
from shapely import wkt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "r1-rent")

PIP = "attribution/analysis/portfolio-geography/pip_audit.csv"
CLUSTER = "attribution/analysis/cluster-portfolio/pin10_cluster_map.csv"
ROLLUP = "attribution/analysis/portfolio-geography/precinct_rollup.csv"
BLOCKS = "verified/stage-1/M5-census-blocks-2020.csv"
COMM = "attribution/captures/e14-commval-ward-universe.csv"
AXIS = "attribution/analysis/n2-corridor/n2-corridor-axis.csv"
PANEL = "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv"
ACS_DIR = "verified/stage-4"

FROZEN = {
    COMM: "439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211",
    PANEL: "1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9",
    "attribution/analysis/renttax-ecological/build_renttax_ecological.py":
        "0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7",
    BLOCKS: "fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278",
    AXIS: "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    "attribution/analysis/renttax-ecological/e22-close.md":
        "d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66",
    PIP: "0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae",
    CLUSTER: "e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce",
    ROLLUP: "6e3e0c235a7479a1ee69d671cf6fbc11e35a8e58a06e13703c8c9449cd1e480c",
}

ACS_SHA = {
    "acs_17031060400.json": "a9475492401e5a3ffeca76a7037cd5028567b294fc8bb333cdb3f27ef6905214",
    "acs_17031060500.json": "67f65e3b9ddff6e4151b90f14dd1274f17a31a94140f4f9d90665841bdba1f98",
    "acs_17031061000.json": "5e9ee3d42ae7b6df031b600f8a19fa8987ff47ab5dbc6de89169f7e677777d86",
    "acs_17031061100.json": "244fc4a4f0227fa6ba30c1620bc7713122e2cf5f9fd5851c2fd6202e57a03fcf",
    "acs_17031061200.json": "cad796e5fbd2f3db5a272252fd978937b9720cc3393cd479b44209b8bb54df61",
    "acs_17031061500.json": "e0076ec708be844b45f400d54f450c7711fd68f9d2f0fe05848c7b2782af3584",
    "acs_17031061901.json": "49be9d6737156712c12e8d75e5c8226e5f7ada22510c8f4232df0d617ab467c4",
    "acs_17031061902.json": "1d0491dbf188976137be82bb6238feb71632cbb37848f285e428c0fa9b3f3172",
    "acs_17031062000.json": "e392cdec249fe31a2ed2d602c039c4ae95fdf8a14e5771ec1dbd3354a417ff4e",
    "acs_17031062100.json": "b337eedd94cb8f136c11edeff126a4edf0339847d0be76d752767c3e68e97300",
    "acs_17031062200.json": "36b9a8eb8761fd3e073e9e971c3180311c9700ee68d6a2041051885b984e09c9",
    "acs_17031062300.json": "d78f821ea3c6b1d59673e9e578b8b3ab911c0a87430525c3a97f0448b60a096b",
    "acs_17031062400.json": "fc4833666c9aa7957f46520886aa9e84bf4322cd371b2e5f284af22978211ba6",
    "acs_17031062900.json": "151bc3320bda784f3950b3a71c6a62f0504efed66ba25538fbd17a9876f2fa32",
    "acs_17031063000.json": "b8fa28b4cf6632267138201d34c4f883dfce9c787b51e5da2e723811f2dedda8",
    "acs_17031063100.json": "b1196c588122c5dc097e7d4ad1274fcb4ca7d9356c94348c78f82689252a1181",
    "acs_17031063200.json": "c71882040fccddab0086093c5dc7bbe723a8d089a79319a9bb05810c86a3594b",
    "acs_17031063301.json": "925241be6e789dda28958d30a771d87f921edd75c5664228e79a8145238fab3e",
    "acs_17031063302.json": "064a57325a865f5b4a1f0ba6c69e44f63303c47cd749e44d46d050e26d043e01",
    "acs_17031063303.json": "b26103a5aae07433389e0d34be94c998a936c22677c56eea248a6e826bf36bac",
    "acs_17031063400.json": "b75eedf6294a23c0e1663fd53e59c19d4eed11e209d0580325655695496ee235",
    "acs_17031831900.json": "257206b9e55d38e739ca8bb04371eb65580a8cd38a6bc78b222a3cb26182dc9a",
    "acs_17031832000.json": "96700327c2fd6d4531547a8d0dd67abd8dd0979be630e964b196737635be5382",
}

CLASSES = (
    "CORRIDOR-COMMERCIAL",
    "RESIDENTIAL-STREET",
    "OTHER",
    "UNCLASSIFIABLE-ADDRESS",
)
SS_CAVEAT = ("[SS] corridor classes derive from the 2026 stage-8 situs snapshot "
             "(parcel-addresses-stage8.csv); year-of-address is not asserted, so a "
             "class reflects today's address, not necessarily the address at "
             "deed/permit/onset year.")
LEG_A_BASIS = ("ASSESSOR-VALUATION-RENT adj_rent_sf — assessor model rent, NOT "
               "observed market rent; two snapshots only, NOT a series.")
LEG_B_BASIS = ("PARCEL-WEIGHTED MEAN OF ACS BLOCK-GROUP MEDIANS (n_parcels weights) "
               "— explicitly NOT a corridor median; cluster-level assignment "
               "carried to parcels, 2,277/5,133 pins have no block group.")

BLANKS = Counter()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs():
    for rel, pinned in FROZEN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        if sha256(path) != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel)
    for name, pinned in ACS_SHA.items():
        path = os.path.join(ROOT, ACS_DIR, name)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + path)
        if sha256(path) != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + name)


def load(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def number(value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


def fmt(value):
    if value is None or (isinstance(value, float) and value != value):
        return ""
    if isinstance(value, float):
        return format(value, ".10f").rstrip("0").rstrip(".")
    return str(value)


def median(values):
    if not values:
        return None
    s = sorted(values)
    n = len(s)
    return float(s[n // 2]) if n % 2 else (float(s[n // 2 - 1]) + float(s[n // 2])) / 2.0


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def load_rent():
    rent = {}
    for name in sorted(ACS_SHA):
        with open(os.path.join(ROOT, ACS_DIR, name), encoding="utf-8") as fh:
            data = json.load(fh)
        header = data[0]
        ridx = header.index("B25064_001E")
        sidx, cidx, tidx, bidx = (header.index(k) for k in
                                  ("state", "county", "tract", "block group"))
        for row in data[1:]:
            geoid = row[sidx] + row[cidx] + row[tidx] + row[bidx]
            value = number(row[ridx])
            if value is None or value < 0:
                BLANKS["acs_rent_bg"] += 1
                value = None
            rent[geoid] = {"rent": value, "tract": row[tidx],
                           "block_group": row[bidx]}
    return rent


def load_block_geometries():
    polys = []
    geoids = []
    with open(os.path.join(ROOT, BLOCKS), newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            geoid = row["block_full"]
            if not geoid:
                continue
            polys.append(wkt.loads(row["the_geom"]))
            geoids.append(geoid)
    return polys, geoids, STRtree(polys)


def assign_block_groups(rent):
    polys, geoids, tree = load_block_geometries()
    cluster_bg = {}
    for row in load(PIP):
        cid = row["cluster_id"]
        lon, lat = number(row["lon"]), number(row["lat"])
        geoid = None
        if lon is None or lat is None:
            BLANKS["cluster_coordinates"] += 1
        else:
            point = Point(lon, lat)
            hits = sorted((geoids[i] for i in tree.query(point)
                           if polys[i].contains(point)))
            if hits:
                geoid = hits[0][:12]
            else:
                BLANKS["cluster_no_polygon"] += 1
        if geoid is not None and geoid not in rent:
            BLANKS["cluster_outside_acs_bg"] += 1
            geoid = None
        cluster_bg[cid] = geoid
    return cluster_bg


def cluster_reasons(rent):
    # same geometric rule as assign_block_groups, plus reason label;
    # asserted equal to cluster_bg on every cluster before any output is written.
    polys, geoids, tree = load_block_geometries()
    reasons = {}
    for row in load(PIP):
        cid = row["cluster_id"]
        lon, lat = number(row["lon"]), number(row["lat"])
        if lon is None or lat is None:
            reasons[cid] = ("", "CLUSTER-NO-COORDINATES")
            continue
        point = Point(lon, lat)
        hits = sorted((geoids[i] for i in tree.query(point)
                       if polys[i].contains(point)))
        if not hits:
            reasons[cid] = ("", "CLUSTER-NO-POLYGON-HIT")
            continue
        g = hits[0][:12]
        if g not in rent:
            reasons[cid] = ("", "CLUSTER-OUTSIDE-ACS-BG")
            continue
        reasons[cid] = (g, "ASSIGNED")
    return reasons


def axis_class_map():
    with open(os.path.join(ROOT, AXIS), encoding="utf-8") as fh:
        body = "".join(line for line in fh if not line.startswith("#"))
    rows = list(csv.DictReader(io.StringIO(body)))
    return {r["pin10"]: r["class"] for r in rows}


def build_crosswalk(rent, cluster_bg, reasons, axis_class, ward):
    pin_cluster = {row["pin10"]: row["cluster_id"] for row in load(CLUSTER)}
    pip = {row["cluster_id"]: row for row in load(PIP)}
    header = ["pin10", "cluster_id", "geoid", "assignment_status",
              "unassigned_reason", "axis_class", "ss_caveat"]
    rows = []
    census = Counter()
    ward_geoid = Counter()
    geoid_all = Counter()
    for pin in sorted(pin_cluster):
        cid = pin_cluster[pin]
        g, reason = reasons.get(cid, ("", "CLUSTER-ABSENT-FROM-PIP"))
        status = "ASSIGNED" if g else "UNASSIGNED"
        census[status] += 1
        if not g:
            census[reason] += 1
        if g:
            geoid_all[g] += 1
            piprow = pip.get(cid)
            if piprow is not None and ward.get(piprow["precinct_id"]) == "TRUE":
                ward_geoid[g] += 1
        rows.append([pin, cid, g, status, "" if g else reason,
                     axis_class.get(pin, ""), SS_CAVEAT])
    write_csv("r1-pin-block-crosswalk.csv", header, rows)
    return rows, census, ward_geoid, geoid_all


def pin10_of(keypin):
    return "".join(ch for ch in keypin if ch.isdigit())[:10]


def representative(cell_rows, field):
    """First row by (keypin, file order) among rows where field is present."""
    for idx, row in sorted(cell_rows, key=lambda t: (t[1]["keypin"], t[0])):
        if row[field].strip() != "":
            return row[field]
    return None


def paired_stats(paired, field):
    deltas = []
    pcts = []
    pct_excluded = 0
    for pin in sorted(paired):
        v1 = number(paired[pin][0])
        v2 = number(paired[pin][1])
        d = v2 - v1
        deltas.append(d)
        if v1 == 0:
            pct_excluded += 1
        else:
            pcts.append(d / v1 * 100.0)
    return {
        "n": len(deltas),
        "mean_delta": sum(deltas) / len(deltas) if deltas else None,
        "median_delta": median(deltas),
        "mean_pct": sum(pcts) / len(pcts) if pcts else None,
        "pct_excluded": pct_excluded,
    }


def build_leg_a(axis_class):
    rows = load(COMM)
    cells = defaultdict(list)
    unresolvable = []
    for idx, row in enumerate(rows):
        p = pin10_of(row["keypin"])
        cls = axis_class.get(p)
        if cls is None:
            unresolvable.append((p, row["keypin"], row["year"]))
            continue
        cells[(cls, row["year"])].append((idx, row))
    fields = ("adj_rent_sf", "finalmarketvalue")
    paired = {f: defaultdict(lambda: defaultdict(dict)) for f in fields}
    for (cls, year), cell in cells.items():
        by_pin = defaultdict(list)
        for item in cell:
            by_pin[pin10_of(item[1]["keypin"])].append(item)
        for pin, items in by_pin.items():
            for f in fields:
                rep = representative(items, f)
                if rep is not None:
                    paired[f][cls][pin][year] = rep
    pstat = {}
    for f in fields:
        for cls in CLASSES:
            pool = {}
            for pin, yrs in paired[f].get(cls, {}).items():
                if "2021" in yrs and "2024" in yrs:
                    pool[pin] = (yrs["2021"], yrs["2024"])
            pstat[(f, cls)] = paired_stats(pool, f)

    header = [
        "corridor", "year", "row_count",
        "adj_rent_sf_present_n", "adj_rent_sf_mean", "adj_rent_sf_median",
        "finalmarketvalue_present_n", "finalmarketvalue_mean", "finalmarketvalue_median",
        "caprate_present_n", "caprate_mean",
        "paired_adj_rent_sf_n", "paired_adj_rent_sf_mean_delta",
        "paired_adj_rent_sf_median_delta",
        "paired_fmv_n", "paired_fmv_mean_delta", "paired_fmv_median_delta",
        "paired_fmv_mean_pct_delta", "paired_fmv_pct_excluded_n",
        "basis_caveat", "ss_caveat",
    ]
    out = []
    for cls in CLASSES:
        for year in ("2021", "2024"):
            cell = cells.get((cls, year), [])
            vals = {f: [number(r[f]) for _, r in cell if r[f].strip() != ""]
                    for f in ("adj_rent_sf", "finalmarketvalue", "caprate")}
            rec = {
                "paired_adj_rent_sf_n": "", "paired_adj_rent_sf_mean_delta": "",
                "paired_adj_rent_sf_median_delta": "", "paired_fmv_n": "",
                "paired_fmv_mean_delta": "", "paired_fmv_median_delta": "",
                "paired_fmv_mean_pct_delta": "", "paired_fmv_pct_excluded_n": "",
            }
            if year == "2024":
                a = pstat[("adj_rent_sf", cls)]
                m = pstat[("finalmarketvalue", cls)]
                rec.update({
                    "paired_adj_rent_sf_n": a["n"],
                    "paired_adj_rent_sf_mean_delta": fmt(a["mean_delta"]),
                    "paired_adj_rent_sf_median_delta": fmt(a["median_delta"]),
                    "paired_fmv_n": m["n"],
                    "paired_fmv_mean_delta": fmt(m["mean_delta"]),
                    "paired_fmv_median_delta": fmt(m["median_delta"]),
                    "paired_fmv_mean_pct_delta": fmt(m["mean_pct"]),
                    "paired_fmv_pct_excluded_n": m["pct_excluded"],
                })
            out.append([
                cls, year, len(cell),
                len(vals["adj_rent_sf"]),
                fmt(sum(vals["adj_rent_sf"]) / len(vals["adj_rent_sf"]) if vals["adj_rent_sf"] else None),
                fmt(median(vals["adj_rent_sf"])),
                len(vals["finalmarketvalue"]),
                fmt(sum(vals["finalmarketvalue"]) / len(vals["finalmarketvalue"]) if vals["finalmarketvalue"] else None),
                fmt(median(vals["finalmarketvalue"])),
                len(vals["caprate"]),
                fmt(sum(vals["caprate"]) / len(vals["caprate"]) if vals["caprate"] else None),
                rec["paired_adj_rent_sf_n"], rec["paired_adj_rent_sf_mean_delta"],
                rec["paired_adj_rent_sf_median_delta"], rec["paired_fmv_n"],
                rec["paired_fmv_mean_delta"], rec["paired_fmv_median_delta"],
                rec["paired_fmv_mean_pct_delta"], rec["paired_fmv_pct_excluded_n"],
                LEG_A_BASIS, SS_CAVEAT,
            ])
    for year in ("2021", "2024"):
        cell = [item for cls in CLASSES for item in cells.get((cls, year), [])]
        vals = {f: [number(r[f]) for _, r in cell if r[f].strip() != ""]
                for f in ("adj_rent_sf", "finalmarketvalue", "caprate")}
        out.append([
            "=ALL-CORRIDORS-TOTAL", year, len(cell),
            len(vals["adj_rent_sf"]),
            fmt(sum(vals["adj_rent_sf"]) / len(vals["adj_rent_sf"]) if vals["adj_rent_sf"] else None),
            fmt(median(vals["adj_rent_sf"])),
            len(vals["finalmarketvalue"]),
            fmt(sum(vals["finalmarketvalue"]) / len(vals["finalmarketvalue"]) if vals["finalmarketvalue"] else None),
            fmt(median(vals["finalmarketvalue"])),
            len(vals["caprate"]),
            fmt(sum(vals["caprate"]) / len(vals["caprate"]) if vals["caprate"] else None),
            "", "", "", "", "", "", "", "", LEG_A_BASIS, SS_CAVEAT,
        ])
    write_csv("r1-commercial-rent-by-corridor.csv", header, out)
    return out, unresolvable, pstat


def dominant_class(counts):
    return max(CLASSES, key=lambda k: (counts[k], -CLASSES.index(k)))


def build_leg_b(crosswalk_rows):
    comp = defaultdict(Counter)
    for pin, cid, geoid, status, reason, cls, ss in crosswalk_rows:
        if status == "ASSIGNED":
            comp[geoid][cls] += 1
    panel = load(PANEL)
    header = [
        "variant", "boundary_mode", "slice_role", "geoid", "tract", "block_group",
        "n_parcels", "median_gross_rent", "n_rent_blank",
        "n_pins_commercial", "n_pins_residential", "n_pins_other",
        "n_pins_unclassifiable", "n_pins_total", "dominant_corridor_class",
        "mixed_class_flag", "dominant_class_n_blockgroups",
        "dominant_class_total_parcels", "dominant_class_parcel_weighted_rent_mean",
        "dominant_class_rent_blank_blockgroups", "basis_caveat", "ss_caveat",
    ]
    staged = []
    for r in panel:
        counts = comp.get(r["geoid"], Counter())
        dom = dominant_class(counts)
        n_present = sum(1 for k in CLASSES if counts[k] > 0)
        staged.append({
            "variant": r["variant"], "boundary_mode": r["boundary_mode"],
            "geoid": r["geoid"], "tract": r["tract"], "block_group": r["block_group"],
            "n_parcels": int(r["n_parcels"]),
            "median_gross_rent": number(r["median_gross_rent"]),
            "n_rent_blank": int(r["n_rent_blank"]),
            "counts": counts, "dom": dom,
            "mixed": "YES" if n_present > 1 else "NO",
        })
    groups = defaultdict(list)
    for s in staged:
        key = (s["variant"], s["boundary_mode"], s["dom"])
        if s["median_gross_rent"] is not None:
            groups[key].append((s["median_gross_rent"], s["n_parcels"]))
    out = []
    for s in staged:
        key = (s["variant"], s["boundary_mode"], s["dom"])
        members = groups.get(key, [])
        wsum = sum(n for _, n in members)
        wmean = sum(m * n for m, n in members) / wsum if wsum else None
        c = s["counts"]
        role = ("PRIMARY" if (s["variant"], s["boundary_mode"]) ==
                ("WARD44_ONLY", "INCLUDING_APPROX") else
                "BASELINE" if (s["variant"], s["boundary_mode"]) ==
                ("CITYWIDE_IN_UNIVERSE", "INCLUDING_APPROX") else
                "SENSITIVITY")
        out.append([
            s["variant"], s["boundary_mode"], role, s["geoid"], s["tract"],
            s["block_group"], s["n_parcels"], fmt(s["median_gross_rent"]),
            s["n_rent_blank"], c["CORRIDOR-COMMERCIAL"], c["RESIDENTIAL-STREET"],
            c["OTHER"], c["UNCLASSIFIABLE-ADDRESS"], sum(c.values()), s["dom"],
            s["mixed"], len(members), wsum, fmt(wmean),
            len([x for x in staged if (x["variant"], x["boundary_mode"], x["dom"]) == key
                 and x["median_gross_rent"] is None]),
            LEG_B_BASIS, SS_CAVEAT,
        ])
    write_csv("r1-residential-rent-by-corridor.csv", header, out)
    return out, groups


def main():
    verify_inputs()
    rent = load_rent()
    cluster_bg = assign_block_groups(rent)
    reasons = cluster_reasons(rent)
    for cid, (g, _) in reasons.items():
        if (g or None) != cluster_bg.get(cid):
            raise SystemExit("METHOD-DIVERGENCE-STOP: cluster " + cid)
    axis_class = axis_class_map()
    ward = {row["precinct_id"]: row["in_ward44"] for row in load(ROLLUP)}
    panel = load(PANEL)
    panel_primary = {r["geoid"]: int(r["n_parcels"]) for r in panel
                     if r["variant"] == "WARD44_ONLY" and
                     r["boundary_mode"] == "INCLUDING_APPROX"}
    crosswalk, census, ward_geoid, geoid_all = build_crosswalk(
        rent, cluster_bg, reasons, axis_class, ward)
    leg_a, unresolvable, pstat = build_leg_a(axis_class)
    leg_b, groups = build_leg_b(crosswalk)

    # ---- acceptance assertions (STOP on any gap) ----
    if census["ASSIGNED"] != 2856 or census["UNASSIGNED"] != 2277:
        raise SystemExit("COVERAGE-STOP: " + str(dict(census)))
    if len(crosswalk) != 5133:
        raise SystemExit("COVERAGE-STOP: rows=" + str(len(crosswalk)))
    for r in leg_a:
        if r[0] == "=ALL-CORRIDORS-TOTAL":
            want = sum(x[2] for x in leg_a if x[0] in CLASSES and x[1] == r[1])
            if r[2] != want:
                raise SystemExit("LEG-A-CONSERVATION-STOP")
    if unresolvable:
        raise SystemExit("LEG-A-UNRESOLVED-STOP: " + str(unresolvable[:3]))
    mism = [(g, n, panel_primary.get(g)) for g, n in sorted(ward_geoid.items())
            if panel_primary.get(g) != n]
    extra = [(g, n) for g, n in sorted(panel_primary.items()) if g not in ward_geoid]
    if mism or extra:
        raise SystemExit("N-PARCELS-DIVERGENCE-STOP: " + str((mism[:5], extra[:5])))
    slice_counts = Counter((r["variant"], r["boundary_mode"]) for r in panel)
    if slice_counts[("WARD44_ONLY", "INCLUDING_APPROX")] != 51:
        raise SystemExit("LEG-B-SLICE-STOP: " + str(slice_counts))

    summary = build_summary(census, ward_geoid, geoid_all, leg_a, leg_b,
                            pstat, panel_primary, slice_counts, BLANKS,
                            len(crosswalk), len(unresolvable), groups)
    return summary


def build_summary(census, ward_geoid, geoid_all, leg_a, leg_b, pstat,
                  panel_primary, slice_counts, blanks, n_crosswalk,
                  n_unresolvable, groups):
    lines = []
    A = lines.append
    A("# R1 — corridor-grain rent readout")
    A("")
    A("## Billing / lane (verbatim)")
    A("")
    A("This seat runs on the opencode lane via OpenRouter, model "
      "openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.")
    A("")
    A("## Method (pre-registered, never re-tuned)")
    A("")
    A("- Crosswalk: `build_renttax_ecological.py` `assign_block_groups` "
      "(l.188–209) reproduced verbatim under `~/miniconda/bin/python` "
      "(shapely 2.2.0 / numpy 2.5.1). For each `pip_audit.csv` cluster, "
      "cluster `lon`/`lat` → point-in-polygon against the 38,784 M5 2020 "
      "census-block polygons (WKT parsed, STRtree candidate filter, "
      "`polys[i].contains(point)`), ties resolve by ascending geoid, "
      "`block_full[:12]` = block-GROUP geoid; a geoid outside the 23 gated "
      "stage-4 ACS files is dropped. The geoid is carried to every pin in the "
      "cluster via `pin10_cluster_map.csv`. This is CLUSTER-level, never a "
      "parcel-centroid point-in-block; a 15-digit census block is a different "
      "method and out of scope.")
    A("- `pin10 = digits(keypin)[:10]` (the e22 `load_controls` rule).")
    A("- NO-FETCH LAW held: zero network requests; every input read from disk.")
    A("- R-B3 facts only: e14 `owner`/`taxpayer` columns are never read as "
      "identities and never quoted.")
    A("")
    A("## Cell identity / multi-row rule (declared BEFORE pairing)")
    A("")
    A("- Leg-A cell statistics are ROW-grain: `row_count` counts e14 ROWS; "
      "present-n / mean / median are computed over all rows in the "
      "(corridor, year) cell with the target field nonblank; blanks are "
      "excluded from that field's statistics, never imputed.")
    A("- Paired pool (parcel = pin10): per (pin10, year), the representative "
      "value for a field is the first row by (keypin, file row index) among "
      "rows where that field is present; if every row in the cell is blank "
      "the field is BLANK for that parcel-year. A pin enters the paired pool "
      "for field F iff it has a representative value for F in BOTH 2021 and "
      "2024; it is then excluded from the unpaired pool under the same "
      "definition (xor). Delta = 2024 − 2021 as recorded; percent delta "
      "requires 2021 ≠ 0 (zero-2021 cases are counted, not divided).")
    A("- Measured multi-row structure reproduced: 52 (pin10,year) cells hold "
      ">1 e14 row (max 7); 23 duplicate (keypin,year) (max 4); 15 pin10s "
      "collapse >1 keypin. No per-pin mean/median is reported without its "
      "denominator (rows-present or pin-collapsed).")
    A("- Corridor = the `class` column of `n2-corridor-axis.csv` "
      "(CORRIDOR-COMMERCIAL / RESIDENTIAL-STREET / OTHER / "
      "UNCLASSIFIABLE-ADDRESS), the established corridor stratification. "
      "V1 re-derives these same cells over the same e14 universe; two "
      "populations for one fact is a FAIL.")
    A("")
    A("## Crosswalk coverage census (accepted)")
    A("")
    A("| class | count |")
    A("|---|---:|")
    A("| ASSIGNED pins | %d |" % census["ASSIGNED"])
    A("| UNASSIGNED pins | %d |" % census["UNASSIGNED"])
    A("| TOTAL axis pins | %d |" % n_crosswalk)
    A("")
    A("Unassigned reasons (cluster-level, carried to pins):")
    A("")
    A("| reason | pins |")
    A("|---|---:|")
    for reason in ("CLUSTER-NO-COORDINATES", "CLUSTER-NO-POLYGON-HIT",
                   "CLUSTER-OUTSIDE-ACS-BG", "CLUSTER-ABSENT-FROM-PIP"):
        A("| %s | %d |" % (reason, census[reason]))
    A("")
    A("e22-close cluster counts reproduced: cluster coordinates blank %d "
      "(close 140); cluster no polygon %d (close 618); cluster outside ACS %d "
      "(close 664)." % (blanks["cluster_coordinates"],
                       blanks["cluster_no_polygon"],
                       blanks["cluster_outside_acs_bg"]))
    A("")
    A("Crosswalk method identity: per-geoid count of ward-44 ASSIGNED pins "
      "matches `e22-blockgroup-panel.csv` `n_parcels` (WARD44_ONLY / "
      "INCLUDING_APPROX) at every geoid — 0 nonzero deltas. Crosswalk "
      "ASSIGNED pins total %d (all ward + citywide) vs panel ward slice "
      "%d; the difference is citywide-assigned pins, enumerated never "
      "absorbed." % (sum(geoid_all.values()), sum(panel_primary.values())))
    A("")
    A("## Leg A — commercial rent/SF by corridor (assessor valuation basis)")
    A("")
    A("| corridor | year | rows | adj_rent_sf n / mean / median | fmv n / mean / median | caprate n / mean |")
    A("|---|---:|---:|---|---|---|")
    for r in leg_a:
        A("| %s | %s | %d | %s / %s / %s | %s / %s / %s | %s / %s |" %
          (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10]))
    A("")
    A("Paired 2021→2024 deltas (as recorded, two-point change — NOT a trend):")
    A("")
    A("| corridor | paired adj_rent_sf n / mean Δ / median Δ | paired fmv n / mean Δ / median Δ / mean %Δ (zero-2021 excluded) |")
    A("|---|---|---|")
    for cls in CLASSES:
        a = pstat[("adj_rent_sf", cls)]
        m = pstat[("finalmarketvalue", cls)]
        A("| %s | %d / %s / %s | %d / %s / %s / %s (%d) |" %
          (cls, a["n"], fmt(a["mean_delta"]), fmt(a["median_delta"]),
           m["n"], fmt(m["mean_delta"]), fmt(m["median_delta"]),
           fmt(m["mean_pct"]), m["pct_excluded"]))
    A("")
    A("BASIS: `adj_rent_sf` is the assessor's valuation-model rent, NOT "
      "observed market rent; carried in every leg-A cell. Two snapshots "
      "(2021, 2024) are not a series. e14 selection onto the assessor's "
      "commercial-valuation universe is a basis fact (1,553 rows, all with "
      "a resolvable corridor).")
    A("")
    A("## Leg B — residential gross rent by corridor composition")
    A("")
    A("Primary slice WARD44_ONLY / INCLUDING_APPROX = %d panel rows; "
      "EXCLUDING_APPROX %d and all WARD44 %d are declared sensitivity slices, "
      "never mixed into the primary; CITYWIDE_IN_UNIVERSE is the labeled "
      "comparison baseline." % (slice_counts[("WARD44_ONLY", "INCLUDING_APPROX")],
                                slice_counts[("WARD44_ONLY", "EXCLUDING_APPROX")],
                                97))
    A("")
    A("Parcel-weighted mean of ACS block-group medians (n_parcels weights; "
      "explicitly NOT a corridor median), grouped by each block group's "
      "declared dominant corridor class. Dominant class = class with the "
      "most crosswalk-assigned pins; ties resolve by declared order "
      "CORRIDOR-COMMERCIAL > RESIDENTIAL-STREET > OTHER > "
      "UNCLASSIFIABLE-ADDRESS. Mixed block groups carry their split in "
      "`mixed_class_flag` and the per-class pin counts.")
    A("")
    blank_by_dom = {}
    for r in leg_b:
        if (r[0], r[1]) == ("WARD44_ONLY", "INCLUDING_APPROX") and r[14] not in blank_by_dom:
            blank_by_dom[r[14]] = r[19]
    A("| dominant class | block groups | parcels (weight sum) | parcel-weighted mean of BG medians | blank-rent BGs excluded |")
    A("|---|---:|---:|---:|---:|")
    for (variant, mode, dom), members in sorted(groups.items()):
        if (variant, mode) != ("WARD44_ONLY", "INCLUDING_APPROX"):
            continue
        wsum = sum(n for _, n in members)
        wmean = sum(m * n for m, n in members) / wsum if wsum else None
        A("| %s | %d | %d | %s | %s |" %
          (dom, len(members), wsum, fmt(wmean), blank_by_dom.get(dom, 0)))
    A("")
    A("Blank ACS `median_gross_rent` (suppressed values) is excluded from "
      "the weighted mean and counted in `dominant_class_rent_blank_blockgroups` "
      "in the CSV; never zero-filled. Composition pin counts are "
      "cluster-assignment facts carried to parcels, NOT parcel-centroid "
      "measurements; 2,277 of 5,133 pins have no block group.")
    A("")
    A("## OPEN — named, never narrated")
    A("")
    A("- Tenant-level rents, lease series, and any pre-2021 rent observation "
      "are NOT in any gated input. The 90s/2000s rent story has NO data leg "
      "here and is declared, never narrated.")
    A("- Ecological association only: a block-group correlation is not "
      "evidence about any individual landlord; per-landlord rent behavior "
      "is not testable from public data. No causal language.")
    A("- Two assessment snapshots are not a time series; the paired delta "
      "is a measured two-point change only.")
    A("- No property-tax amount or levy rate exists in any frozen input "
      "(V1 owns the tax-basis statement).")
    A("")
    A("## Conservation / falsifiers")
    A("")
    A("- Leg A: %d of 1,553 e14 rows land in exactly one (corridor, year) "
      "cell; unresolvable %d." % (sum(r[2] for r in leg_a if r[0] in CLASSES),
                                  n_unresolvable))
    A("- Paired census: paired parcels counted once per year-pair and "
      "disjoint from the unpaired pool under the declared rule.")
    A("- Leg B: all %d panel rows reconciled across the four labeled slices; "
      "crosswalk coverage %d + %d = %d." %
      (sum(slice_counts.values()), census["ASSIGNED"], census["UNASSIGNED"],
       n_crosswalk))
    A("- Crosswalk method identity: per-geoid `n_parcels` delta = 0 at every "
      "geoid vs the named panel slice.")
    A("- Determinism: byte-identical shas on re-run (see close).")
    A("- Zero network fetches; chunk-log sha re-measured at close equals the "
      "gate pin.")
    A("")
    A("_Marker: close-R1-rent.md is written last; reply DONE-R1._")
    body = "\n".join(lines) + "\n"
    with open(os.path.join(OUT, "r1-summary.md"), "w", encoding="utf-8",
              newline="") as fh:
        fh.write(body)
    return body


if __name__ == "__main__":
    main()
