I'll start by reading the charge document, then verify every data-access claim at disk.
I'll review this adversarially. Let me set up a task plan and verify every path at disk.
Let me verify all 12 frozen-input paths exist and get sizes/mtimes.
All 12 paths exist. Now let me get accurate headers and row counts via a CSV-aware reader.
All row counts match claims. But R6 has 503,941 rows — far more than "2022-2026 / 5,097 pin10" implies. Let me inspect year coverage and key formats critically.
Critical gaps emerging: R6, SLICE-A, and Assessor captures lack `pin10`. Let me verify key formats, pin10 derivation feasibility, universe overlap, and implicit files.
Universe = 5,137 pin10 confirmed. R6/SLICE-A/Assessor all need `pin10 = pin14[:10]` derivation; R6 is county-wide (only 5,097/34,578 in universe). Let me check dash claims and locate implicit files.
Assessor pins have no dashes (contradicts "dashed pin14"). Two manifest paths miss — let me locate them and check sha coverage.
Let me examine the manifests to see which inputs' shas are actually covered.
Manifest SHAS cover slices/histval/appeals but not R6 or the parcel universe. Let me compute actual shas, check stage-5/stage-8 manifests, and locate the donor dossier's 5 entities + BJB and class semantics.
Shas are all on disk, but R6 and parcel-universe shas aren't in the manifests the charge names. Let me check the donor dossier, class semantics, and the workspace scope.
Let me verify grain/duplication issues that could hide silent gaps in the joins.
VERDICT: CONFORMANT-WITH-CONDITIONS — all 12 inputs exist on disk with claimed row counts and needed value columns, but three inputs lack the `pin10` key the charge's joins assume, and several named dependencies are mispathed or under-specified; conditions below must be resolved before dispatch.

DATA-ACCESS TABLE (measured at disk; base `/home/greenknight/ward44-model`; sha verified against named manifest where applicable):

| # | Input (charge path) | Exists | Rows: claimed / measured | Needed columns present | Result |
|---|---|---|---|---|---|
| 1 | tables/w44_parcels_stage8.csv | yes | 5,230 / 5,230; 5,137 distinct, 93 dup rows / 49 dup PINs ✓ | pin10, pin14, property_class, r6_class | PASS |
| 2 | slice-b-parcel-addresses.csv | yes | 457,565 / 457,565 ✓ | pin10, year, owner_address_name, mail_address_name ✓ | PASS |
| 3 | slice-a-parcel-sales.csv | yes | 35,985 / 35,985 ✓ | sale_price ✓, year present but mixed ('2013.0','2025','2025.0'); **no pin10** (pin is 14-digit) | **FAIL** (G5 key) |
| 4 | R6-assessed-values.csv | yes | 503,941 (2022:100,885 … 2026:100,607) ✓ | mailed/certified/board_tot, class ✓; **no pin10**; 101,947 pin14 / 34,578 derived pin10, only 5,097 in universe | **FAIL** (G3/G5 key) |
| 5 | histval-uzyt-m557.csv | yes | 367,868 / 367,868; 1999-2021 all 23 yrs ✓ | mailed/cert/board_tot, class, pin10 ✓; **no owner names** (D1/G1 correctly excludes from clustering) | PASS |
| 6 | histval-tnes-dgyi.csv | yes | 195,723 / 195,723; 2010-2020 ✓ | year, class, pin10 ✓ | PASS |
| 7 | slice-appeals-bor-7pny-nedm.csv | yes | 120,697 / 120,697; 2010-2025 ✓ | native pin10 ✓, tax_year, appellant, attny, attorney_firstname/lastname/firmname, pin_dash ✓ | PASS |
| 8 | slice-appeals-assessor-y282-6ig3.csv | yes | 42,070 / 42,070; measured 1999:265, 2000:7,241, 2003:3, 2004:1, 2020:1, 2021-2026 | agent_name ✓; **no pin10**; **zero pins contain dashes** (pin is 14-digit) | **FAIL** (G4 key + "dashed pin14" claim) |
| 9 | slice-historical-4f2q-h3b7.csv | yes | 6,980 / 6,980 ✓ (manifest says 16,549; charge declares "logical rows"); no names ✓ | context only | PASS |
| 10 | slice-j-tax-sale-buyers.csv | yes | 209 / 209 ✓ | buyer_name ✓ | PASS |
| 11 | donor_entity_roster.csv | yes | 95 / 95 ✓ | entity/variant fields | PASS |
| 12 | donor_property_hits.csv | yes | 137 / 137 ✓ | roster_match_string, pin10, evidence | PASS |
| — | REFERENCE-MANIFEST-2e.csv | yes, but at `dossier-2e/slices/`, not `dossier-2e/` | — | covers #2,#3,#9,#10,#5? (histval in own manifest) | **FAIL** (path) |
| — | source_manifest_appeals.csv | yes, but at `dossier-2e/dossier-work/i-appeals/`, not `.../captures/` | — | covers #7,#8 shas ✓ | **FAIL** (path) |
| — | source_manifest_histval.csv / Seat A&B handoffs (close-a.md, close-b.md) | yes | — | shas for #5,#6 / #11,#12 match disk ✓ | PASS |
| — | R6 sha (75d7bc96…) / universe sha (24775f4d…) | on disk only in `deliverables/S5-census.md` / `i-appeals/scout_appeals.md`, **not in charge-named manifests** | — | — | **FAIL** (G0) |
| — | Stage-8b class semantics `tables/class_translation.csv` | yes | 54 codes ✓ | code→bucket, ambiguous; **no tax-relevance field**, path not in charge | **FAIL** (G6) |
| — | donor dossier / PLAN / workspace d-ownership | yes | — | 5 confirmed entities + BJB ✓; workspace empty & owner-writable ✓ | PASS |

All 12 computed sha256 values match their producing manifests (no sha mismatch). Overlap years HISTVAL↔R6 = none (1999-2021 / 2022-2026), so "reconcile if any" is moot.

FINDINGS:
1. BLOCKER — Charge §FROZEN INPUTS #4/#3 and G3/G5: R6 and SLICE-A have no `pin10`; joins "per pin10" will KeyError. pin10=pin14[:10] is derivable (universe shows 14213130520000→1421313052), but the charge never states the derivation. G0 STOP rule makes an unstated key error fatal.
2. MAJOR — Charge §G3 and DEFECT LEDGER D3: HISTVAL and R6 are pin14-grain with ~3–20 rows per pin10-year (e.g. 1420108039/1999 has 6 distinct pin14 values; R6 1405102036/2022 has ≥5 condo units). "per pin10-year mailed/certified/board" needs a declared sum/rollup; D3 covers only column/basis differences, not cardinality. A3 falsifiers "dropped pin10-year" / "reduction vs missing baseline" are triggerable.
3. MAJOR — Charge §FROZEN #8 / G4: "dashed pin14" is false (0/42,070 Assessor pins contain '-'), and the claimed "1999-2004" coverage is largely absent (2001/2002 zero; 2003=3, 2004=1; stray 2020=1). Year label must be corrected.
4. MAJOR — Charge §G1: "De-duplicate on (pin10, year)" would collapse co-owners — SLICE-B pin10-year 1420118044/2018 has many distinct owner strings. De-dup must be on (pin10,year,owner_name) or clustering loses members.
5. MAJOR — Charge §G0/SHAS: R6 and parcel-universe shas are not in named manifests; REFERENCE-MANIFEST and source_manifest_appeals paths are implicit/wrong. A0 ("an input skipped") is triggerable.
6. MAJOR — Charge §G6: "tax-relevant" marking has no on-disk field; `class_translation.csv` gives code→bucket only and is not named in the charge.
7. MINOR — Charge §RULING/ACCEPTANCE A7/A8: the "facts-only grep list" and "standing schema" for close-report-d.md are referenced but never enumerated/imported; A7/A8 not operationally defined.
8. MINOR — Charge §G5/SLICE-A: year strings mix int/float forms ('2013.0','2025','2025.0'); same-year assessment matching needs explicit normalization or it drops sales.

POINTS OF IMPROVEMENT:
1. Add a pin10-derivation line (pin14[:10]) to every 14-digit source and a universe-filter note for county-wide R6 (5,097/34,578 pin10).
2. State the condo/unit aggregation policy once, binding G3/G5.
3. Give full paths for both manifests and the class-translation table in the frozen-input table.
4. Import the 15 editorial grep stems verbatim.
5. Declare SLICE-A year normalization and the 1999-2021 no-counterpart exclusion count.

WHAT IS MISSING:
1. `pin10` column in R6, SLICE-A, Assessor capture (derivable, not present).
2. Correct manifest paths for REFERENCE-MANIFEST-2e.csv and source_manifest_appeals.csv.
3. Manifest entries for R6 sha and parcel-universe sha.
4. An explicit tax-relevance/class-direction field for G6.
5. The enumerated grep list and close-report-d schema.

BASIS: Read CHARGE-2E-SEATD-OWNERSHIP-v1.md; csv-aware row/header/year/cardinality counts on all 12 inputs; pin10 derivation and universe-overlap checks; sha256 on all 12 files vs REFERENCE-MANIFEST-2e.csv, source_manifest_histval.csv, source_manifest_appeals.csv, close-a.md, close-b.md; read donor-development-dossier.md §summary, PLAN-seatD-ownership.md, tables/class_translation.csv, stage-8-manifest.md, GATES-2e.md; verified d-ownership workspace writable.
