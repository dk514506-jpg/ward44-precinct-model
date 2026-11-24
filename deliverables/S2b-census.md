# S2b census — BCH 2024 per-precinct extraction

Status: COMPLETE WITH DECLARED GAP (citywide PASS; precinct-level BCH absent from pinned source)

## 0. Input pin
- `verified/stage-2/E5-proc-2024-03-19-bch.pdf` (889,932 bytes)
- sha256 `23487352039cd94b6c3551af3fd1005ac5f97b12623aff413d0a0687920987c4` — MATCHES manifest (verified 2026-11-23).
- No re-download, no network. Extraction date 2026-11-23.

## 1. Method
1. `pdfinfo` → 30 pages, letter, AcroForm, created 2024-04-08.
2. `pdftotext -layout` (poppler 24.02.0) → 1,742 lines, scratch copy only.
3. `pdftotext -raw` used to disambiguate the two-column page flow and confirm the
   BCH block.
4. Located the BCH block by the exact label resolved from the ballot-question text
   (`Amending the Real Estate Transfer Tax`), then read its reported-precincts line,
   Yes/No counts, and printed percentages.
5. All numerics parsed after stripping thousands commas; percentages re-derived from
   the integer counts rather than trusted from print.
6. No per-precinct BCH rows exist in this file (see §2), so no precinct parse was
   attempted. W44 turnout (registered/ballots) was cross-checked against the pinned
   precinct file E3 (`E3-2024GP-isbe.csv`), which the Stage-2 manifest already states
   "does NOT contain BCH or any referenda — offices only."

## 2. Source structure / extraction fidelity
Page map (30 pages, verified page-by-page):
- p1 cover; p2–p6 "Ballots Cast by District"; p7–p10 "Statistics";
- p11–p29 "Summary Report - Official Results"; p30 certification/signatures.

**Finding: E5 is the *Summary Report*, not a precinct tabulation.** The manifest
(`manifests/stage-2-manifest.md` line 33) labels E5 "official canvass (precinct
tabulation)", but the pinned file contains only citywide contest totals plus
per-ward/precinct-count rollups. Verified by:
- page map above: no per-precinct section on any page;
- `grep -E "W44|44001|Ward 44 Precinct|P0[1-9]"` → zero precinct-level BCH rows;
- `pdfdetach -list` → 0 embedded files; AcroForm is present but irrelevant (no
  precinct data layer);
- the only W44-specific rows are ballots-by-ward and precinct *counts*
  (44th Ward: 21 precincts reported), never Yes/No.

BCH block verbatim (`pdftotext -raw`, PDF p.29 = printed p.28, right column beside
`Ward Committeeperson, Rep 44th`):
```
Amending the Real Estate Transfer Tax
( 1291 of 1291 precincts reported )
Yes 169,492 47.83%
No 184,890 52.17%
Total 354,382
```
Layout-mode fidelity note: pages 11–29 are two-column. `-layout` preserves the
side-by-side columns (BCH label appears at layout line 1632 next to the 44th Ward
committeeperson column); `-raw` reads it linearly. Both agree on all five values.
No OCR used; no characters dropped.

## 3. Citywide cross-check — PASS (exact)
| check | expected (manifest) | parsed | delta |
|---|---|---|---|
| Yes | 169,492 | 169,492 | 0 |
| No | 184,890 | 184,890 | 0 |
| Yes % | 47.83 | 47.83 | 0 |
| No % | 52.17 | 52.17 | 0 |
| precincts reported | 1291/1291 | 1291/1291 | 0 |

Independent arithmetic:
- 169,492 + 184,890 = 354,382 = printed Total → PASS.
- 169,492 / 354,382 = 47.8275% → 47.83; 184,890 / 354,382 = 52.1725% → 52.17 → PASS.
- Percentages sum 100.00 → PASS.

No tuning; the printed values were reproduced exactly.

## 4. Ward 44
**BCH precinct-level Yes/No for Ward 44 is NOT PRESENT in E5.** It cannot be
extracted, and no substitute/synthetic values were inserted.

Measured W44 turnout (source: E3 precinct rows, blank-contest rows = total ballots):
- 21 precincts, pcts 01–21, all 21 present.
- registered sum = 32,517; ballots sum = 11,562.
- Cross-source check: E5 "Ballots Cast by District" 44th Ward = DEM 10,279 +
  REP 1,047 + LIB 0 + NON 236 = **11,562**; E3 W44 ballots sum = **11,562**;
  delta = **0**. PASS.
- Per-precinct ballots ≤ registered for all 21 rows. PASS.
- E5-confirmed W44 precinct count = 21/21.

What the manifest asked for but E5 cannot supply: per-precinct `yes`, `no`, and
per-precinct BCH reporting status. These remain blank in the output table and are
declared here rather than filled.

Choice (per manifest §4): **W44-only + citywide totals**, not all 1,291. Extracting
all 1,291 would add only turnout (already available from E3) and still no BCH
precinct signal; effort would not buy information.

## 5. Outputs
- `tables/bch_2024_citywide.csv` — measured citywide BCH record (E5 p.29).
  - sha256 `3d7aa7332832cd7c53331b6b06b9525353d57b7330529205932c29cae16b7c74`
  - 307 bytes.
- `tables/bch_2024_precincts.csv` — 21 W44 rows; `registered`/`ballots` measured
  from E3 (cross-verified to E5 Ward 44 total); `yes`/`no`/`ballots_reported`
  deliberately EMPTY (GAP).
  - sha256 `0ae18f9441f93b34c1d3d8594ba5f8f0b91f2eaafa6c05b511b3fbd50ce5a327`
  - 575 bytes.
  - Schema exactly: `ward,precinct,ward_precinct,registered,ballots,yes,no,ballots_reported`
  - `precinct` zero-padded 2-digit; `ward_precinct` zero-padded 5-digit (44001–44021).

## 6. Acceptance ledger
| criterion | verdict |
|---|---|
| citywide cross-check passes or discrepancy reported verbatim | **PASS** (exact, §3) |
| W44: 21 rows | **PASS** (21 rows, §4) |
| W44: Yes+No ≤ ballots | **UNTESTABLE — DECLARED GAP** (no precinct Yes/No in E5) |
| W44 registered/ballots plausible | **PASS** (ballots ≤ registered; sums to E5 ward total) |
| census: method, fidelity, CSV sha256 | **PASS** (§1, §2, §5) |

## 7. Discrepancy / gap declaration (verbatim, never tuned)
Manifest expectation: "official canvass (precinct tabulation) … Ward 44 = rows for
wards 44, precincts 01-21 … Yes, No."
Observed source: `Proc-2024-03-19_0.pdf` is the 30-page **Summary Report — Official
Results**; the BCH question appears once, citywide, with no precinct breakdown.
Consequence: the Deliverable `tables/bch_2024_precincts.csv` is a turnout shell with
empty BCH columns. Closing the BCH precinct gap requires a different, per-precinct
canvass source (not in this manifest) — reported for orchestrator/principal ruling;
nothing was fetched.

Seat verdict: extraction complete to the limit of the pinned source; citywide check
exact; precinct BCH declared absent. No synthetic values.

S2B-OK
