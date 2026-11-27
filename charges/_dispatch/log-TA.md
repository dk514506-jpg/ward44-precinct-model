All four charges byte-unchanged; verdict file complete (867 lines, 21 amendments, all six axes per subject, closing marker present).

DONE-TA

Verdict at `attribution/reviews/verdict-TA.md` — S1 N4 **UNSOUND**, S2 Z1 / S3 B1 / S4 T1 **SOUND-WITH-AMENDMENTS**.

The decisive disk findings the engineer body should build on:
- **N4's premise is false** — parcel geometry already exists (`raw/stage-8/P1-parcels-2021-ward.geojson`, 5,230 polygons/5,137 PIN10), and the physical-parcel answer is derivable from the frozen address file + e13 tieback (~5,108) with no download.
- **N4's declared dedup method is falsified** — geometry-identity produces 33 groups of *distinct* PINs (41 false collapses) and misses the 49 multi-part single parcels.
- **"5,144" is a partition sum, not a PIN count** (5,133 distinct; 11 double-counts), and its base is M1 while the join target is M2 (98 parcels/83 PINs move between 44004↔44008).
- **B1's cross-check universe is a residential subset** — e13 covers 2,925 of 5,133 PINs (43% absent, all commercial), and `char_bldg_sf` is per-*card* in ft².
- **T1 cannot run as written** — no frozen input carries PIN coordinates (P1 does), and no station on disk carries route attribution, so "Brown Line" needs a declared roster (Paulina absent from the OSM set).

Metering: `T1 turns≈45/150`, measured `usage.costUsd` **$0.144271164** (89 records) from session `7ee08174….jsonl`. Containment: only `verdict-TA.md` authored; charges byte-identical; no deletions, no commits, zero fetches.
