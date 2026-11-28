# verdict-PE5 — Engineer second-angle review of five staged capture charges (S1–S5)

Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter, model openrouter/xiaomi/mimo-v2.6-pro. Not commandcode/GOAT, not Nous, not Xiaomi local CLI.

Seat: engineer, second angle (pairwise on architect's completion, verdict-PA5.md).
Subjects: five staged capture charges (S1 C1-CRIME-PANEL, S2 G1-DEMOGRAPHIC-PANEL, S3 X1-TAX-DELINQUENCY-CAPTURE, S4 P1-CONSTRUCTION-VALUE-SERIES, S5 V2-VACANT-LAND-INVENTORY).

sha256 verification (FIRST ACTION, all five, before any review):
- S1 /home/greenknight/ward44-model/attribution/CHARGE-ATTR-C1-CRIME-PANEL-v1.md — 345bf1c63ec8e9763b7757fa23ccfee93cb5be892ba79907c5c5e8abb0cf8dc5 — MATCH (pinned 345bf1c63ec8e9763b7757fa23ccfee93cb5be892ba79907c5c5e8abb0cf8dc5)
- S2 /home/greenknight/ward44-model/attribution/CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md — a3901541a413433d9d268ffdf1544b8f894c83193586ee53326f7f2082eb9e63 — MATCH
- S3 /home/greenknight/ward44-model/attribution/CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md — 26ae214aeaceaff1148599c50d1dbeee949413f7297cc5bb85eba4717b093022 — MATCH
- S4 /home/greenknight/ward44-model/attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md — 371e24a4862d8df94db0fa504e6fa15e58af749f085faae24eebf7d76525b767 — MATCH
- S5 /home/greenknight/ward44-model/attribution/CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md — ccb0921d4f478553ecf866ca9cdd90b06fc5f096e26f2c705ed0ae66b043340b — MATCH
All five match; review proceeds.

## HEADER VERDICTS
- S1 C1-CRIME-PANEL: SOUND-WITH-AMENDMENTS (PE5-S1-A1 BLOCKING: tract/block geography not in the frozen set — PA5's own repaired method presupposes M5, which is never frozen; concur PA5-S1-A1..A6).
- S2 G1-DEMOGRAPHIC-PANEL: SOUND-WITH-AMENDMENTS (concur PA5-S2-A1/A2 BLOCKING; PE5-S2-A1 BLOCKING: per-era output grain and conservation denominators unpinned).
- S3 X1-TAX-DELINQUENCY-CAPTURE: SOUND-WITH-AMENDMENTS (concur PA5-S3-A1 path BLOCKING, PA5-S3-A2/A4/A5/A6; REBUT PA5-S3-A3's pin10 slice `digits(pin)[-10:-1]` — 9-char slice cannot join the axis; PE5-S3-A1 supplies corrected rule + the undeclared axis ward-scoping join).
- S4 P1-CONSTRUCTION-VALUE-SERIES: SOUND-WITH-AMENDMENTS (concur PA5-S4-A1/A2/A3 BLOCKING class; PE5-S4-A1 extends PA5-A1 with the measured multi-pin ` | ` identity rule; PE5-S4-A2 records a pinned-figure difference: reported_cost blank = 752 PE5-measured vs 596 PA5-stated).
- S5 V2-VACANT-LAND-INVENTORY: SOUND-WITH-AMENDMENTS (concur PA5-S5-A1/A2 BLOCKING, A3–A7; PE5-S5-A1 BLOCKING: the summary's demolition-band cross-tab has no frozen source; PE5-S5-A2: footprint-ratio formula/area sources unpinned).

## S1 — CHARGE-ATTR-C1-CRIME-PANEL-v1

**PE5 verdict: SOUND-WITH-AMENDMENTS.** Position vs PA5: CONCUR PA5-S1-A1..A6 in full (ladder/STOP/size gate; universe pin; FBI-urable mapping deliverable; pinned boundary mode + partial 2026; operational acceptance; defect-ledger append). EXTEND with PE5-S1-A1 (BLOCKING) and PE5-S1-A2: PA5's repaired procedure still cannot run from the frozen set — both the incident→tract assignment and the ward-44 tract universe enumeration require the 2020 census block geography, and PA5-S1-A4's own replacement text ("falls on a 2020 census block") silently presupposes a file C1 never freezes.

### S1-A. EXECUTABILITY — FAIL AS WRITTEN (PE5-S1-A1 BLOCKING; concur PA5-S1-A1)
- Frozen inputs re-measured FIRST-ORDER at disk: M4 `cccea265973d…` MATCH; n2 axis `bd462753…` MATCH (5,133 data pin10). No other input is frozen.
- **PE5-S1-A1 (BLOCKING): the central computation's geography input is absent from the frozen set.** §ANALYSIS item 3 (incident → tract/block-group counts) needs census geography. The frozen set is M4 (ward polygon) + axis (pin table) only. Measured at disk: `verified/stage-1/M5-census-blocks-2020.csv`, sha256 `fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278` (38,784 data rows; columns `the_geom, block_full (15-char), tract_fips, ward, commarea, zip`) is the estate's block-geography surface (the same M5 the e22 build used for point-in-polygon). Under the only route verifiable at disk (incident lat/lon or block geocode → M5 block → tract), the seat must reach outside the frozen set — the R1-A1 genre. PA5-S1-A1 (ladder) does not close this; PA5-S1-A4's method text assumes exactly this file.
- Interpreter: PINS 1–7 (= TOKEN-COST-PINS.md, read at disk) pin metering/read-ordering/batching/write-first/tiering/cost/continuation — NO interpreter. The spatial step needs shapely/STRtree; estate rule: `~/miniconda/bin/python` (system python3 lacks numpy). XC-2 applies.
- Concur PA5-S1-A1: ladder names no host/dataset-id/size; probe not STOP-until-resolved; no size/no-citywide gate (FOLD-VP1 F1/F2/F9 class).

### S1-B. SPEC COMPLETENESS — GAPS (concur PA5-S1-A2/A3/A4; PE5-S1-A2 grain)
- Concur PA5-S1-A2 (universe/denominator unpinned), PA5-S1-A3 (FBI-urable mapping not a deliverable — contrast P1's mapping census), PA5-S1-A4 (edge rule self-declared; partial 2026 undeclared).
- **PE5 grain gap:** objective says "tract-year counts"; §ANALYSIS item 3 says "tract/block-group" while the artifact is `c1-tract-year-counts.csv`. Two readings (recorded below); amendment pins tract-year with block geoid as intermediate only.

### S1-C. ACCEPTANCE FALSIFIABILITY — NOT OPERATIONAL (concur PA5-S1-A5; XC-1)
- Concur: "every expected unit accounted or reasoned" has no pinned denominator; the fetch/determinism lines are the one-clause form (R1-A6/V1-A5 precedent not ported).
- Extend: "chunk-log sha recorded and unchanged at gate" names NO chunk-log path and no gate/close re-measurement pair — the mechanic itself is unwired. XC-1 supplies the named form (own stage chunk-log + historical-ledger immutability pin `69857ced…99a49`).

### S1-D. RISK & DEFECT COVERAGE — concur PA5-S1-A6; add geography vintage (PE5-S1-A2)
- PA5-S1-A6 items (row/incident/offense multiplicity; suppression; vocabulary drift; partial 2026) are the right failure classes; concur.
- **Missing:** geography vintage — 2020 blocks/tracts (and M4's 2022 ward vintage) applied to 2001–2026 incidents is a fixed-geography count, never era-native; boundary change inside the window is a basis fact.

### S1-E. COST/TOKEN DISCIPLINE — PASS (concur PA5-S1-E)
- Cap 100 for probe + ward-filtered ~25-year pull + aggregation is plausible but the heaviest of the five; the size ceiling (PA5-S1-A1) is what makes it safe. No cap change.

### S1-F. SCOPE DISCIPLINE — concur PA5-S1-F; M5 leak (PE5-S1-A1)
- Frozen pins MATCH. Missing host allowlist/dataset-id/size gate (PA5-S1-F) AND missing M5 freeze (PE5) — two frozen-set leaks of the same class.

### S1 AMBIGUITIES (both readings + evidence; no ambiguities file exists at disk — verdict-TE4 precedent: recorded here)
1. Tract-assignment route. Reading A: the published dataset carries a FIPS tract/block column used directly. Reading B: only obfuscated block text + lat/lon are published; tract derives by spatial join to M5. Evidence: charge says "block-level geocode"; defect 1 says "geocoding is block-level (obfuscated addresses) — spatial joins are block-anchored"; remote schema unverifiable at disk (review seat is no-fetch). Reading taken: B (freeze M5; it is also the only surface that can enumerate the ward-44 tract universe).
2. Output grain. Reading A: tract-year (objective + `c1-tract-year-counts.csv` name). Reading B: block-group-year ("tract/block-group" clause). Reading taken: A, pinned in PE5-S1-A1.
3. Edge-rule semantics. Reading A: the seat declares the inclusion rule at runtime ("the edge rule declared" = self-declared, decorative). Reading B: edge incidents are always included and the rule is merely recorded. Evidence: "edge incidents georeferenced to the ward boundary polygon are included with the edge rule declared". PA5-S1-A4 pins one deterministic rule (reading A sharpened to a pre-registered mode).

### S1 AMENDMENTS (PE5 numbering; patch-ready)

**PE5-S1-A1 (BLOCKING — freeze the block/tract geography, pin the assignment method and interpreter, pin the output grain; §FROZEN INPUTS + §ANALYSIS item 3).**
Exact text to change — §FROZEN INPUTS:
```
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
```
Replacement (append item 3):
```
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. verified/stage-1/M5-census-blocks-2020.csv
   sha256 fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278
   (2020 census blocks: the_geom, block_full 15-char, tract_fips — the
   only geography that can assign incidents to tracts and enumerate the
   ward-44 tract universe; 38,784 data rows)
```
AND exact text to change — §ANALYSIS item 3:
```
3. c1-tract-year-counts.csv: counts by year × class group ×
   tract/block-group; census reconciles to the incident row count.
   FALSIFIER: any count gap.
```
Replacement:
```
3. c1-tract-year-counts.csv: counts by year × class group × TRACT —
   output grain is TRACT-YEAR (objective + artifact name); census block
   is an intermediate only, never a second output grain. GEOGRAPHY
   ASSIGNMENT (one declared method): each incident's published block
   geocode / lat-lon is mapped to a 2020 census block of frozen input 3
   and its tract is M5 tract_fips (= block_full[:11]); any spatial step
   runs under ~/miniconda/bin/python with shapely (STRtree) — the
   estate interpreter (a bare python3 lacks numpy and is NOT the pinned
   interpreter). 2020-geography-for-2001-2026 basis caveat is DEFECT
   LEDGER item 4. Census reconciles BOTH ways: every incident row lands
   in exactly one (year, class, tract) cell and the cell sum equals the
   incident-row total (row count pinned in the probe); tracts with zero
   incidents are carried as zero, never dropped. FALSIFIER: any count
   gap, any incident row outside the pinned tract universe.
```
Why: the incident→tract aggregation and the universe enumeration both need M5; it is not frozen, so the charge's central computation is unexecutable from its own frozen inputs (R1-A1 genre), and PA5-S1-A4's repaired method presupposes it. The grain must be one pinned value. This item absorbs PA5-S1-A2's universe requirement at the tract level (c1-universe.csv enumeration can be added to PA5-S1-A2 as written).

**PE5-S1-A2 (defect ledger append: geography vintage; §DEFECT LEDGER, after item 3).**
Exact text to change — §DEFECT LEDGER item 3 (keep, then append 4):
```
3. The dataset is the CITY's record, not neighborhood experience;
   framing discipline (counts/rates only) is binding.
```
Replacement:
```
3. The dataset is the CITY's record, not neighborhood experience;
   framing discipline (counts/rates only) is binding.
4. 2020 census geography (M5) is applied to 2001–2026 incidents as a
   FIXED geography, and M4 is a 2022 ward vintage; tract/block/ward
   boundaries changed inside the window. Cells are fixed-geography
   counts, never era-native counts; the vintage is labeled in every
   cell header and cells are never compared across a boundary change as
   if era-native.
```
Why: applying 2020 geography to 25 years of incidents silently launders boundary change into count change.

**PE5-S1-A3: acceptance mechanics → apply XC-1 (capture-charge template) at §ACCEPTANCE items 3–4.** (Self-contained text in the CROSS-CUTTING AMENDMENTS section below.)

## S2 — CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1

**PE5 verdict: SOUND-WITH-AMENDMENTS.** Position vs PA5: CONCUR PA5-S2-A1..A5 in full (STOP-until-resolved ladder + no-citywide/size gate; income real/nominal basis + share denominators; pinned crosswalk source; operational acceptance; defect append). EXTEND with PE5-S2-A1 (BLOCKING): the panel's per-era output grain and the conservation census denominator are unpinned — the charge simultaneously says "finest published grain", "tract grain with 1990 reachability declared", and freezes a BLOCK-GROUP anchor "the panel extends backward from", so the geography level of a produced row is a runtime choice.

### S2-A. EXECUTABILITY — FAIL AS WRITTEN (concur PA5-S2-A1 BLOCKING)
- Frozen inputs re-measured: M4 `cccea265…` MATCH; e22 panel `1c9dc8fc…` MATCH at `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv` (the correct path; contrast S3's broken path). No tract/BG geography or crosswalk is frozen (PA5-S2-A3).
- Concur PA5-S2-A1: ladder names programs, not endpoints/table ids; no STOP-until-resolved; no size/no-citywide gate; "NHGIS-style archives" is not a resolvable rung.
- Interpreter: PINS 1–7 name none; default `~/miniconda/bin/python` binds (XC-2). The panel work is API/tabular — no geo stack needed if the crosswalk is a published table; if any point-in-polygon route is used it requires shapely (same pin).

### S2-B. SPEC COMPLETENESS — GAPS (concur PA5-S2-A2/A3; PE5-S2-A1 grain)
- Concur PA5-S2-A2 (income nominal-vs-real unlabeled across 1990–2024; share denominators — race/tenure/vacancy/education — unpinned) and PA5-S2-A3 (crosswalk source unpinned; "2010 tracer where published" is a runtime choice).
- **PE5-S2-A1:** the output grain is three-way ambiguous (readings below): objective "at the finest published grain"; probe check "tract grain with 1990 reachability declared"; frozen-input note "e22-blockgroup-panel.csv (the 2010+ block-group anchor the panel extends backward from)"; non-goal "no tract-level aggregation above published grain". A "geography × year × metric" row with no geography-level column lets a seat mix tract and block-group rows in one file.

### S2-C. ACCEPTANCE FALSIFIABILITY — NOT OPERATIONAL (concur PA5-S2-A4; XC-1; PE5-S2-A1)
- Concur the one-clause-form finding. Extend: the conservation line's "every expected unit" has no enumerated cell universe (which GEOIDs × which years); PE5-S2-A1's replacement enumerates it. Chunk-log mechanics unnamed (XC-1).

### S2-D. RISK & DEFECT COVERAGE — concur PA5-S2-A5
- PA5-S2-A5 (ACS overlapping 5-year periods are not change; 2010-vs-2020 tract break; group-quarters/universe shifts) are the right misses; MOE-carry and vintage handling are already in the charge. No further miss found.

### S2-E. COST/TOKEN DISCIPLINE — PASS (concur PA5-S2-E)
- Cap 100 plausible; the no-citywide GEOID-bounded query form (PA5-S2-A1) is what protects it. No cap change.

### S2-F. SCOPE DISCIPLINE — concur PA5-S2-F; anchor check
- Frozen pins MATCH. The e22 anchor's grain (block-group, 12-digit) is correctly named in the frozen-input note — but that is precisely why the per-era grain must be pinned (PE5-S2-A1): the anchor's grain and the probe check's "tract grain" disagree on their face.
- Non-goals sound (no causal language; R-B3; no aggregation above published grain).

### S2 AMBIGUITIES (both readings + evidence; recorded here, no ambiguities file at disk)
1. Output geography level per era. Reading A: unified TRACT grain for all eras (the 2010+ anchor mapped up to tract; "tract grain with 1990 reachability declared" read as the panel grain). Reading B: BLOCK-GROUP grain for 2010/2020/ACS (anchor grain "extends backward") with 1990/2000 carried as era-split TRACT rows and a per-row grain label. Evidence: the four quoted clauses above; defect ledger 3 ("1990 tract income data at tract grain") supports tract for 1990; the frozen-input anchor note supports block-group for 2010+. Reading taken: B (finest-published-grain per era, grain column carried); amendment pins it.
2. "Conservation census: every expected unit" — unit = geography×year cell vs metric cell. Evidence: §ANALYSIS item 2 is "geography × year × metric". Reading taken: geography×year cell per metric-series presence (enumerated GEOID lists × years).

### S2 AMENDMENTS (PE5 numbering; patch-ready)

**PE5-S2-A1 (BLOCKING — pin the per-era output grain and the conservation denominator; §SOURCE LADDER grain-check + §ANALYSIS item 2 + §ACCEPTANCE item 2).**
Exact text to change — §SOURCE LADDER grain-check line:
```
- GRAIN CHECK IN PROBE: tract grain with 1990 reachability declared;
  boundary vintage changes (1990/2000 tracts differ from 2010+) are
  handled by the declared crosswalk rule (2010 tracer where published)
  or carried as era-split panels, never silently spliced.
```
Replacement:
```
- GRAIN CHECK IN PROBE: the per-era output grain is PINNED before bulk:
  1990/2000 decennial rows are TRACT-grain (1990 reachability declared
  as now); 2010/2020 decennial and ACS rows are BLOCK-GROUP-grain (the
  frozen e22 anchor grain, 12-digit geoid). Every panel row carries a
  geography-level column (TRACT | BLOCK-GROUP) and era/vintage labels;
  eras and levels are never silently spliced. Boundary vintage changes
  (1990/2000 tracts differ from 2010+; 2010 differs from 2020) are
  handled by the PINNED crosswalk rule (PA5-S2-A3) or carried as
  era-split panels, never silently spliced.
```
AND exact text to change — §ANALYSIS item 2, the clause `with source-table citation per row and era/vintage labels.`
Replacement:
```
   with source-table citation per row, era/vintage labels, and the
   per-row geography-level column (TRACT | BLOCK-GROUP per the pinned
   era rule).
```
AND exact text to change — §ACCEPTANCE item 2:
```
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
```
Replacement:
```
- [ ] Conservation census: the expected cell universe is enumerated
      FIRST (the probe-declared ward-44 tract GEOID list × 1990/2000
      years, plus the probe-declared block-group GEOID list ×
      2010/2020/ACS years); every expected (geography × year) cell is
      present for each metric or reason-coded EMPTY:<named reason
      (e.g. unreachable-1990)>, never silently absent; zero-valued
      cells are carried as zero, never dropped. FALSIFIER: any silent
      cell, any count gap, or any row whose geography-level column does
      not match its era's pinned grain.
```
Why: with grain and denominator chosen at runtime, both the artifact and its conservation gate cannot fail; the anchor (block-group) and the probe check (tract) currently contradict each other on their face.

**PE5-S2-A2: acceptance mechanics → apply XC-1 (capture-charge template) at §ACCEPTANCE items 3–4.** (Self-contained text in CROSS-CUTTING below.)

## S3 — CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1

**PE5 verdict: SOUND-WITH-AMENDMENTS.** Position vs PA5: CONCUR PA5-S3-A1 (BLOCKING — broken frozen-input path; independently confirmed before PA5 read: `attribution/captures/e22-blockgroup-panel.csv` is ABSENT at disk; the sha `1c9dc8fc…` resolves at `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`, MATCH), CONCUR PA5-S3-A2 (ladder), PA5-S3-A4 (route claim vs V1 gap statement), PA5-S3-A5/A6. **REBUT PA5-S3-A3's pin-identity clause as written:** its replacement pins `pin10 = digits(pin)[-10:-1]` — a 9-character slice (and, read as `[-10:]`, the wrong end of the PIN) that can never match the axis pin10s. The e22 load_controls rule (verdict-RVA R1-A2, and my own read of the axis: pin10 values like `1420104001`) is **digits(pin)[:10] — the FIRST ten digits of the dash-stripped PIN**. PA5-S3-A3's amount/outcome/mechanism clauses stand; its pin-slice clause must be replaced by PE5-S3-A1. EXTEND: the ward scoping is undeclared — §ANALYSIS never says how countywide Treasurer/Clerk lists become "relevant to ward 44" nor where frozen input 1 (the axis) is consumed.

### S3-A. EXECUTABILITY — FAIL AS WRITTEN (PA5-S3-A1 BLOCKING, concur; PE5-S3-A1 BLOCKING)
- Frozen input 1: axis `bd462753…` MATCH. Frozen input 2: **path ABSENT** (see above) — the FIRST-ACTION sha verification cannot pass as written. Concur PA5-S3-A1's fix-and-declare-use-or-strike text.
- **PE5-S3-A1 (BLOCKING): the analysis text never executes the ward scoping.** x1-delinquency-panel.csv is "PIN × year" from countywide annual lists; the axis is frozen but unused in any declared join. Without a declared (pin → pin10 → axis) filter, the panel is countywide (a no-citywide/size problem, PA5-S3-A2) or the scoping is an unmeasured runtime choice. PIN identity is not stated anywhere (14-char published PIN vs 10-char axis pin10), and PA5's proposed slice is wrong (see above).
- Interpreter: PINS 1–7 name none; default `~/miniconda/bin/python` (XC-2). Tabular work; no geo stack needed.

### S3-B. SPEC COMPLETENESS — GAPS (PA5-S3-A3 concur on semantics/vocabulary; PE5-S3-A1 on identity)
- Concur PA5-S3-A3: amount semantics (tax vs total due vs tax+penalty+interest; per-installment vs annual) undeclared; blank-amount rule unstated (blanks stay blank, never 0 — F10 arms-length); scavenger outcome vocabulary unpinned; forfeiture vs scavenger-sale vs tax-judgment mechanisms must be named, never merged.
- PE5: add (pin10, year) dedup/row-identity rule and the axis-join scoping (amendment text below).

### S3-C. ACCEPTANCE FALSIFIABILITY — NOT OPERATIONAL (concur PA5-S3-A5; XC-1)
- One-clause fetch/determinism form; "every expected unit" unpinned (the expected universe = axis pin10 × year window, once PE5-S3-A1 names it). Chunk-log mechanics unnamed (XC-1).

### S3-D. RISK & DEFECT COVERAGE — concur PA5-S3-A6
- List-vs-current-status lag; mechanism split; PIN/dup/blanks — right classes. My addition folds into PE5-S3-A1: a wrong pin-slice rule is itself a defect class here (a silent join failure drops ward rows into "out of universe" or invents matches).

### S3-E. COST/TOKEN DISCIPLINE — PASS (concur PA5-S3-E)
- Cap 100 plausible; the size/no-citywide gate (PA5-S3-A2) is load-bearing (annual county lists can be large). No cap change.

### S3-F. SCOPE DISCIPLINE — PA5-S3-A1/A4 concur (verified)
- **X1 vs the V1 tax-gap statement (axis-F check, done at disk):** I read `attribution/analysis/v1-commval-tax/v1-tax-gap-statement.md` (gated artifact, named in my brief). It names **Capture A — Cook County Treasurer tax-bill history, per PIN** (route: county open-data portal (Socrata) Treasurer tax-bill history dataset; grain (pin, tax_year); columns pin14, pin10, tax_year, bill_amount, tax_amount, levy_rate, taxing_district_id, installment, payment_status, exemption_adjustment, appeal_flag, source_row_id) and **Capture B (alternative) — Assessor tax-calculation export**. `OPEN-CHARGES.md` item 6: "Tax-bill series capture (Treasurer) — named in V1's gap statement, not yet authored." X1's §PRIMARY OBJECTIVE claim that its route is "the same route that can later carry the tax-bill series (named companion capture)" **conflates a different dataset with V1's Capture A** (same host family, different product). PA5-S3-A4's reconciliation text is correct; concur and adopt. X1 does not otherwise duplicate V1's captures (X1's non-goal correctly excludes tax-bill computation).
- Concur the dead-pin point (PA5-S3-A1): e22 is frozen as "the appeal/reduction panel cross-reference" but §ANALYSIS never consumes it — declare the join or strike it.

### S3 AMBIGUITIES (both readings + evidence; recorded here)
1. "the same route that can later carry the tax-bill series". Reading A: same HOST (Treasurer open data), different dataset — the delinquency exports merely share the host with the future tax-bill capture. Reading B: the same DATASET/route — the delinquency export IS the tax-bill series source. Evidence: V1 gap statement names a distinct tax-bill-history dataset with its own columns; X1 non-goal says "the Treasurer bill capture is a separate named charge". Reading taken: A (PA5-S3-A4 text).
2. PIN identity for the axis join. Reading A: pin10 = first ten digits of dash-stripped PIN (e22 rule). Reading B: some other slice (PA5-S3-A3's `[-10:-1]` text). Evidence: axis pin10 values are 10-char prefixes of the 14-char e13/keypin forms (e.g. keypin `14-20-104-023-0000` → `1420104007`); verdict-RVA R1-A2 states the e22 load_controls rule explicitly. Reading taken: A.

### S3 AMENDMENTS (PE5 numbering; patch-ready)

**PE5-S3-A1 (BLOCKING — pin10 derivation CORRECTED + ward-scoping axis join declared; §ANALYSIS items 2–3).**
Exact text to change — §ANALYSIS item 2:
```
2. x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as
   published.
```
Replacement:
```
2. x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as
   published. WARD SCOPING + PIN IDENTITY (declared before any count):
   the panel is scoped to ward 44 by joining each published PIN to
   frozen input 1 (n2 axis) on pin10, where pin10 = the FIRST TEN
   digits of the dash-stripped PIN (digits(pin)[:10] — the e22
   load_controls rule; NOT digits(pin)[-10:-1], which is a 9-char slice
   and cannot match the axis, and NOT the last ten digits). Rows whose
   pin10 is absent from the axis 5,133 set are declared
   OUT-OF-UNIVERSE, counted, never silently dropped. ROW IDENTITY:
   (pin10, year) may repeat in a source list; a declared dedup rule
   (e.g. row-ordinal carry) is written before any count and both raw
   and distinct counts are carried. AMOUNT SEMANTICS declared per
   source column (tax only vs total due vs tax+penalty+interest;
   per-installment vs annual); blank amount stays BLANK, never 0.
```
AND exact text to change — §ANALYSIS item 3, the clause `3. x1-scavenger-record.csv: scavenger-sale cycles — PIN, sale date, outcome as published;`
Replacement:
```
3. x1-scavenger-record.csv: scavenger-sale cycles — PIN (normalized by
   the same digits(pin)[:10] rule for the axis join), sale date,
   outcome as published under a PINNED outcome code list (raw code
   carried verbatim AND its declaration), with forfeiture vs
   scavenger-sale vs tax-judgment mechanisms named separately, never
   merged; duplicate (pin10, sale-date) rows handled by the declared
   row-ordinal rule;
```
Why: the charge's central filter (county lists → ward 44) is undeclared, its PIN identity is unstated, and the architect's proposed slice is mechanically wrong — a silent join failure would either empty the panel or leak countywide rows. PA5-S3-A3's amount/outcome/mechanism substance is preserved above.

**PE5-S3-A2: acceptance mechanics → apply XC-1 (capture-charge template) at §ACCEPTANCE items 3–4.** (Self-contained text in CROSS-CUTTING below.)

## S4 — CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1

**PE5 verdict: SOUND-WITH-AMENDMENTS.** Position vs PA5: CONCUR PA5-S4-A1 (BLOCKING — pin→corridor join + UNASSIGNED bucket + conservation census; independently measured: pin_list blank on 8,901/18,336 = 48.56%), CONCUR PA5-S4-A2 (9-value vocabulary incl. en-dash `PERMIT – EXPRESS PERMIT PROGRAM`; channel labels ≠ work classes — independently confirmed), CONCUR PA5-S4-A3 (BLOCKING — the pinned `t13-precinct-universe.csv` has NO year column; header measured `ward_precinct,in_stage2_current,stage8_distinct_pin10_n,crosswalk_legacy_full_text,crosswalk_rows,crosswalk_weight_sum,demolition_permits_n`; the year-dimensioned artifacts are `t13-year-contrast.csv` / `t13-precinct-year-demolition.csv`, both measured), CONCUR PA5-S4-A5 (defects). EXTEND PE5-S4-A1: PA5-A1's corridor rule handles BLANK pin_list but not MULTI-pin pin_list — measured 172 rows carry 2–15 pins separated by ` | ` (sample `1709400021 | 1709400022`), which can straddle corridor classes; a permit must count exactly once. EXTEND PE5-S4-A2: measured difference on `reported_cost` blanks (see D).

### S4-A. EXECUTABILITY — PASS ON FROZEN PINS; ONE BROKEN CROSS-REF (PA5-S4-A3, concur) + PE5-S4-A1 identity gap
- Frozen inputs re-measured: e5 `554c8289…` MATCH (18,336 rows); axis `bd462753…` MATCH (5,133); t13-precinct-universe `86b8d74c…` MATCH (but see A3). Issue-year range measured 2006–2026 — the charge's declared window is CONFIRMED by disk.
- Concur PA5-S4-A3: "the demolition-band years cross-referenced as counts only" cannot be computed from the pinned file (no year dimension).
- PE5-S4-A1: the join e5 pin_list → axis is the only corridor route (e5 has lat/lon but no corridor geometry is frozen); measured pin_list structure: blank 8,901; single pin10 9,263; multi-pin 172 rows (lengths 23/36/49/62/101/127/153/179, separator ` | `). Without single-count identity rules the conservation gate cannot be written.
- Interpreter: PINS 1–7 name none; default `~/miniconda/bin/python` (XC-2). Pure tabular analysis; no deps beyond stdlib/pandas-class work.

### S4-B. SPEC COMPLETENESS — concur PA5-S4-A1/A2; PE5-S4-A1 multi-pin
- Mapping-census deliverable ("applied as written, never re-tuned") is the right shape (best of the five). PA5-S4-A2's requirement (each of the 9 values → EXACTLY ONE class; en-dash exact-string match; EXPRESS/EASY = OTHER-CHANNEL, never inferred from `work_description`) concur — my census measured the same 9 values and counts (express 5,456 / easy 4,395 / renovation 3,786 / signs 1,945 / new 975 / wrecking 653 / elevator 630 / scaffolding 364 / reinstate 132).
- PE5: multi-pin identity + per-year conservation denominators (amendment below).

### S4-C. ACCEPTANCE FALSIFIABILITY — TOO THIN (PA5-S4-A1 concur; XC-1)
- Two items only (determinism; zero-fetch), both one-clause form. No conservation gate — uniquely among the five charges. Concur PA5-S4-A1's conservation replacement; XC-1 for the NO-FETCH/chunk-log mechanics (this is a NO-FETCH seat: the historical-ledger immutability pin applies).

### S4-D. RISK & DEFECT COVERAGE — concur PA5-S4-A5; record a measured difference (PE5-S4-A2)
- Concur: 48.5% no-PIN corridor loss; EXPRESS/EASY channel-vs-work-class; blank/zero cost and status handling must be named.
- **Measured difference (reported, never tuned):** `reported_cost` blank = **752 of 18,336 (PE5 measured; empty-string count, 0 None, 0 whitespace-only; 17,584 present)**. PA5's evidence base states "reported_cost present 17,740/18,336" (= 596 blank). The two runs disagree by 156 rows; per estate rule the difference is reported and the gate re-measures at disk. Additionally 453 present rows carry a literal `'0'` value — present but zero; never imputed, never treated as missing.

### S4-E. COST/TOKEN DISCIPLINE — PASS (concur PA5-S4-E)
- Cap 60 for an 18,336-row on-disk analysis is comfortable. No change.

### S4-F. SCOPE DISCIPLINE — pins good; PA5-S4-A3 the only wrong artifact; PE5-S4-A1 join scope
- All three frozen pins MATCH. Non-goals sound (declared values applicant-stated; no narrative; no cross-corpus joins beyond the axis). "corridor" ambiguity recorded below.

### S4 AMBIGUITIES (both readings + evidence; recorded here)
1. "corridor" dimension. Reading A: the axis `class` value (CORRIDOR-COMMERCIAL / RESIDENTIAL-STREET / OTHER / UNCLASSIFIABLE-ADDRESS — measured counts 745/2,170/2,196/22). Reading B: the axis `street` value (CLARK ST, ROSCOE ST, …). Evidence: B1's own `b1-density-by-corridor.csv` uses `corridor_class` with axis class values (house convention); the axis carries both columns; the charge says only "per corridor". Reading taken: A (PA5-S4-A1 agrees); the street column may be carried as a secondary split, never mixed into the class buckets.
2. Multi-pin permit attribution. Reading A: count once under a representative rule. Reading B: count once per (pin, class) pair (fractional/weighted). Evidence: 172 measured multi-pin rows; the deliverable is permit COUNTS by cell. Reading taken: A (PE5-S4-A1).

### S4 AMENDMENTS (PE5 numbering; patch-ready)

**PE5-S4-A1 (BLOCKING — pin identity incl. multi-pin, UNASSIGNED buckets, conservation; §ANALYSIS item 2 + §ACCEPTANCE. Supersedes/absorbs PA5-S4-A1's §ANALYSIS clause; apply PA5-S4-A1's §ACCEPTANCE replacement or the equivalent below).**
Exact text to change — §ANALYSIS item 2:
```
2. p1-value-series.csv: year × corridor × class — permit count and
   declared construction-value sum (present-n declared per cell;
   values as recorded, never imputed).
```
Replacement:
```
2. p1-value-series.csv: year × corridor × class — permit count and
   declared construction-value sum (present-n declared per cell;
   values as recorded, never imputed). CORRIDOR = axis `class`
   (reading A; street carried only as a declared secondary split).
   CORRIDOR JOIN + PIN IDENTITY (declared before any count): corridor
   is reached via e5 pin_list → pin10 = digits(pin)[:10] → n2 axis
   (frozen input 2). Measured pin_list structure: BLANK on 8,901/18,336
   (48.56%); single pin10 on 9,263; MULTI-pin on 172 rows with 2–15
   pins separated by ' | '. A permit is counted EXACTLY ONCE: single-
   pin permits under their axis class; multi-pin permits whose pins all
   share one class under that class, else UNASSIGNED-MULTI; blank or
   off-axis pin_list → UNASSIGNED-NO-PIN. UNASSIGNED-* are first-class
   corridor values, never dropped, never backfilled. Conservation: the
   per-year sum over ALL corridor buckets (incl. UNASSIGNED-*) equals
   that year's e5 row count (measured 2006=307 … 2026=619).
```
AND exact text to change — §ACCEPTANCE (both lines):
```
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha unchanged. FALSIFIER: any fetch event or sha change.
```
Replacement:
```
- [ ] Conservation census: every one of the 18,336 e5 rows lands in
      exactly one (year × corridor × class) cell or an UNASSIGNED-*/ 
      UNMAPPED-TYPE bucket; each year's bucket sum equals that year's
      row count. FALSIFIER: any row counted twice, any row missing
      from every bucket, or any bucket-sum gap.
- [ ] Determinism + zero-fetch: apply XC-1 (NO-FETCH template) verbatim.
```
Why: half the corpus has no PIN and 172 rows have several; without single-count identity the per-corridor counts and the conservation denominator are both unfalsifiable; the charge currently has no conservation gate at all.

**PE5-S4-A2 (record the measured reported_cost difference + zero handling; §DEFECT LEDGER, replace item 6 of PA5-S4-A5's append or append as item 6).**
Exact text to change — (PA5-S4-A5's appended item 6, or §DEFECT LEDGER item 3 if applied standalone):
```
6. reported_cost is blank on 596 of 18,336 rows and may be 0 as
   recorded; present-n is declared per cell and blanks/zeros are never
   imputed. permit_status is blank on many rows; status is not a basis
   for inclusion.
```
Replacement:
```
6. reported_cost is BLANK on 752 of 18,336 rows (PE5 measured: empty
   strings, 0 None, 0 whitespace-only → 17,584 present; the architect
   run measured 596 blank / 17,740 present — the difference of 156
   rows is REPORTED, never tuned; the gate re-measures at disk and any
   further difference is enumerated). 453 present rows carry a literal
   '0' — present but zero, never imputed and never counted missing.
   present-n is declared per cell; blanks/zeros are never imputed.
   permit_status is blank on many rows; status is not a basis for
   inclusion.
```
Why: pinned-figure discipline — two seat runs disagree on a measured count; the ledger carries the difference and the gate is the arbiter, not either seat.

**PE5-S4-A3: acceptance mechanics → XC-1 (NO-FETCH template) at §ACCEPTANCE.** (Self-contained text in CROSS-CUTTING below.)

## S5 — CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1

**PE5 verdict: SOUND-WITH-AMENDMENTS.** Position vs PA5: CONCUR PA5-S5-A1 (BLOCKING — N4/B1 directory inputs carry no dispatch-time sha; container-invariant per-file pin form), PA5-S5-A2 (BLOCKING — e13 class vocabulary is 202–297 residential only, no vacant-land class; class-anchored VACANT leg cannot fire; EMPTY route adopted), PA5-S5-A3 (e13 class-year rule; mixed-format years), PA5-S5-A4 (threshold self-declared = decorative; e14 parking rung ~empty and unpinned), PA5-S5-A5 (universe + class-census deliverable), PA5-S5-A6 (operational acceptance), PA5-S5-A7 (defects). EXTEND PE5-S5-A1 (BLOCKING): §ANALYSIS item 3's "cross-tab vs the demolition bands (placed wrecking pins now vacant = the teardown-lot cohort)" consumes NO frozen input — the wrecking-pin surface and band-year series live in artifacts V2 never freezes. EXTEND PE5-S5-A2: the footprint-ratio computation itself (area fields, units, formula) is undefined even after PA5-S5-A4 pins its threshold.

### S5-A. EXECUTABILITY — CONDITIONAL; TWO BLOCKERS (PA5-S5-A1/A2; PE5-S5-A1)
- Dependency guards are correct and satisfiable: N4 close + B1 close at disk; B1's close states "N4 dependency GATED"; both output sets present (`n4-parcels-ward44.geojson`, `n4-taxpin-vs-physical.csv`; `b1-footprint-by-pin.csv`, `b1-footprints-ward44.geojson`). Concur PA5-S5-A1: "sha pinned in the close at first read" is not a dispatch-time pin.
- Concur PA5-S5-A2 (independently measured before PA5 read): e13 `84c6c79b…` MATCH; 83,588 rows; distinct `class` = 21 values, ALL in 202–297 (residential); no 1xx/9xx vacant-land code exists in the pinned "vacancy signal". The V2 rule ("assessor class in the vacant-compatible set (declared list from the class census)") has no vacant codes to draw from — either the set is empty or a seat invents it. PA5-S5-A2's EMPTY: route (pin a real vacant-class source or return EMPTY and never weaken to footprint-absence) is adopted.
- **PE5-S5-A1 (BLOCKING): the demolition-band cross-tab has no source in the frozen set.** §ANALYSIS item 3 requires "placed wrecking pins now vacant" and "demolition bands". Measured at disk: the placed-wrecking-pin surface is `attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv` (columns incl. `pin10, wrecking_permits` — sample value `2733834:2016-04-14`, plus `sell_through_ordering`); the band-year series is `attribution/analysis/t13-demolition/t13-year-contrast.csv` (cols `year,wrecking_permits_n,description_demolition_permits_n,…`) and/or `t13-precinct-year-demolition.csv` (cols `precinct,year,…`). None is among V2's frozen inputs 1–4. As written the cross-tab either runs on an unfrozen source (frozen-set violation) or does not run.
- Interpreter: PINS 1–7 name none; default `~/miniconda/bin/python` (XC-2); geo joins (B1/N4) need shapely in the pinned interpreter.
- Concur PA5-S5-A4's e14 measurement (independently re-measured: `parking` nonblank 0/1,553; `parkingsf` nonblank 5/1,553) and its unpinned status (e14 is not frozen in V2).

### S5-B. SPEC COMPLETENESS — concur PA5-S5-A3/A4/A5; PE5-S5-A2 ratio formula
- Concur: no e13 class-year rule (latest-year-per-PIN convention; mixed-format years measured `2024.0`,`2025.0`,`2026.0`); "declared threshold" is seat-chosen (decorative gate); the class census is referenced but not a deliverable; the count universe (axis 5,133 pin10 vs N4 physical parcels) is unnamed.
- **PE5-S5-A2:** "footprint ratio" has no defined computation: ratio of WHAT to WHAT (B1 per-pin `footprint_area_m2_sum` vs N4 parcel area), under what assignment (B1 already assigns footprints to pin10), in what units. House precedent exists: B1's `b1-density-by-corridor.csv` records `ratio_basis` = "footprint_projection_m2 / N4 area_m2 (EPSG:6454); GROUND-COVERAGE, NOT GFA/parcel". The formula must be declared, applied as written.

### S5-C. ACCEPTANCE FALSIFIABILITY — best of the five; needs PA5-S5-A5 + XC-1
- The every-axis-PIN census (exactly once as BUILT / VACANT / PARKING-SUSPECT / UNRESOLVED) is the right two-sided shape; the class-anchored falsifier is genuinely mechanical once the class set is pinned (PA5-S5-A2/A5).
- Determinism/NO-FETCH one-clause form → XC-1 (NO-FETCH template; this is a NO-FETCH seat: historical-ledger immutability pin applies).

### S5-D. RISK & DEFECT COVERAGE — concur PA5-S5-A7; two notes
- Concur the three appends (class-source coverage failure; empty e14 parking surrogate; class-year drift) and the e19 correction — with a measured nuance: `t13-year-contrast.csv` DOES carry an aggregate `e19_transitions_n` column (measured), but no per-PIN e19 onset artifact exists at disk, so V2's per-PIN "cross-tab with e19 condition onsets" view remains OPEN and uncomputed; the ledger text should say exactly that.
- PE5-S5-A1's missing cross-tab source is itself the fourth miss (a deliverable with no input).

### S5-E. COST/TOKEN DISCIPLINE — PASS (concur PA5-S5-E)
- Cap 60 for N4+B1 joins + an 83,588-row CSV is plausible; thinnest headroom of the two analysis charges. No change.

### S5-F. SCOPE DISCIPLINE — concur PA5-S5-F; two leaks
- Axis `bd462753…` MATCH; e13 `84c6c79b…` MATCH. Dependency STOP guards good. Leaks: N4/B1 unpinned at dispatch (PA5-S5-A1); e14 referenced but unfrozen and ~empty (PA5-S5-A4); demolition/wrecking artifacts referenced but unfrozen (PE5-S5-A1).

### S5 AMBIGUITIES (both readings + evidence; recorded here)
1. Source of the "vacant-compatible set". Reading A: derived from the pinned e13 class census (the charge's own words). Reading B: derived from a published assessor class-code dictionary (vacant-land codes), with e13 only supplying per-PIN class values. Evidence: e13's measured vocabulary is 202–297 residential only — under reading A the set cannot contain vacant-land codes, so the rule cannot fire (PA5-S5-A2). Reading taken: B or EMPTY (PA5-S5-A2's STOP/EMPTY rule).
2. "footprint ratio" definition. Reading A: sum of footprint areas assigned to the PIN ÷ parcel area (ground-coverage style, B1 precedent). Reading B: presence-only proxy (footprint count-based). Evidence: the charge juxtaposes "footprint ratio near zero" with "footprint presence (none / present)" columns and B1's measured area sums exist per pin10. Reading taken: A (PE5-S5-A2).

### S5 AMENDMENTS (PE5 numbering; patch-ready)

**PE5-S5-A1 (BLOCKING — freeze the demolition-band/wrecking-pin cross-tab sources or declare the clause EMPTY; §FROZEN INPUTS + §ANALYSIS item 3).**
Exact text to change — §FROZEN INPUTS (after item 4):
```
4. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (class codes as the assessor's own vacancy signal)
```
Replacement (append items 5–6):
```
4. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (class codes as the assessor's own vacancy signal)
5. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   (the placed wrecking-pin surface: pin10 + wrecking_permits — sha
   recorded at first read and re-measured at close)
6. attribution/analysis/t13-demolition/t13-year-contrast.csv
   (the demolition-band year series: year × wrecking/demolition counts
   — sha recorded at first read and re-measured at close)
```
AND exact text to change — §ANALYSIS item 3, the clause `cross-tab vs the demolition bands (placed wrecking pins now vacant = the teardown-lot cohort, counted, no causal language);`
Replacement:
```
   cross-tab vs the demolition bands ONLY over frozen inputs 5–6
   (teardown-lot cohort = pin10s with a wrecking placement per
   deeds-parcels-wave1.csv that appear as VACANT in
   v2-vacant-parcels.csv; band years from t13-year-contrast.csv),
   counted, no causal language; if inputs 5–6 are not frozen at
   dispatch this clause is EMPTY:unfrozen-input and the cohort is NOT
   computed — never computed from an unfrozen source;
```
Why: the clause's only inputs live outside the frozen set; as written the deliverable either violates frozen-input discipline or silently omits its own headline cohort.

**PE5-S5-A2 (pin the footprint-ratio computation; §ANALYSIS item 2. Composes with PA5-S5-A4 — PA5's threshold/EMPTY/e14-retirement text is adopted; this item supplies the missing formula).**
Exact text to change — §ANALYSIS item 2, the clause `parcels whose footprint ratio < declared threshold with parking-indicative class or e14 parking fields —`
Replacement:
```
   parcels whose FOOTPRINT RATIO — defined as (B1 footprint_area sum
   per pin10 from b1-footprint-by-pin.csv) ÷ (N4 parcel area per
   pin10, area field and EPSG declared in the close — the B1 house
   convention is footprint_projection_m2 / N4 area_m2, EPSG:6454,
   GROUND-COVERAGE) — is below a PRE-REGISTERED threshold
   (PA5-S5-A4: declared in v2-rule-declaration.md before any count,
   applied as written, never re-tuned), AND whose class is
   parking-indicative per the class census. The e14 "parking fields"
   rung is RETIRED (measured e14 parking nonblank 0/1,553; parkingsf
   5/1,553; e14 is not frozen in this charge) —
```
Why: a ratio without a pinned formula/area source is a second runtime choice sitting under a runtime threshold; the gate must be able to recompute it.

**PE5-S5-A3: acceptance mechanics → XC-1 (NO-FETCH template) at §ACCEPTANCE items 3–4.** (Self-contained text in CROSS-CUTTING below.)

**PE5-S5-A4 (e19 wording precision; §DEFECT LEDGER item 3 — minor, complements PA5-S5-A7).**
Exact text to change — `cross-tab with e19 condition onsets is a named secondary view, not computed here.`
Replacement:
```
   cross-tab with e19 condition onsets is a named secondary view, not
   computed here: no per-PIN e19 onset artifact exists at disk (only
   the aggregate e19_transitions_n column of
   t13-demolition/t13-year-contrast.csv), so the view is OPEN and
   never implied.
```

## CROSS-CUTTING AMENDMENTS (PE5 numbering; self-contained; referenced by PE5-S1-A3, PE5-S2-A2, PE5-S3-A2, PE5-S4-A3, PE5-S5-A3)

**XC-1 (operational fetch/determinism acceptance with NAMED chunk-log mechanics; §ACCEPTANCE of all five charges).**
The five charges carry the one-clause form ("chunk-log sha recorded and unchanged at gate" / "chunk-log sha unchanged") with no log path, no gate/close re-measurement pair, no prohibited-event list, and no re-run-not-rewrite clause — the exact defect R1-A6/V1-A5 repaired under the RVA template. Mechanics must be coherent per seat type: a CAPTURE seat's own chunk-log GROWS during the capture (so "unchanged" can only mean recorded-at-close and unchanged thereafter), while the historical estate fetch ledger must never be rewritten; a NO-FETCH seat must not touch any ledger. Templates:

CAPTURE template — replace §ACCEPTANCE items 3–4 of S1/S2/S3 with:
```
- [ ] Fetch discipline: hosts ONLY the probe-pinned host(s); the
      allowed host(s) are pinned before the first fetch. The seat's own
      stage chunk-log (attribution/captures/<stage>/chunk-log.csv) carries
      one row per fetch attempt (including retries) with url, host,
      http_status, bytes, and sha256 of the response bytes (the
      crs-deeds-wrecking-v1/chunk-log.csv row schema is the precedent);
      at close the seat records the chunk-log sha256, and the gate
      RE-MEASURES it and asserts equality. The historical ledger
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv is
      re-measured at gate AND at close and asserted unchanged at
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49
      (no history rewrite). FALSIFIER: a foreign host, a fetch absent
      from the chunk-log, a missing chunk-log row, chunk-log sha drift
      after close, or any historical-ledger sha change.
- [ ] Determinism: derived CSVs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
```

NO-FETCH template — replace §ACCEPTANCE determinism/fetch lines of S4/S5 with:
```
- [ ] Determinism: outputs are re-produced by RE-RUNNING the same build
      procedure (not by paraphrase or re-write); byte-identical shas
      required. FALSIFIER: any re-run sha drift.
- [ ] Zero network fetches: no webfetch, web_search, curl, or any
      HTTP/browser/search tool event in the seat's persisted opencode
      session transcript; the only network-host strings are inert text
      already present in frozen inputs. The seat re-measures
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256 at
      gate AND at close and asserts equality with
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49.
      FALSIFIER: any fetch/search tool event or any chunk-log sha change.
```
(tool-event names are the opencode lane's surface; the RVA cmd-lane naming is the convention source, adapt per lane.)
Why: a gate that cannot name the log it measures cannot fail; "unchanged at gate" for a capture seat is incoherent unless the measurement points are named.

**XC-2 (interpreter pin; append to the PINS block of all five charges).**
Exact text to change — the line `Session persisted; costUsd measured. Tiering: flash tier.` in each charge.
Replacement:
```
Session persisted; costUsd measured. Tiering: flash tier.
INTERPRETER: ~/miniconda/bin/python (the estate interpreter; numpy and
shapely present; a bare system python3 lacks numpy and is NOT the
pinned interpreter). Any spatial or numeric step runs under it.
```
Why: PINS 1–7 (TOKEN-COST-PINS.md) pin metering/continuation discipline but no interpreter; the estate rule supplies the default, and C1's point-in-polygon and V2's geo joins cannot run on a bare python3.

## Program-wide note (axis F)

- All five charges re-state "PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1"; read at disk, that block is TOKEN-COST-PINS.md's seven pins (metering, read-ordering, batching, write-first, tiering, cost accounting, continuation-over-re-dispatch) — coherent across the five, with the interpreter gap covered by XC-2.
- Cross-charge consistency: S2/S3 pin the same e22 artifact sha `1c9dc8fc…` at different paths (S3's broken — PA5-S3-A1 fixes to S2's path); X1↔V1 tax-gap statement checked and reconciled (PA5-S3-A4); S4/S5 both cross-reference demolition surfaces (S4 via t13 artifacts per PA5-S4-A3; S5 via PE5-S5-A1) — after repair both point at the same measured year-dimensioned artifacts; S5's dependency guards (N4/B1) are the only inter-capture dependencies and are correctly STOP-guarded.
- PA5's program-wide findings (no-citywide bar on S1/S2/S3; ward-universe pinning; shared one-clause template drift) are confirmed and their repairs are the operative gate input alongside this file's items.
## Meter
T1 turns≈32/150 at verdict close (batched read-only census; five subject reads, two permitted precedent reads, verdict-PA5 read after sha verification; no corpus re-reads; no fetches; no subject edits).
Cost: measured from the opencode session DB (`/home/greenknight/.local/share/opencode/opencode.db`, table `session`) — the ACTUAL lane observed. Session `ses_ddf891ab1ffe0Mte2rRPVyGzMG`, model `{"id":"xiaomi/mimo-v2.6-pro","providerID":"openrouter","variant":"default"}` (opencode lane via OpenRouter). Measured `session.cost` = **$0.1425470262** at the pre-final-write read (tokens_input 159,603; tokens_output 25,856; tokens_reasoning 43,961; tokens_cache_read 3,438,592). Never estimated; the final meter/marker write adds marginal cost.

## Declared absences
- No subject files were edited (read-only review).
- No verdict-PA/PE/PJ file other than verdict-PA5.md was read, per protocol.
- No rm/delete issued; no commit issued (none requested).

JUDGE-COMPLETE
