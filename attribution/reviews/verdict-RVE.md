# VERDICT — Body RVE (engineer angle: mechanical executability; three-body blind review of R1 + V1)

S1 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-R1-RENT-READOUT-v1.md`
S1 charge sha256 (verified FIRST ACTION): `1fa92f3f63ef557bf30e7b61e360f962b52b8d98c392c3c15370e0ccd5053a8d` — MATCH, review proceeds.
S2 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md`
S2 charge sha256 (verified FIRST ACTION): `13467eac11347745bdb3e2968665cd104664741bc140f3f608104186e1f877f8` — MATCH, review proceeds.
Precedent shas re-measured before reading: `attribution/reviews/verdict-NQ.md` `bbd0ab9b0b104cbd490adf85804a17c423394c89663983c4ffd280668ec534b6` MATCH; `attribution/analysis/n2-corridor/close-N2-corridor.md` `f4a8e95973c171f79f2bc24c739257adeb95c0418c634cc9a799254c3cd0be7e` MATCH.

## HEADER VERDICTS

S1 (R1 rent readout): **SOUND-WITH-AMENDMENTS** (R1-A1 is BLOCKING)
S2 (V1 commval/tax basis): **SOUND-WITH-AMENDMENTS** (no independent blocker; V1 is dependency-gated on R1 and inherits R1's amended rules)

## LANE / BILLING (verbatim per brief)

This seat runs on the cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.

## METERING

T1 turns=7/50 at verdict authoring (sha verification, schema surveys, and precedent reads batched into 5 shell/read calls; verdict write is the next turn). Session persisted. Measured `usage.costUsd` from this seat's persisted cmd session ledger (`/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/4851a163-aefb-42cf-a77b-b824c3facb64.jsonl`, `"costUsd"` records summed, no estimates): 5 records, **$0.009440778** measured at last read before verdict write (the write adds ≤1 further record).

## METHOD

Judged the CHARGE TEXT ONLY (neither analysis has run). Every named frozen input verified at disk read-only: all 6 shared frozen-input shas re-measured with sha256sum (6/6 MATCH, full values in Axis F); e14 header + universe censused (1,553 rows; years {2021: 761, 2024: 792} ONLY; 775 distinct keypin; 718 pins in >1 year; 1,492 (keypin,year) cells; 23 multi-row cells, max 4 rows/cell); e22 panel censused (196 rows = WARD44_ONLY 97 [51 INCLUDING_APPROX + 46 EXCLUDING_APPROX] + CITYWIDE_IN_UNIVERSE 99 [52 + 47]; 51 distinct WARD44_ONLY geoids; median_gross_rent, n_rent_blank, mean_effective_rate, n_effective_rate_blank, mean_certified_value, n_certified_value_blank, n_parcels, appeal_success_rate all present); M5 censused (38,784 rows, block_full 15-digit on every row, WKT polygons present); axis censused (5,133 data rows under a leading `#` caveat line; CORRIDOR-COMMERCIAL 745 / RESIDENTIAL-STREET 2,170 / OTHER 2,196 / UNCLASSIFIABLE-ADDRESS 22; commercial streets CLARK 248 / SOUTHPORT 190 / BELMONT 161 / HALSTED 146 — identical to the N2 close's pin-grain census); build script read in full (the recorded method); e22-close.md read in full; the recorded method's two data dependencies checked for existence and sha at disk; chunk-log sha re-measured (`69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` MATCH); T13R PINS incorporation target confirmed to exist (header grep only — substance not re-verified, out of this seat's permitted read set; declared absence). No charge edited; no fetches; no sibling verdict reads; no verdict-* file read other than verdict-NQ.md.

---

# S1 (R1) AXES

## S1-A. EXECUTABILITY — CONDITIONAL PASS (needs R1-A1, R1-A2)

- What resolves cleanly: all 6 frozen-input shas re-measured MATCH (e14 `439ddeba…7211`; e22 panel `1c9dc8fc…f2d9`; build script `0e349a04…38d7`; M5 `fe280065…d278`; axis `bd462753…8a79`; e22-close `d9af0fa8…4c66`). e14 carries every column leg A names (keypin, year, adj_rent_sf, finalmarketvalue, caprate, noi, egi) plus incomemarketvalue and owner/taxpayer for the exclusion-only rule; e14's year column holds exactly {2021, 2024} so "(corridor, year 2021/2024)" covers the whole file; e22 carries every column leg B names; M5 carries `block_full` (15-digit geoid) + `the_geom` WKT, sufficient for point-in-block. The keypin→pin10 derivation IS recorded inside the frozen set — build script line 264 (`strip non-digits, first ten digits`) and e22-close "Join keys" ("by the first ten digits of `keypin`") — so the leg-A join needs zero improvisation. Chunk-log sha pinned in-charge and re-measured MATCH.
- **FAIL-1 (blocking): the recorded method's data dependencies are not frozen inputs (R1-A1).** The e22 build's block assignment is CLUSTER-level, not pin-level: `assign_block_groups()` (build script l.188–209) reads `pip_audit.csv` cluster lon/lat and places THOSE in M5 polygons; pins reach a block only via `pin10_cluster_map.csv` (pin10→cluster_id). Neither file is in the frozen list. "Re-running the e22 build's block-assignment method" is therefore unexecutable from the frozen set: the seat must either read unpinned files (scope leak — the N2-A9 precedent treats reaching outside the frozen set as a defect to close pre-dispatch) or improvise a different pin→point rule (a guess). Both files exist at disk with shas that equal the build script's own SHA_PIN values (double-sourced): `pin10_cluster_map.csv` `e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce`, `pip_audit.csv` `0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae`. R1-A1 appends them as frozen inputs 7–8. Zero-fetch is preserved — this is a pinning omission, not a capture gap.
- **FAIL-2: the paired-delta rule has no row for multi-row parcels (R1-A2).** e14 measured: 23 (keypin, year) cells carry >1 row (max 4). A parcel with 4 rows in 2024 has no defined adj_rent_sf/finalmarketvalue to pair against its 2021 row; the seat improvises. R1-A2 pins the consolidation rule.

## S1-B. SPEC COMPLETENESS — FAIL AS WRITTEN (R1-A3, R1-A4 required)

- **B1: leg B's boundary_mode is unnamed (R1-A3).** "e22 WARD44_ONLY panel rows × block group" is 97 rows across TWO boundary modes (51 INCLUDING_APPROX + 46 EXCLUDING_APPROX, measured; geoid sets differ by mode). Which mode is the readout and which is sensitivity is nowhere stated — the seat chooses, and the choice changes every denominator. R1-A3 pins INCLUDING_APPROX as readout with EXCLUDING_APPROX carried as a labeled sensitivity column (the panel's own convention).
- **B2: leg B's reconcile equation is ambiguous (R1-A3).** "e22 WARD44_ONLY rows reconcile to the panel row count exactly" — 97 (WARD44_ONLY) vs 196 (full panel) are both defensible readings of "the panel row count"; one of them makes the falsifier fire on a correct run. R1-A3 replaces it with the measured equation.
- **B3: the leg-A "corridor" cell is undefined (R1-A4).** The axis is 4-way classified; only 745 pins are CORRIDOR-COMMERCIAL across four streets. "Every e14 row with a resolvable corridor lands in exactly one (corridor, year) cell" never says leg A's universe is commercial-class pins with corridor = axis street, nor where the 2,170 residential / 2,196 OTHER / 22 UNCLASSIFIABLE joins go. "Resolvable corridor" is not an operation until R1-A4 defines it.
- **B4: "parcel-weighted summary" weight unnamed (R1-A3).** Weighted by the crosswalk's pin counts or by the panel's n_parcels — different objects. R1-A3 names the crosswalk pin count as the weight and requires the weight column printed.
- Workable as written: the coverage-census design (assigned + unassigned-with-reason) can reconcile to 5,133 — the recorded method assigns only ~2,856 of 5,133 pins (e22-close measured census: 2,277 pin-without-bg), so R1-A3 makes the equation explicit (assigned + unassigned = 5,133, never zero-filled) so an honest run cannot look like a count gap.

## S1-C. ACCEPTANCE FALSIFIABILITY — PASS WITH R1-A3, R1-A5 HARDENING

- Leg A conservation, paired census (disjoint pools), determinism (byte-identical re-runs), and NO-FETCH (chunk-log sha equality) are two-sided and mechanical. The chunk-log sha is pinned inline — further than N1 got per NQ. Pass in substance.
- **Harden 1 (R1-A5): "within declared tolerance" is a seat-set threshold.** The method-identity falsifier lets the seat declare its own tolerance post-hoc — a gate that cannot fail is decorative. Same method over the same frozen inputs must reproduce n_parcels per geoid exactly; R1-A5 pins tolerance = 0 with per-geoid enumeration of any nonzero drift.
- **Harden 2 (R1-A3): the 5,133 coverage equation needs the assigned/unassigned split stated** so the census is checkable without re-deriving the method's expected assignment rate (measured ~2,856/~2,277 per e22-close).

## S1-D. RISK & DEFECT COVERAGE — GOOD BONES, TWO GAPS (R1-A5, R1-A2)

- Ledger items 1–5 are the real failure classes and each was verified against the gated record: valuation-model rent ≠ observed rents (matches e22-close's basis); ACS ecological grain + compositional join (matches panel schema); two snapshots ≠ a series; crosswalk drift risk (governed by the identity check); commercial-universe selection. All genuine, honestly carried.
- **Gap 1 (R1-A5): the [SS] situs caveat is inherited by the join but never stated.** Every e14 parcel's corridor class is the axis's 2026-situs class (axis header caveat + N2 close); a parcel re-addressed since 2021 classifies by today's street in a rent table that spans 2021→2024. The ledger needs the N2-parallel [SS] entry.
- **Gap 2 (R1-A2): the multi-row parcel cell is the largest leg-A execution risk (23 measured cells) and is absent from the ledger.** R1-A2's rule + report closes it.

## S1-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT

- Cap 70 for one crosswalk rebuild (cluster method over 5,133 pins, M5 point-in-polygon), two corridor legs (1,553 e14 rows; 97 e22 rows), and one summary is plausible with headroom: the N2 seat closed 6 outputs + axis + independent verifier at 42 turns / $0.026 under a cap of 70; this workload is strictly smaller per output (no 18k-row text parsing; the only geometry is the same STRtree method already proven in the gated build). Standing PINS-7 continuation (incorporation by reference, target confirmed present) is adequate. No amendment.

## S1-F. SCOPE DISCIPLINE — PASS WITH R1-A1

- 6/6 frozen inputs pinned by path + full sha, all re-measured MATCH. Non-goals are airtight and correctly single-homed (tax → V1; no tenant/lease/pre-2021 data — matches the gated record; R-B3 owner/taxpayer exclusion-only — columns exist to support it). Chunk-log sha pinned and MATCH. PINS 1–7 incorporation target exists.
- **Leak 1 (blocking): the crosswalk reaches outside the frozen set (R1-A1)** — the two method-dependency files are read by the recorded method but named nowhere. Same defect class NQ's N2-A9 ruled on; same remedy (pin them, with the build script's own SHA_PIN values as corroboration).
- Cross-charge consistency R1↔V1: identical six frozen inputs with identical shas (verified textually identical and sha-MATCH on disk); same chunk-log pin; R1 says "no tax computation (V1 owns it)" and V1 says "no rent computation (R1 owns it)" — clean single-homing; V1's input 7 dependency guard matches R1's status (STAGED). No divergence found.

## S1 AMENDMENTS (apply as patch against the real file's line wrapping)

**R1-A1 (BLOCKING — frozen inputs 7–8; §FROZEN INPUTS append).** Exact text to change: `3. attribution/analysis/renttax-ecological/build_renttax_ecological.py
   sha256 0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7 (the recorded method for pin→block assignment)` Why: the recorded method (build script l.188–209 `assign_block_groups` + e22-close "Join keys" bullet) assigns pins to blocks ONLY via `pin10_cluster_map.csv` (pin10→cluster_id) and `pip_audit.csv` (cluster lon/lat placed in M5 polygons); neither is a frozen input, so the crosswalk is unexecutable from the frozen set without reading unpinned files or improvising a new point rule (N2-A9 defect class: the charge reaches outside its own frozen set). Both files exist at disk; their shas equal the build script's own SHA_PIN values. Replacement: same item 3 unchanged, then append: `7. attribution/analysis/cluster-portfolio/pin10_cluster_map.csv
   sha256 e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce (pin10→cluster_id; carries all 5,133 certified pins)
8. attribution/analysis/portfolio-geography/pip_audit.csv
   sha256 0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae (cluster_id→lon/lat; the coordinates the recorded method places in the M5 polygons)`

**R1-A2 (paired-delta consolidation rule; §ANALYSIS item 2).** Exact text to change: `Parcels
   appearing in BOTH years get a paired delta readout (paired rows
   counted, never mixed with unpaired); all values as-recorded, never
   imputed; blank = PRESENT-n exclusion, declared per cell.` Why: e14 measured 23 multi-row (keypin, year) cells (max 4 rows/cell; 1,553 rows over 1,492 cells; 775 pins, 718 in >1 year) — a multi-row parcel has no defined pairing value and the seat would improvise; the largest leg-A execution risk is absent from the defect ledger. Replacement: `Parcels
   appearing in BOTH years get a paired delta readout (paired rows
   counted, never mixed with unpaired). PAIRED RULE: consolidate e14 to
   one row per (pin10, year) before pairing — among that pin+year's rows
   take rows with a nonblank target value (adj_rent_sf for leg A rent;
   finalmarketvalue for value), then the first in file order; the
   per-cell multi-row count (23 cells measured, max 4 rows) is reported
   in the close, never silent. Percent deltas (where computed) use the
   2021 value as denominator and are EMPTY-declared when the 2021 value
   is blank or zero. All values as-recorded, never imputed; blank =
   PRESENT-n exclusion, declared per cell.`

**R1-A3 (leg B mode + weight + reconcile equations; §ANALYSIS item 3 + §ACCEPTANCE leg B).** Exact text to change: `3. r1-residential-rent-by-corridor.csv (leg B): e22 WARD44_ONLY panel
   rows (median_gross_rent, n_rent_blank) × block group; each block
   group annotated with its corridor composition from the crosswalk
   (commercial/residential/other pin counts); corridor-level rent
   readout = parcel-weighted summary over block groups whose dominant
   corridor class is stated as a SEPARATE column (dominant-class
   attribution declared, never silent; mixed block groups carry their
   split).` Why: the WARD44_ONLY slice is 97 rows across two boundary modes (measured 51 INCLUDING_APPROX + 46 EXCLUDING_APPROX, geoid sets differing) with no rule choosing the readout mode; "parcel-weighted" names no weight; the acceptance equation "reconcile to the panel row count exactly" is ambiguous between 97 and 196 and the 5,133 census equation omits the assigned/unassigned split (recorded-method expectation ~2,856 assigned / ~2,277 unassigned per e22-close). Replacement: `3. r1-residential-rent-by-corridor.csv (leg B): e22 WARD44_ONLY panel
   rows (median_gross_rent, n_rent_blank) × block group at
   boundary_mode=INCLUDING_APPROX as the readout, with the
   EXCLUDING_APPROX rows carried alongside as a labeled sensitivity
   column (the panel's own sensitivity convention); each block group
   annotated with its corridor composition from the crosswalk
   (commercial/residential/other/unclassifiable pin counts);
   corridor-level rent readout = weighted summary over block groups
   weighted by the crosswalk's pin count per block group (the weight
   column is printed, never implicit), whose dominant corridor class is
   stated as a SEPARATE column (dominant-class attribution declared,
   never silent; mixed block groups carry their split).` AND acceptance line `- [ ] Leg B conservation: e22 WARD44_ONLY rows reconcile to the panel
      row count exactly; crosswalk coverage census sums to the axis
      5,133 pins. FALSIFIER: any count gap.` → `- [ ] Leg B conservation: WARD44_ONLY rows reconcile to 97 exactly (51
      INCLUDING_APPROX + 46 EXCLUDING_APPROX; geoid sets differ by mode —
      measured), with the full-panel 196 rows cited as the file checksum;
      crosswalk coverage census = assigned + unassigned-with-reason =
      the axis 5,133 pins (recorded-method expectation ≈2,856 assigned /
      ≈2,277 unassigned per the e22 close; unassigned is declared with
      its reason, never zero-filled). FALSIFIER: any count gap.`

**R1-A4 (leg A corridor-cell definition + conservation equation; §ANALYSIS item 2 + §ACCEPTANCE leg A).** Exact text to change: `2. r1-commercial-rent-by-corridor.csv (leg A): e14 rows joined to the
   corridor axis on keypin→pin10; per (corridor, year 2021/2024):` Why: the axis is 4-way classified (measured CORRIDOR-COMMERCIAL 745 / RESIDENTIAL-STREET 2,170 / OTHER 2,196 / UNCLASSIFIABLE-ADDRESS 22; commercial streets CLARK 248 / SOUTHPORT 190 / BELMONT 161 / HALSTED 146) and "resolvable corridor" / "(corridor, year) cell" are undefined for the 4,388 non-commercial pins — the conservation falsifier is unimplementable without the universe rule. Replacement: `2. r1-commercial-rent-by-corridor.csv (leg A): e14 rows joined to the
   corridor axis on keypin→pin10 (derivation per frozen input 3 l.264 /
   e22-close: strip non-digits, first ten digits); leg-A universe =
   rows whose pin10 maps to axis class CORRIDOR-COMMERCIAL, corridor =
   that pin's axis street (4 values); every other class (RESIDENTIAL-
   STREET / OTHER / UNCLASSIFIABLE-ADDRESS) is counted in the coverage
   census as excluded-with-reason (class stated), never dropped
   silently; per (corridor, year 2021/2024):` AND acceptance line `- [ ] Leg A conservation: every e14 row with a resolvable corridor
       lands in exactly one (corridor, year) cell; unresolvable count
       declared. FALSIFIER: any count gap.` → `- [ ] Leg A conservation: resolvable rows sum across the 4 corridors ×
       2 years, and resolvable + excluded-with-reason (by class) = 1,553
       e14 rows exactly. FALSIFIER: any count gap (bidirectional).`

**R1-A5 (method-identity tolerance pinned + defect ledger append).** Exact text to change: `- [ ] Crosswalk method identity: block assignment reproduces the e22
       panel's own n_parcels per geoid within declared tolerance
       (differences enumerated, never absorbed). FALSIFIER: any geoid
       count drift beyond the declared tolerance.` Why: a tolerance the seat declares at runtime is a seat-set threshold — the gate cannot fail until the seat chooses to let it; the recorded method over identical frozen inputs is deterministic, so the pre-registered expectation is exact reproduction. Replacement: `- [ ] Crosswalk method identity: block assignment reproduces the e22
       panel's own n_parcels per geoid EXACTLY (tolerance 0 — the same
       recorded method over the same frozen inputs is deterministic);
       any nonzero per-geoid difference is enumerated per geoid with its
       count in the close and re-derived, never absorbed. FALSIFIER: any
       geoid count difference at all.` AND append to DEFECT LEDGER: `6. Situs-snapshot classification ([SS], N2-parallel): every leg-A and
   leg-B corridor attribution classifies parcels by the axis's 2026
   situs snapshot, not year-of-narrative geography — a parcel
   renumbered/re-addressed since 2021 classifies by today's street
   inside a table that spans 2021→2024. Carried as [SS] in every
   output header; year-of-narrative geography is never asserted.`

---

# S2 (V1) AXES

## S2-A. EXECUTABILITY — CONDITIONAL PASS (needs V1-A1, V1-A3; gated on R1 by design)

- What resolves cleanly: the dependency guard is correctly built — input 7 (the R1 crosswalk) is declared FROZEN-ONLY-IF-R1-GATED and NOT DISPATCHABLE otherwise, never run in parallel; that is the right mechanical shape and needs no fix. Leg A needs no input beyond the shared six (all sha-MATCH); e14 carries every named column (finalmarketvalue, incomemarketvalue, noi, caprate, egi, taxpayer); leg B's mean_certified_value, mean_effective_rate, n_effective_rate_blank all exist in the panel; the APPROX-PRODUCT label rule is stated where the product is defined. The tax-gap statement's demand (route, grain, columns for a Treasurer/assessor capture) is concrete and fetch-free.
- **FAIL-1: leg A inherits the multi-row paired-delta gap (V1-A1).** Same measured 23 multi-row (keypin, year) cells; "paired parcels disjoint from unpaired; delta computed only where both years numeric" still has no row-selection rule for a parcel with >1 row in a year, and the percent delta names no denominator.
- **FAIL-2: leg B inherits the boundary_mode gap (V1-A2).** Same 97-row/51-geoid measured structure; mean_effective_rate differs by mode and the charge names neither.

## S2-B. SPEC COMPLETENESS — PASS WITH V1-A1, V1-A2

- Decision rules that exist are operational: the APPROX-PRODUCT rule (product of two published panel means, labeled in-file, never restated as a bill) is exactly specified and falsifiable; the gap-statement requirements (named capture with route, grain, columns; reassessment-cycle visibility limits) are concrete. Reconciliation denominators are stated (panel rows exact; crosswalk 5,133 — matches the measured axis). The two gaps are the leg-A delta rules (V1-A1) and leg-B mode (V1-A2), both inherited from R1's gaps; V1 is dependency-gated on R1's gate, so fixing R1 first is the correct order, but V1's own text should carry the rules so the V1 seat does not have to read R1's amendments to execute.

## S2-C. ACCEPTANCE FALSIFIABILITY — PASS WITH V1-A1 HARDENING

- Leg A conservation, paired census (disjoint pools, no imputed delta), leg B conservation (panel rows + 5,133), APPROX-PRODUCT label-in-file, determinism, NO-FETCH with the same chunk-log sha (re-measured MATCH) — all two-sided and mechanical. The label falsifier ("any unlabeled product restated as a bill") is sentence-level and checkable. Pass; V1-A1 adds the percent-denominator rule so "delta computed only where both years numeric" has a defined EMPTY path for zero/blank 2021 denominators.

## S2-D. RISK & DEFECT COVERAGE — GOOD BONES, ONE GAP (V1-A1)

- Ledger items 1–5 are the real classes: model-output values at two snapshots (no trend language); APPROX-PRODUCT bounds nothing at parcel grain; reassessment-cycle mixing; exemptions/appeals/E19 named-not-computed (appeal_success_rate verified present in the panel — the named interaction is real); commercial-universe selection inherited. All genuine.
- **Gap (V1-A1): the multi-row parcel cell is unnamed** — same measured 23 cells; the paired value-delta distribution is undefined on them.

## S2-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT

- Cap 60 for two corridor CSVs (1,553 e14 rows; 97 e22 rows) plus one gap statement is plausible with headroom: strictly smaller than R1's workload at cap 70 (no crosswalk rebuild — it consumes R1's gated output), and the closest precedent (N2: 7 outputs, 42 turns, $0.026, cap 70) closed with room. Continuation via standing PINS-7 is adequate. No amendment.

## S2-F. SCOPE DISCIPLINE — PASS WITH V1-A3

- The shared six inputs are correct and sha-identical to R1's (verified); the R1→V1 dependency is declared on both sides (R1 non-goal: "no tax computation (V1 owns it)"; V1: "no rent computation (R1 owns it)") — clean single-homing, no divergence. Chunk-log sha identical in both charges and MATCH. The APPROX-PRODUCT naming discipline keeps the ecological wall intact.
- **Leak 1 (minor): the six shas live one hop away (V1-A3).** "IDENTICAL to CHARGE-ATTR-R1-RENT-READOUT-v1 items 1-6 … verify them there" resolves today (R1 exists and carries the full shas; both charges are sha-pinned in the same staging commit), but V1 at dispatch should be self-contained — R1's text could in principle drift post-staging while V1 still says "verify them there." Inline the six shas. Same amendment adds the crosswalk sha-at-gate rule: input 7's sha cannot exist at staging (the file does not exist yet — correctly not faked), so V1's gate must take it from R1's gated close and STOP on mismatch.
- Declared absence: PINS 1–7 substance not re-verified (T13R charge outside this seat's permitted read set; incorporation target confirmed to exist by header grep only).

## S2 AMENDMENTS (apply as patch against the real file's line wrapping)

**V1-A1 (leg A computation rules: universe, paired consolidation, percent denominator; §ANALYSIS item 1).** Exact text to change: `1. v1-commval-by-corridor.csv (leg A): e14 × corridor (via keypin→
   pin10→axis) × year: row counts, finalmarketvalue present-n/mean/
   median, incomemarketvalue present-n/mean, noi/caprate/egi
   present-n/means, taxpayer-present count (count only, never
   quoted); paired 2021↔2024 parcels: value delta distribution
   (raw dollars and percent, as-recorded), median paired delta per
   corridor.` Why: leg A's universe and corridor cell are undefined for the 4,388 non-commercial axis pins (same measured axis: 745 commercial across 4 streets), the paired census has no rule for the measured 23 multi-row (keypin, year) cells (max 4 rows), and "percent" names no denominator (zero/blank 2021 values exist — 84 blank finalmarketvalue rows measured in the e22 close). Replacement: `1. v1-commval-by-corridor.csv (leg A): e14 × corridor (via keypin→
   pin10→axis; derivation strip-non-digits-first-ten per frozen input
   3) × year; leg-A universe = rows whose pin10 maps to axis class
   CORRIDOR-COMMERCIAL, corridor = that pin's axis street (4 values);
   every other axis class is counted in the coverage census as
   excluded-with-reason, never dropped silently. Per (corridor, year):
   row counts, finalmarketvalue present-n/mean/median,
   incomemarketvalue present-n/mean, noi/caprate/egi present-n/means,
   taxpayer-present count (count only, never quoted). Paired
   2021↔2024 parcels: consolidate to one row per (pin10, year) per the
   R1-A2 paired rule (nonblank target value, then first in file order;
   multi-row cells reported, never silent); value delta distribution
   (raw dollars and percent, as-recorded; percent = (v2024 − v2021) /
   v2021, EMPTY-declared when v2021 is blank or zero), median paired
   delta per corridor.`

**V1-A2 (leg B mode; §ANALYSIS item 2 + §ACCEPTANCE leg B).** Exact text to change: `2. v1-tax-basis-by-corridor.csv (leg B): block groups × corridor
   composition (R1 crosswalk): mean_certified_value, mean_effective_
   rate, n_effective_rate_blank;` Why: the WARD44_ONLY slice is 97 rows across two boundary modes (measured 51 + 46, geoid sets differing); the readout mode is unnamed and the seat would choose. Replacement: `2. v1-tax-basis-by-corridor.csv (leg B): block groups × corridor
   composition (R1 crosswalk) at boundary_mode=INCLUDING_APPROX as the
   readout, with the EXCLUDING_APPROX rows carried alongside as a
   labeled sensitivity column: mean_certified_value, mean_effective_
   rate, n_effective_rate_blank;` AND acceptance line `- [ ] Leg B conservation: panel rows reconcile exactly; crosswalk
       coverage sums to 5,133. FALSIFIER: any count gap.` → `- [ ] Leg B conservation: WARD44_ONLY rows reconcile to 97 exactly (51
       INCLUDING_APPROX + 46 EXCLUDING_APPROX; geoid sets differ by mode
       — measured), full-panel 196 cited as the file checksum; crosswalk
       coverage = assigned + unassigned-with-reason = 5,133. FALSIFIER:
       any count gap.`

**V1-A3 (self-contained frozen inputs + crosswalk sha-at-gate; §FROZEN INPUTS items 1–6 and 7).** Exact text to change: `1-6. IDENTICAL to CHARGE-ATTR-R1-RENT-READOUT-v1 items 1-6 (same six
   files, same sha256 pins — verify them there; this charge re-states
   the paths only:` Why: "verify them there" makes V1's input pins one hop away — resolvable today, but V1 at dispatch should stop or proceed on its own text alone, not on a sibling charge's current wording. Replacement: `1-6. IDENTICAL to CHARGE-ATTR-R1-RENT-READOUT-v1 items 1-6 — same six
   files, same sha256 pins, stated here in full so this charge is
   self-contained at dispatch: e14-commval-ward-universe.csv
   sha256 439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211;
   e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9;
   build_renttax_ecological.py
   sha256 0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7;
   verified/stage-1/M5-census-blocks-2020.csv
   sha256 fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278;
   n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79;
   e22-close.md
   sha256 d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66.` AND item 7, after `— declared dependency, never run in parallel with
   R1).` insert: ` V1's gate re-measures the crosswalk sha256 against the value
   recorded in R1's gated close and STOPS on any mismatch — the
   crosswalk enters this charge only through that recorded pin.`

---

## WHAT IS SOUND (no change needed)

- R1: two-leg pre-registration shape with declared OPENs (tenant rents, lease series, pre-90s/2000s story named as absent — matches the gated record); the five defect-ledger items are the right five; paired-vs-unpaired pool disjointness; NO-FETCH with the chunk-log sha pinned inline (re-measured MATCH); cap 70 plausible; V1 single-homing clean.
- V1: the dependency guard (FROZEN-ONLY-IF-R1-GATED, never parallel) is the correct mechanical shape for a chained charge; APPROX-PRODUCT labeling is specified exactly where the product is defined; the tax-gap statement demands route/grain/columns for a named future capture without fetching; assessment-cycle and exemption/appeal interactions named-not-computed; cap 60 plausible; the six shared inputs are sha-identical to R1's.
- Both charges: frozen-input shas 6/6 MATCH at disk; chunk-log pin MATCH; keypin→pin10 derivation discoverable inside the frozen set (build script l.264 + e22-close) even before R1-A4 pins it inline; e14's year column holds exactly {2021, 2024} so the two-snapshot design covers the whole file.

## COST / METERING

Session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/4851a163-aefb-42cf-a77b-b824c3facb64.jsonl`: measured usage.costUsd records summed at verdict-authoring time (read-only local passes, batched shells, no corpus re-reads, zero fetches). Measured review cost: **$0.009440778** across 5 costUsd records at last pre-write read (measured, never estimated; the verdict-file write adds ≤1 record). T1 turns=7/50 at authoring.

JUDGE-COMPLETE
