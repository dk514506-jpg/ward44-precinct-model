#!/usr/bin/env python3
"""Validate tokens/public-ledger.tokens.json against the six ARCHITECTURE §2.1 invariants.

Exit 0 iff all six invariants PASS. Exit non-zero on any failure.
Invariant 4 uses the WCAG 2.x relative-luminance formula verbatim (sRGB
linearization + L = 0.2126R + 0.7152G + 0.0722B), rounded to 2 decimals.
"""
import json
import re
import sys

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
ALLOWED_TOPOLOGY = {
    "diverging_split",
    "plurality_margin",
    "sequential_share",
    "directional_swing",
}


def walk_hex(obj, out):
    if isinstance(obj, str):
        if HEX_RE.match(obj):
            out.add(obj.lower())
    elif isinstance(obj, dict):
        for v in obj.values():
            walk_hex(v, out)
    elif isinstance(obj, list):
        for v in obj:
            walk_hex(v, out)


def channels(h):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))


def is_achromatic(h):
    r, g, b = channels(h)
    return r == g == b


def rel_luminance(h):
    r, g, b = channels(h)

    def lin(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = rel_luminance(a), rel_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


def get(obj, dotted):
    cur = obj
    for part in dotted.split("."):
        cur = cur[part]
    return cur


def main(path):
    with open(path, "r", encoding="utf-8") as f:
        tok = json.load(f)

    errors = []
    passes = []

    # Invariant 1 — zero chromatic chrome/status overlap with ramps/lenses.
    chrome, status, data = set(), set(), set()
    walk_hex(tok.get("chrome", {}), chrome)
    walk_hex(tok.get("status", {}), status)
    walk_hex(tok.get("politicalRamps", {}), data)
    walk_hex(tok.get("contextLenses", {}), data)
    overlap = {
        h for h in (chrome | status) & data
        if h != "#ffffff" and not is_achromatic(h)
    }
    if overlap:
        errors.append(f"inv1 chromatic overlap: {sorted(overlap)}")
    else:
        passes.append("inv1 zero-chromatic-overlap")

    # Invariant 2 — boundary hierarchy ratio >= 5.0.
    lw = tok["lineWeights"]
    ratio = lw["precinctBoundaryPx"] / lw["parcelEdgePx"]
    if ratio < 5.0:
        errors.append(f"inv2 ratio {ratio:.3f} < 5.0")
    else:
        passes.append(f"inv2 ratio={ratio:.3f}")

    # Invariant 3 — ward envelope dominance.
    if not lw["wardOuterBoundaryPx"] > lw["precinctBoundaryPx"]:
        errors.append("inv3 wardOuter <= precinctBoundary")
    else:
        passes.append("inv3 ward-dominance")

    # Invariant 4 — WCAG AA (>= 4.5:1) on the pinned pairs.
    pairs = [
        ("surfaces.inkPrimary", "surfaces.canvas"),
        ("surfaces.inkPrimary", "surfaces.panel"),
        ("surfaces.inkPrimary", "surfaces.mapPaper"),
        ("chrome.activeText", "chrome.activeFill"),
        ("status.unofficialInk", "status.unofficialFill"),
    ]
    for fg, bg in pairs:
        r = contrast(get(tok, fg), get(tok, bg))
        if r < 4.5:
            errors.append(f"inv4 contrast {fg} on {bg} = {r} < 4.5")
        else:
            passes.append(f"inv4 {fg}/{bg}=({r})")

    # Invariant 5 — every ramp declares an explicit topology.
    for name, ramp in tok["politicalRamps"].items():
        if ramp.get("topology") not in ALLOWED_TOPOLOGY:
            errors.append(f"inv5 ramp {name} bad topology {ramp.get('topology')!r}")
    if not any(e.startswith("inv5") for e in errors):
        passes.append("inv5 topology-tagging")

    # Invariant 6 — zero raw-red leak.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().lower()
    leaked = [c for c in ("#c62828", "#d62728") if c in text]
    if leaked:
        errors.append(f"inv6 raw-red leak: {leaked}")
    else:
        passes.append("inv6 zero-raw-red")

    for p in passes:
        print(f"PASS {p}")
    for e in errors:
        print(f"FAIL {e}")
    if errors:
        print(f"RESULT FAIL ({len(errors)} invariant failure(s))")
        return 1
    print("RESULT PASS (all six invariants)")
    return 0


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "tokens/public-ledger.tokens.json"
    sys.exit(main(target))
