# CLOSE — SEAT 1A CONTINUATION: Static Print Plates (27 PNGs)

**Verdict: DONE-PROD-1A**

## Charge & Gate A

- Charge file: `charges/CHARGE-PRODUCTION-MAP-RUN-v1.md`
- `sha256sum` = `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d` (Gate A PASS — exact match).

## Lineage

- Predecessor: Seat 1A renderer seat. It **emitted all 27 plate artifacts** and then **died on the turn budget** (35-turn cap), before its own final self-check.
- Predecessor log: `logs/SEAT-1A-PROD.log`. Final lines:
  > `Strong output. Let me check the runoff plate and fix the duplicated turnout caveat.`
  > `Warning: Reached maximum conversation turns (35). The response may be incomplete.`
- This continuation resumed from on-disk state (no rebuild of artifacts from scratch), inspected the flagged defect, fixed it, re-rendered, and ran Charge §4 falsifier 5 mechanically.

## Defect-fix note (found — re-rendered)

**Defect:** duplicated turnout caveat. `site/data/contests.json :: turnout_2026` already carries `caveatPrecincts = [{wardPrecinct: 44008, ...}]`, and `scripts/render_plates_d2.py` additionally appended an unconditional second 44008 note, so `ward-2026-turnout.png` rendered **two** 44008 anomaly caveats.

- Predecessor code (lines 573–574):
  `if contest["id"] == "turnout_2026": caveats.append("‡ 44008: 1,220 ballots > 736 registered — anomaly disclosed")`
- Fix (guard against an existing 44008 entry):
  ```
  if contest["id"] == "turnout_2026" and not any(
          c.get("wardPrecinct") == 44008 for c in contest.get("caveatPrecincts", [])):
      caveats.append("‡ 44008: 1,220 ballots > 736 registered — anomaly disclosed")
  ```
- Post-fix reconstruction of the rendered caveat list:
  `TURNOUT_CAVEAT_LIST= ['† 44008: reg_2026=736 < ballots_2026=1220 — registration anomaly']` → `N_CAVEATS=1` (duplicate removed).
- **All 27 plates were re-rendered** with `~/miniconda/bin/python scripts/render_plates_d2.py` → renderer reported `TOTAL 27 plates`.

## Charge §4 Falsifier 5 — RAW verification output

Command: `~/miniconda/bin/python` + PIL/numpy over `deliverables/production-run/plates/`.

**Counts / manifest:**
```
WARD_COUNT=6 PRECINCT_COUNT=21 TOTAL=27
WARD_MANIFEST_MATCH= True missing set() extra set()
PRECINCT_MANIFEST_MATCH= True missing set() extra set()
```

**Dimensions (all 27):**
```
ward-2023-runoff-johnson-vallas.png (3600, 2400) OK
ward-2024-2026-bch-surcharge-swing.png (3600, 2400) OK
ward-2024-bch-referendum.png (3600, 2400) OK
ward-2026-sbp-biggs.png (3600, 2400) OK
ward-2026-schoolboard-4a.png (3600, 2400) OK
ward-2026-turnout.png (3600, 2400) OK
precinct-44001.png (3600, 2400) OK
precinct-44002.png (3600, 2400) OK
precinct-44003.png (3600, 2400) OK
precinct-44004.png (3600, 2400) OK
precinct-44005.png (3600, 2400) OK
precinct-44006.png (3600, 2400) OK
precinct-44007.png (3600, 2400) OK
precinct-44008.png (3600, 2400) OK
precinct-44009.png (3600, 2400) OK
precinct-44010.png (3600, 2400) OK
precinct-44011.png (3600, 2400) OK
precinct-44012.png (3600, 2400) OK
precinct-44013.png (3600, 2400) OK
precinct-44014.png (3600, 2400) OK
precinct-44015.png (3600, 2400) OK
precinct-44016.png (3600, 2400) OK
precinct-44017.png (3600, 2400) OK
precinct-44018.png (3600, 2400) OK
precinct-44019.png (3600, 2400) OK
precinct-44020.png (3600, 2400) OK
precinct-44021.png (3600, 2400) OK
ALL_DIMS_OK= True
```

**Blank / single-color check (fail if any image ≥99% one RGB value):**
```
BLANK_FAILURES= NONE
MAX_SINGLE_COLOR_FRACTION=0.5254
```

**UNOFFICIAL badge check — top 320 px band, 2026 ward plates (PASS = ≥200 px #fef3c7 AND ≥50 px #9a5b13):**
```
ward-2026-schoolboard-4a.png: fill#fef3c7=116327 ink#9a5b13=13837 -> PASS
ward-2026-sbp-biggs.png: fill#fef3c7=116327 ink#9a5b13=13837 -> PASS
ward-2024-2026-bch-surcharge-swing.png: fill#fef3c7=116327 ink#9a5b13=13837 -> PASS
ward-2026-turnout.png: fill#fef3c7=116327 ink#9a5b13=13837 -> PASS
```
(Token source: `tokens/public-ledger.tokens.json :: status.unofficialFill=#fef3c7`, `status.unofficialInk=#9a5b13`.)

**Hardcoded data-hex scan:**
```
grep -c '#[0-9a-f]\{6\}' scripts/render_plates_d2.py  ->  0
```
Zero hardcoded hex literals (no data hexes; all colors drawn from tokens). Badge-test constants not needed as literals.

## Plates table (post-re-render)

| # | Plate | Bytes |
|---|-------|-------|
| 1 | ward/ward-2023-runoff-johnson-vallas.png | 516032 |
| 2 | ward/ward-2024-2026-bch-surcharge-swing.png | 523745 |
| 3 | ward/ward-2024-bch-referendum.png | 518500 |
| 4 | ward/ward-2026-sbp-biggs.png | 511798 |
| 5 | ward/ward-2026-schoolboard-4a.png | 512514 |
| 6 | ward/ward-2026-turnout.png | 514438 |
| 7 | precincts/precinct-44001.png | 465179 |
| 8 | precincts/precinct-44002.png | 655455 |
| 9 | precincts/precinct-44003.png | 568001 |
| 10 | precincts/precinct-44004.png | 481124 |
| 11 | precincts/precinct-44005.png | 589337 |
| 12 | precincts/precinct-44006.png | 571151 |
| 13 | precincts/precinct-44007.png | 470003 |
| 14 | precincts/precinct-44008.png | 546755 |
| 15 | precincts/precinct-44009.png | 611428 |
| 16 | precincts/precinct-44010.png | 589999 |
| 17 | precincts/precinct-44011.png | 780670 |
| 18 | precincts/precinct-44012.png | 715861 |
| 19 | precincts/precinct-44013.png | 763359 |
| 20 | precincts/precinct-44014.png | 581076 |
| 21 | precincts/precinct-44015.png | 545571 |
| 22 | precincts/precinct-44016.png | 667191 |
| 23 | precincts/precinct-44017.png | 518540 |
| 24 | precincts/precinct-44018.png | 616175 |
| 25 | precincts/precinct-44019.png | 729124 |
| 26 | precincts/precinct-44020.png | 732472 |
| 27 | precincts/precinct-44021.png | 697351 |

## OPEN items

- Turnout caveat dedup was verified programmatically (reconstructed caveat list = 1 entry) and by re-render; the PNG pixel content itself was not OCR-read. A visual spot-check of `ward-2026-turnout.png` legend band is optional.
- No `git commit` / `git push` performed (per brief).
- Charge §4 falsifiers 1–4 and 6 (tokens, ETL determinism, reconciliation, web app/payload/PII) are outside this seat's scope; not executed here.

DONE-PROD-1A
