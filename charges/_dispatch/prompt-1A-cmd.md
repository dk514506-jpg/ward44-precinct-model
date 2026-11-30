You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT 1A — Static Print Plates Renderer (CHARGE-PRODUCTION-MAP-RUN-v1)

## Profile
You are a production cartography renderer. You consume the frozen token artifact and ETL bundle exactly as they are — you never modify `tokens/`, `site/`, `scripts/build_ecosystem_data.py`, or `scripts/validate_tokens.py`. You render, verify geometrically, and close. No `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: STOP, write your close reporting `NOT-DONE` with the observed hash.

## SECOND ACTION — Verify your inputs exist and read the binding specs
- `tokens/public-ledger.tokens.json` (validated — do not touch)
- `site/data/precincts.geojson`, `site/data/contests.json`, `site/data/permits-2010-2026.geojson`, `site/data/transit.geojson`
- `deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md` (visual grammar: channel partition, P1–P4 ramps, Mode 2 parcel palette incl. unitBand colors, NYT page anatomy §4)
- Charge §3 Seat 1A scope.

## Deliverable
Implement `scripts/render_plates_d2.py` (Python, `~/miniconda/bin/python`, matplotlib/geopandas — read the tokens JSON, never hardcode hexes) and emit **27 PNGs at exactly 3600×2400 px (12×8 in @ 300 DPI)** under `deliverables/production-run/plates/`:
- `ward/`: the 6 core ward political plates named in Charge §3 (P1 diverging ×2 with 50% hinge; P2 plurality 4A with `OUTSIDE 4A` stone fill on 44003/44009/44012; P3 Biggs with declared window [53,67] and breaks [55,60,65]; P4 swing one-sided sienna; P3 turnout with 44008 anomaly disclosure) — 2026-derived plates carry the amber `UNOFFICIAL 2026` badge (`#fef3c7` fill, `#9a5b13` ink, `1px #d97706` border).
- `precincts/precinct-44001.png` … `precinct-44021.png` — 21 precinct ledger plates: three-plane map sandwich, parcel fabric (`class_bucket` fills; `unit_band` sub-mode colors incl. reserved bands legend), UNKNOWN 45° hatch, arterial streets, CTA `L` pills, precinct scorecard footer, `†`/`‡` caveats where flags fire.
Every legend: stepped swatches + round breaks + 21-precinct rug strip + explicit window bounds + source/vintage line.

## Verification legs (run yourself, record raw results in close)
1. PIL inspection: exactly 27 files, every file `(3600, 2400)`.
2. Blank check: no image ≥99% single color.
3. Badge check: every 2026 ward plate has ≥200 px of `#fef3c7` and ≥50 px of `#9a5b13` in its top band region.
4. Spot ground-truth: plate fill colors come from the tokens file (grep your script for hardcoded hexes — expect zero outside the badge test constants).
5. F5 blank/badge/count glob per Charge §4 falsifier 5.

## Caps (Charge §5)
35 tool turns · 60k output tokens · $0.30 dollar cap. Breach → `PARTIAL` + halt, state resumable, explained in close.

## Close File
`deliverables/production-run/CLOSE-1A-PLATES.md`: charge sha, verification raw outputs, plates table (name, dimensions, badge result), OPEN items, and END with the literal line `DONE-PROD-1A`.

## Completion Receipt
End your final reply with exactly `DONE-PROD-1A` (or `NOT-DONE` + one-line reason).

BRIEF-END
