# VERDICT — Seat RVA (architect, design/pre-registration soundness; blind body)

S1 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-R1-RENT-READOUT-v1.md`
S1 sha256 (verified FIRST ACTION): `1fa92f3f63ef557bf30e7b61e360f962b52b8d98c392c3c15370e0ccd5053a8d` — MATCH, review proceeds.
S2 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md`
S2 sha256 (verified FIRST ACTION): `13467eac11347745bdb3e2968665cd104664741bc140f3f608104186e1f877f8` — MATCH, review proceeds.

## HEADER VERDICTS

S1 (R1 rent readout): **SOUND-WITH-AMENDMENTS** (R1-A1 BLOCKING: crosswalk unexecutable from the frozen set + wrong output grain; R1-A2/A3 materially load-bearing).
S2 (V1 commval/tax basis): **SOUND-WITH-AMENDMENTS** (V1-A2 BLOCKING: leg-B rests on a misidentified variable — e22 `mean_effective_rate` is an appeal-reduction proxy, not a tax rate; V1-A1 dependency pin missing).

## LANE / BILLING (verbatim per brief)

cmd lane → api.commandcode.ai → GOAT plan, model `deepseek/deepseek-v4.1-flash` (per persisted session records). Not OpenRouter, not Nous, not Xiaomi.

## METERING

T1 turns≈10/50 at verdict authoring (batched read-only census + sha verification; no corpus re-reads). Session persisted. Measured `usage.costUsd` summed from this seat's persisted cmd session ledger `~/.commandcode/projects/home-greenknight-ward44-model/4851a163-aefb-42cf-a77b-b824c3facb64.jsonl` (no estimates): **13 records, $0.0471743220** at last read (pre-write 11 records / $0.0287361420; the verdict-file write and final verify added 2 records).

## METHOD

Judged the CHARGE TEXT ONLY — neither analysis has run. Verified both subject shas FIRST ACTION (MATCH). Re-measured all six R1 frozen inputs plus the chunk-log at disk: **7/7 MATCH** (e14 `439ddeba…`; e22 panel `1c9dc8fc…`; build script `0e349a04…`; M5 `fe280065…`; axis `bd462753…`; e22-close `d9af0fa8…`; chunk-log `69857ced…99a49`). Then tested the charges' claims against disk READ-ONLY: recovered the actual e22 block-assignment method from `build_renttax_ecological.py` (lines 175–209) and its declared inputs; censused the e14 row/year/presence structure (1,553 rows: 761×2021 + 792×2024; adj_rent_sf present 610; finalmarketvalue present 1,469; caprate 1,462; noi 1,461; egi 698; incomemarketvalue 183; distinct keypin 775 → 744 distinct pin10; 52 multi-row (pin,year) cells, max 7; 23 duplicate (keypin,year), max 4; 15 pin10 collapsing >1 keypin); counted the paired cohort (693 pin10 both-years; 249 adj_rent_sf-both; 649 finalmarketvalue-both; 646 caprate-both; 232 CORRIDOR-COMMERCIAL paired, 148 with adj_rent both); censused the e22 panel's 4 slices (WARD44_ONLY INCL 51 / EXCL 46; CITYWIDE INCL 52 / EXCL 47; 196 rows total); confirmed M5 block_full is 15 chars while e22 emits `block_full[:12]`; confirmed axis/cluster-map are the same 5,133-pin universe; measured pip_audit blank-lon/lat (140 clusters → 428 pins) and the e22 close's own coverage (2,856 assigned / 2,277 without block group). Read the two permitted precedents in full. No charge edited; no fetches; no sibling verdict read.

---

# S1 (R1-RENT-READOUT) AXES

## S1-A. EXECUTABILITY — FAIL AS WRITTEN (R1-A1 BLOCKING; needs R1-A2)

- **FAIL-1 (blocking): the crosswalk cannot be built from the frozen six, and the "verbatim" method is misdescribed.** §ANALYSIS item 1 says `r1-pin-block-crosswalk.csv: pin10 → census block GEOID, built by re-running the e22 build's block-assignment method over the M5 file (point-in-block ... REUSED VERBATIM)`. Disk says the e22 method (`assign_block_groups`, build script l.188–209) is **not** pin-level point-in-block and is **not** over M5 alone:
  1. it iterates `PIP = portfolio-geography/pip_audit.csv` (4,042 cluster rows), reading cluster `lon`/`lat`;
  2. it point-in-polygons those points against M5 (`STRtree`);
  3. it writes `block_full[:12]` — a **12-digit block-GROUP** geoid, not a 15-digit census block (`M5 block_full` measured = 15 chars);
  4. pins never get coordinates: a pin inherits its **cluster's** geoid via `pin10_cluster_map.csv`.
  The two inputs that make the method runnable — `pip_audit.csv` (sha `0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae`) and `pin10_cluster_map.csv` (sha `e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce`) — are **not among R1's frozen inputs 1–6**, and e14 carries no lat/lon (header has no coordinate column). So "reuse verbatim" is unexecutable from the frozen set: the seat must either reach outside the frozen set (NO-FETCH / frozen-input violation) or invent a pin-level point-in-block method for which no pin coordinates exist. **This is the charge's central computation and it cannot run as written.**
- Corollary grain contradiction: R1 demands "census block GEOID"; the method it names produces block-GROUP geoid (12). R1's own consumer (V1 leg B) joins at block group. The two charges disagree on the same artifact's grain.
- What *does* resolve: `keypin→pin10` is at least physically possible (digits(keypin)[:10]) and the axis is a clean 5,133-pin join key; the axis class counts (COMMERCIAL 745 / RESIDENTIAL 2,170 / OTHER 2,196 / UNCLASSIFIABLE 22) are present at pin grain; e14 joins cleanly to the axis with only 3 unresolvable rows (2×2021 + 1×2024 UNCLASSIFIABLE-STREET — note these are `UNCLASSIFIABLE-ADDRESS` in the axis, so they *are* joinable and carried, not unresolvable). Leg A is therefore near-executable; leg B's crosswalk is not.
- **Gap-2 (R1-A2): `pin10` derivation and multi-row grain are undefined.** Neither R1 nor V1 states pin10 = digits(keypin)[:10] (the e22 build's own rule, `load_controls` l.264). 52 (pin,year) cells carry 2–7 e14 rows and 23 (keypin,year) pairs are duplicated, and 15 pin10s collapse >1 keypin. "Every e14 row ... lands in exactly one (corridor, year) cell" and "paired parcels counted once" are ambiguous without a statement of what a *parcel/row identity* is under a multi-row pin-year. A seat choosing row-identity vs pin-identity changes every denominator and breaks the falsifier's two-sidedness.

## S1-B. SPEC COMPLETENESS — PASS WITH R1-A2, R1-A3

- Decision rules named are operational in intent (present-n exclusions, paired-vs-unpaired split, dominant-class column). Basis caveats are carried as required.
- **Gap (R1-A3): "within declared tolerance" is a self-declared gate — decorative.** §ACCEPTANCE "Crosswalk method identity: block assignment reproduces the e22 panel's own n_parcels per geoid within declared tolerance ... FALSIFIER: any geoid count drift beyond the declared tolerance." The tolerance is declared by the *seat at runtime*, so the gate cannot fail: a seat may declare a tolerance large enough to absorb any drift. The inputs are byte-pinned and the method is deterministic, so the only honest rule is **exact** equality; drift = method divergence = FAIL. (Estate SOUL: "a gate that cannot fail is decorative.")
- **Gap (R1-A3): leg-B summary is a mean of medians stated as a "summary."** §ANALYSIS item 3 "corridor-level rent readout = parcel-weighted summary over block groups." The underlying `median_gross_rent` is an ACS block-group *median*; parcel-weighting medians by `n_parcels` produces a **parcel-weighted mean of block-group medians**, not a median. It must be labeled as such or it reads as a corridor median it is not.
- Reconciliation denominators are otherwise sound: axis coverage 5,133 pins is satisfiable (2,856 assigned + 2,277 unassigned = 5,133, per the e22 close's own "pin without block group 2,277"). This part is correct *once* the method is fixed (R1-A1).

## S1-C. ACCEPTANCE FALSIFIABILITY — PASS WITH R1-A3, R1-A6

- Leg A conservation, paired-delta census, Leg B conservation, determinism falsifiers are two-sided and mechanical **on their face**.
- Two are not yet failable: the "declared tolerance" line (R1-A3) and the NO-FETCH/determinism line. §ACCEPTANCE "Zero network fetches; chunk-log sha 69857ced…99a49 unchanged. FALSIFIER: any fetch event or sha change." names no prohibited tool events, no session-ledger audit path, no inert-text carve-out, and no "re-run not paraphrase" clause. The inherited precedent (N1-A4 / N2-A7) requires the operational form; R1 says it "inherited" the conventions but carries only the one-clause form. **R1-A6 ports it.**
- Determinism ("byte-identical re-runs; FALSIFIER: sha drift") is mechanical but needs the same "re-run, not re-write" clause to be non-gameable.

## S1-D. RISK & DEFECT COVERAGE — RIGHT FIVE, ONE MATERIAL MISS (R1-A7)

- Ledger 1–5 are the correct core failure classes (assessor-model rent ≠ market; ACS ecological at BG grain; two snapshots ≠ trend; crosswalk re-derivation drift; commercial-universe selection). Genuinely the right bones.
- **Missing 1 (R1-A7): the crosswalk is CLUSTER-level, and the ledger never says so.** The e22 close says it explicitly ("the assignment is cluster-level and is carried to the pins in that cluster ... an additional ecological layer, not a parcel-location measurement") and quantifies the losses (140 clusters no lon/lat → 428 pins; 618 clusters no polygon hit; 664 clusters outside the 23 ACS tracts; 2,277 pins without block group). A "pin10 → block GEOID" artifact that reads as per-parcel placement would launder a cluster-level assignment into a parcel-level fact. This is the single largest basis inflation risk in R1 and it is unnamed.
- **Missing 2 (R1-A5): no cross-charge cell identity with V1.** R1 leg A and V1 leg A both count e14 rows per (corridor, year) and both compute caprate present-n/mean. Nothing binds them to identical counts. Two charges over the same rows must agree cell-for-cell or the program emits two populations for one fact.

## S1-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT

- Cap 70 for: joining 1,553 e14 rows to a 5,133-pin axis; one point-in-polygon pass over 38,784 M5 blocks (4,042 clusters, STRtree — trivial); summarizing 51/96 block-group rows. This is strictly lighter than N2 (cap 70, which built six re-cuts over 18k addresses and closed in 42 turns). Headroom is real. **But (R1-A1) the interpreter/deps must be pinned:** the crosswalk step needs `shapely` (STRtree) + `numpy`, i.e. `~/miniconda/bin/python` — a bare `python3` will not run it (estate rule: system python3 lacks numpy). Neither charge names the interpreter beyond "PINS 1–7," and PINS 1–7 does not name an interpreter. Fold into R1-A1.

## S1-F. SCOPE DISCIPLINE — PASS WITH R1-A1, R1-A4

- Paths and shas for the six frozen inputs are all correct at disk (7/7 with chunk-log). Non-goals are airtight and correctly single-home the narrative (R-B3; no tenant/lease data; no pre-2021 series; no tax — V1 owns it). Defect 3's "two snapshots, not a series" is an important honesty guard.
- **Leak (R1-A1): the frozen set is short the two inputs the crosswalk actually needs** (pip_audit, pin10_cluster_map) — a scope leak that is also the executability failure.
- **Leak (R1-A4): the WARD44_ONLY slice is unnamed by boundary_mode.** The e22 panel's WARD44_ONLY variant exists in two modes (INCLUDING_APPROX 51 rows / EXCLUDING_APPROX 46 rows; both = 97). "e22 WARD44_ONLY rows reconcile to the panel row count exactly" has no single denominator as written. Fix by naming the mode (default INCLUDING_APPROX, 51 rows, with EXCLUDING as a declared sensitivity).
- Cross-charge consistency R1↔V1: frozen inputs 1–6 are the same six files and the same shas (V1 re-states the build-script sha inline; the rest by reference to R1, which is frozen and MATCH — acceptable here because the reference resolves, unlike the N1-A1 precedent); leg structure and terminology are otherwise parallel. The divergences are exactly the grain (R1-A1) and the cell-identity (R1-A5) items above.

## S1 AMENDMENTS (patch-ready; quoted text is from the real file's wording)

**R1-A1 (BLOCKING — crosswalk executability + grain + missing frozen inputs + interpreter; §FROZEN INPUTS append + §ANALYSIS item 1).**
Exact text to change — §FROZEN INPUTS, append after item 6:
`6. attribution/analysis/renttax-ecological/e22-close.md`
`   sha256 d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66`
Replacement (append two inputs):
`6. attribution/analysis/renttax-ecological/e22-close.md`
`   sha256 d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66`
`7. attribution/analysis/portfolio-geography/pip_audit.csv`
`   sha256 0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae (cluster lon/lat — the coordinate source the e22 block assignment actually reads)`
`8. attribution/analysis/cluster-portfolio/pin10_cluster_map.csv`
`   sha256 e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce (pin10→cluster_id — the pin-to-cluster chain the e22 method actually uses)`
AND exact text to change — §ANALYSIS item 1:
`1. r1-pin-block-crosswalk.csv: pin10 → census block GEOID, built by re-running the e22 build's block-assignment method over the M5 file (point-in-block by the same rule the e22 build records; the method is REUSED VERBATIM, never re-invented). Coverage census: pins assigned / unassigned (with reason).`
Replacement:
`1. r1-pin-block-crosswalk.csv: pin10 → BLOCK-GROUP geoid (12-digit, = M5 block_full[:12]), built by re-running the e22 build's assign_block_groups method VERBATIM (build_renttax_ecological.py l.188–209): for each row of pip_audit.csv take the cluster lon/lat, point-in-polygon against the M5 block polygons (STRtree, shapely; ties resolve by ascending geoid), write block_full[:12], and carry that geoid to every pin in the cluster via pin10_cluster_map.csv. This is a CLUSTER-level assignment carried to pins, NEVER a parcel-centroid point-in-block; the grain is block-GROUP, not census block (a 15-digit block is a DIFFERENT method and is out of scope here). Interpreter: ~/miniconda/bin/python with shapely+numpy present (the e22 A0 environment); a bare python3 is not the pinned interpreter. Coverage census: pins assigned / unassigned (with reason), expected 2,856 assigned + 2,277 unassigned = 5,133 per e22-close.md; any other split = method divergence, enumerated never absorbed.`
Why: the e22 method is cluster-level point-in-polygon over pip_audit (not pin-level point-in-block over M5 alone); its two required inputs are absent from the frozen set; it emits block-GROUP (12), not census-block (15); and it needs the miniconda geo stack. As written the charge is unexecutable from its own frozen inputs and states the wrong grain. Replacement restores verbatim-reuse feasibility and reconciles the grain with V1's block-group join.

**R1-A2 (pin10 derivation + multi-row grain; §ANALYSIS items 1–2).**
Exact text to change — §ANALYSIS item 1, the clause `Coverage census: pins assigned / unassigned (with reason).`
Replacement (append after the rewritten R1-A1 text):
` pin10 = the first ten digits of keypin (digits(keypin)[:10], the e22 load_controls rule). PARCEL/ROW IDENTITY: a (pin10, year) cell may hold >1 e14 row (measured: 52 cells, max 7; 23 duplicate (keypin,year), max 4; 15 pin10s collapse >1 keypin). Declare in the crosswalk/summary the aggregation used per cell (row-count is the count of e14 ROWS; any per-pin mean/median states its denominator as rows-present OR pin-collapsed, never mixed).`
AND exact text to change — §ANALYSIS item 2, the clause `Parcels appearing in BOTH years get a paired delta readout (paired rows counted, never mixed with unpaired);`
Replacement:
`Parcel = pin10. A paired parcel is a pin10 with ≥1 e14 row in 2021 AND ≥1 in 2024 (measured 693 pin10 both-years; 249 with adj_rent_sf in both; 649 finalmarketvalue in both). Where a pin10 carries multiple rows in one year, state the per-year representative rule (row-identity key or declared collapse) BEFORE pairing, so a pin is counted in the paired pool xor the unpaired pool under one definition;`
Why: without a stated pin identity and multi-row rule, "each row in exactly one cell" and "paired counted once, never mixed" are unfalsifiable — the seat's choice silently changes every denominator. Evidence: 52 multi-row (pin,year) cells (20 in CORRIDOR-COMMERCIAL), 23 duplicate (keypin,year), 15 collapsing pin10s.

**R1-A3 ("declared tolerance" → exact; label the mean-of-medians; §ACCEPTANCE crosswalk line + §ANALYSIS item 3).**
Exact text to change — §ACCEPTANCE:
`- [ ] Crosswalk method identity: block assignment reproduces the e22 panel's own n_parcels per geoid within declared tolerance (differences enumerated, never absorbed). FALSIFIER: any geoid count drift beyond the declared tolerance.`
Replacement:
`- [ ] Crosswalk method identity: block assignment reproduces the e22 panel's own n_parcels per geoid EXACTLY (inputs are byte-pinned and the method is deterministic; any nonzero n_parcels delta at any geoid = method divergence = FAIL, enumerated never absorbed). FALSIFIER: any geoid whose n_parcels differs from e22-blockgroup-panel.csv (WARD44_ONLY/INCLUDING_APPROX) by any amount.`
AND exact text to change — §ANALYSIS item 3:
`corridor-level rent readout = parcel-weighted summary over block groups whose dominant corridor class is stated as a SEPARATE column`
Replacement:
`corridor-level rent readout = PARCEL-WEIGHTED MEAN OF BLOCK-GROUP MEDIANS (n_parcels weights; explicitly NOT a corridor median — a mean of ACS block-group medians, labeled as such in every cell) over block groups whose dominant corridor class is stated as a SEPARATE column`
Why: "declared tolerance" is self-set at runtime → a gate that cannot fail (estate SOUL: decorative gate); inputs+method are deterministic so exactness is required. And a parcel-weighted average of ACS block-group medians is not a median and must be labeled as a mean of medians.

**R1-A4 (name the boundary_mode slice; §ACCEPTANCE Leg B line).**
Exact text to change — §ACCEPTANCE:
`- [ ] Leg B conservation: e22 WARD44_ONLY rows reconcile to the panel row count exactly; crosswalk coverage census sums to the axis 5,133 pins. FALSIFIER: any count gap.`
Replacement:
`- [ ] Leg B conservation: e22 WARD44_ONLY/INCLUDING_APPROX rows reconcile to their panel row count exactly (51 rows measured; EXCLUDING_APPROX = 46 and both = 97 carried only as declared sensitivity slices, never mixed into the primary); crosswalk coverage census sums to the axis 5,133 pins (2,856 assigned + 2,277 unassigned). FALSIFIER: any count gap at the named slice.`
Why: WARD44_ONLY exists in two boundary modes (51 INCL / 46 EXCL / 97 both); "the panel row count" has no single value until the mode is named, so the falsifier is ambiguous.

**R1-A5 (cross-charge leg-A cell identity; §ANALYSIS item 2 append).**
Exact text to change — §ANALYSIS item 2, the clause `per (corridor, year 2021/2024): row count, adj_rent_sf present-n / mean / median, finalmarketvalue present-n / mean / median, caprate present-n / mean.`
Replacement:
`per (corridor, year 2021/2024): row count, adj_rent_sf present-n / mean / median, finalmarketvalue present-n / mean / median, caprate present-n / mean. SHARED-CELL-IDENTITY: these (corridor, year) row counts and the caprate present-n/mean are the SAME cells V1 leg A reports over the same e14 rows; R1 and V1 must agree cell-for-cell (same pin10 rule per R1-A2, same boundary-mode-free e14 universe). V1 re-derives and matches R1's counts or the divergence is declared; two populations for one fact is a FAIL.`
Why: R1 and V1 both summarize e14 per (corridor, year) and both compute caprate; with no shared identity the program can emit two different row counts/populations for the same cell. (The caprate overlap is legitimate — V1 adds noi/egi — but the *counts* must coincide.)

**R1-A6 (operational NO-FETCH + determinism form; §ACCEPTANCE).**
Exact text to change — §ACCEPTANCE:
`- [ ] Zero network fetches; chunk-log sha 69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49 unchanged. FALSIFIER: any fetch event or sha change.`
Replacement:
`- [ ] Zero network fetches: no web_fetch, web_search, curl, or any HTTP/browser/search tool event in the seat's persisted cmd-lane session transcript (the jsonl whose usage.costUsd records the close sums); the only network-host strings in outputs are inert text already present in frozen inputs. The seat re-measures attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256 at gate AND at close and asserts equality with 69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49. Determinism: outputs are re-produced by RE-RUNNING the same build procedure (not by paraphrase or re-write); byte-identical shas required. FALSIFIER: any fetch/search tool event, any chunk-log sha change, or any re-run sha drift.`
Why: the one-clause form names no prohibited events, no ledger path, no inert-text carve-out, and no "re-run not paraphrase" rule — the N1-A4/N2-A7 precedent the charges claim to inherit. As written determinism can be "passed" by rewriting rather than re-running.

**R1-A7 (defect ledger append: cluster-level assignment + basis; §DEFECT LEDGER).**
Exact text to change: `5. e14 covers parcels in the assessor's commercial valuation universe — selection onto that universe is a basis fact; the coverage census vs the corridor axis states it.`
Replacement (same item 5, then append 6):
`5. e14 covers parcels in the assessor's commercial valuation universe — selection onto that universe is a basis fact; the coverage census vs the corridor axis states it.`
`6. The pin→block-group crosswalk is CLUSTER-level, not parcel-location: a pin inherits its cluster's geoid from a single cluster lon/lat (pip_audit.csv), so parcels in one cluster share one geoid. Losses are structural, not errors: 140 clusters carry no lon/lat (428 pins), 618 clusters hit no block polygon, 664 hit outside the 23 ACS tracts, 2,277 of 5,133 pins get no block group. Any leg-B statement is a cluster-assignment fact carried to parcels; it is never a parcel-centroid measurement and is never narrated as per-parcel geography.`
Why: the e22 close declares exactly this limitation and its blast radius; R1's ledger omits it, so a "pin10 → block GEOID" artifact could be read as per-parcel placement — the charge's largest basis-inflation risk.

---

# S2 (V1-COMMVAL-TAX-BASIS) AXES

## S2-A. EXECUTABILITY — CONDITIONAL PASS (needs V1-A1, V1-A2)

- Leg A resolves: same e14 join as R1 (`keypin→pin10→axis`), with noi/caprate/egi/incomemarketvalue all present at declared present-n counts (noi 1,461; caprate 1,462; egi 698; incomemarketvalue 183). Pairing yields 693 pin10 both-years, 649 finalmarketvalue-both, no zero-valued 2021 denominators (0 rows with finalmarketvalue==0) → percent deltas are well-defined.
- Leg B depends on the R1 crosswalk, which (R1-A1) does not yet exist in runnable form and whose grain is contested; V1 leg B is executable only after R1-A1 lands.
- **FAIL-1 (blocking): item 7 pins no sha and no grain guard (V1-A1).** §FROZEN INPUTS 7: `attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv — the R1 crosswalk, FROZEN ONLY IF R1 HAS GATED (this charge dispatches after R1's gate; if R1 is not gated at dispatch time this charge is NOT DISPATCHABLE ...)`. The dispatch-order guard is correct and good. But a "FROZEN" input with no sha leaves the gate unverifiable, and there is no guard that the crosswalk grain is block-GROUP (12) rather than the "census block GEOID" R1 currently says. If R1 ships a 15-digit block file, V1 leg B's "block groups × corridor composition" breaks silently.
- **FAIL-2 (blocking): the tax leg rests on a misidentified variable (V1-A2).** These are distinct from each other and each is load-bearing.

## S2-B. SPEC COMPLETENESS — PASS WITH V1-A2 BLOCKING, V1-A3, V1-A4

- **B1 (blocking, V1-A2): `mean_effective_rate` is not a tax rate.** The charge's leg B is "the property-tax basis ... mean certified value and mean effective rate by block group" and computes "implied per-parcel certified-value burden = mean_certified_value × mean_effective_rate ... labeled APPROX-PRODUCT, never restated as a parcel tax bill." But `mean_effective_rate` in the e22 panel is defined by the e22 close (l.102) as `effective-rate proxy = reduction_dollars / certified_value_sum` — i.e. an **appeal-reduction fraction**, not a levy/tax rate. Therefore the product = certified_value × (appeal reduction / certified value) = **mean appeal-reduction dollars per event**, NOT a "certified-value burden" and NOT a tax. And e14 carries **no tax amount or rate column** (only `taxdist` and `taxpayer` labels — verified in the header). So there is no property-tax quantity anywhere in the frozen inputs; the "property-tax basis" leg as written computes and names the wrong object. The APPROX-PRODUCT warning is necessary but not sufficient — it labels a semantically mis-specified quantity. This is the charge's central claim and it is misstated.
- **B2 (V1-A3): same pin-identity/multi-row and boundary-mode gaps as R1.** V1 leg A pairs "2021↔2024 parcels" (693 pin10 both-years, 649 value-both; 52 multi-row (pin,year) cells) without defining parcel identity/multi-row aggregation; V1 leg B "panel rows reconcile exactly" without naming the boundary_mode (WARD44 INCL 51 / EXCL 46).
- **B3 (V1-A4): "block grain" should be "block-group grain."** §DEFECT LEDGER 4 and §ANALYSIS repeatedly say "block grain"; the e22 panel geoid is 12 digits (block GROUP). Terminology must match the artifact or a seat reads finer grain than exists.

## S2-C. ACCEPTANCE FALSIFIABILITY — PASS WITH V1-A5

- Leg A conservation, paired census ("delta computed only where both years numeric; FALSIFIER: any mixed pool or imputed delta"), APPROX-PRODUCT label check, determinism — all two-sided and mechanical in intent.
- The NO-FETCH/determinism line is the same one-clause form as R1 (`Zero network fetches; chunk-log sha 69857ced… unchanged. FALSIFIER: any fetch event or sha change`) with no prohibited-event list, ledger path, inert-text carve-out, or re-run-not-rewrite clause → **V1-A5** ports the operational form.
- Note: the APPROX-PRODUCT falsifier ("any unlabeled product restated as a bill") is mechanical — but it polices a label on a quantity that V1-A2 shows is not a tax object; the fix must precede the label, or the label legitimizes a wrong number.

## S2-D. RISK & DEFECT COVERAGE — GOOD BONES, ONE MISSING (V1-A2, V1-A6)

- Ledger 1–5 are real and correctly cautious (model values at two snapshots; ecological product of means; reassessment-cycle mixing; exemptions/appeals interactions; inherited commercial-universe selection). Defect 2 (APPROX-PRODUCT bounds nothing at parcel grain) is exactly the right caution.
- **Missing (V1-A2): the ledger never states that `mean_effective_rate` is an appeal-reduction proxy, not a tax rate, and that no tax amount/rate exists in any frozen input.** Defect 2 treats "certified value × effective rate" as an ecological *tax* approximation; the actual defect is stronger — the variable is not a tax measure at all. The ledger must name this squarely.
- **Missing (V1-A6): cross-charge basis note with R1** (R1 ledger 6 in R1-A7 — the cluster-level assignment — inherits into V1 leg B and should be stated here as inherited).

## S2-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT

- Cap 60 for: one e14 join (1,553 rows), paired-delta distribution over 649 value-pairs, a 51-row block-group tax-basis slice, and a gap-statement memo. Lighter than R1; well inside cap. Continuation via standing PINS-7 is adequate. Interpreter must nonetheless be the pinned `~/miniconda/bin/python` (num stack) — inherited from V1-A1's crosswalk dependency.

## S2-F. SCOPE DISCIPLINE — PASS WITH V1-A1, V1-A5(minor)

- Paths resolve; non-goals correctly single-home (no tax-bill capture; no rent — R1 owns it; no burden-fairness language; R-B3). The tax-gap statement (item 3) is the right instrument and correctly names the capture a real tax series would require.
- **Leak (V1-A1): item 7's unverifiable "FROZEN" crosswalk** (no sha, no grain guard).
- **Leak (V1-A5, non-blocking): four of the six shared inputs are carried by reference** ("identical to R1 items 1–6 ... this charge re-states the paths only") with the build-script sha inline but not the other five shas. Because R1 is frozen and byte-verified at disk (all MATCH) and V1 dispatches only after R1 gates, the by-reference resolves here — unlike the N1-A1 failure where the reference pointed at nothing. Acceptable, but strictest convention restates all six shas inline; recommend it, do not block.
- Cross-charge consistency R1↔V1: same six frozen inputs, same shas; leg A is shared on e14 (R1-A5 binds cell identity); leg B is the R1 crosswalk (V1-A1 binds its sha+grain). Terminology drifts only on "census block" (R1) vs "block group" (V1) — resolved by R1-A1 to block-group on both sides.

## S2 AMENDMENTS (patch-ready)

**V1-A1 (BLOCKING — dependency pin + grain guard; §FROZEN INPUTS item 7).**
Exact text to change:
`7. attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv — the R1
   crosswalk, FROZEN ONLY IF R1 HAS GATED (this charge dispatches
   after R1's gate; if R1 is not gated at dispatch time this charge is
   NOT DISPATCHABLE — declared dependency, never run in parallel with
   R1).`
Replacement:
`7. attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv — the R1 crosswalk, FROZEN and DEPENDENT. DISPATCH GUARD (unchanged in force): this charge dispatches only after R1's gate; if R1 is not gated at dispatch this charge is NOT DISPATCHABLE and is never run in parallel with R1. AT DISPATCH the orchestrator measures this file's sha256 and records it at gate; STOP on mismatch or absence. GRAIN GUARD: the crosswalk MUST be pin10 → 12-digit block-GROUP geoid (= M5 block_full[:12], R1-A1); if R1 shipped any other grain (e.g. 15-digit census block) this charge is NOT DISPATCHABLE, because leg B joins at block-group.`
Why: a "FROZEN" input with no sha cannot be gate-verified, and no guard binds V1 leg B's block-group join to the actual crosswalk grain (R1 currently says "census block GEOID").

**V1-A2 (BLOCKING — correct the tax variable; §PRIMARY OBJECTIVE leg B + §ANALYSIS item 2 + §ANALYSIS item 3 + §DEFECT LEDGER 2).**
Exact text to change — §ANALYSIS item 2:
`implied per-parcel certified-value burden = mean_certified_value × mean_effective_rate computed ONLY as the product of two published panel means with the composition caveat inline (an ecological approximation, labeled APPROX-PRODUCT, never restated as a parcel tax bill).`
Replacement:
`certified-value-scaled APPEAL-REDUCTION proxy = mean_certified_value × mean_effective_rate, computed ONLY as the product of two published panel means (both from e22-blockgroup-panel.csv). CRITICAL BASIS NOTE: e22 mean_effective_rate is DEFINED as reduction_dollars / certified_value_sum (e22-close.md l.102) — an APPEAL-REDUCTION fraction, NOT a property-tax/levy rate; the product therefore equals mean appeal-reduction dollars per event, NOT a tax burden. It is labeled APPROX-PRODUCT and as an appeal-reduction proxy in every cell, and is never restated as a tax bill, a tax rate, or a "burden."`
AND exact text to change — §PRIMARY OBJECTIVE leg B:
`(leg B) the property-tax basis from e22 — mean certified value and mean effective rate by block group with corridor composition`
Replacement:
`(leg B) the ASSESSED-VALUE basis plus appeal-reduction proxy from e22 — mean certified value and mean appeal-reduction fraction (panel column mean_effective_rate, defined reduction/certified) by block group with corridor composition; NO property-tax amount or levy rate exists in any frozen input (e14 carries only taxdist/taxpayer labels, no tax column)`
AND exact text to change — §ANALYSIS item 3, the clause `effective-rate panel exists at block grain for one period`:
Replacement:
`an appeal-reduction proxy panel exists at block-GROUP grain for one period (mean_effective_rate = reduction/certified — NOT a tax rate);`
AND exact text to change — §DEFECT LEDGER 2:
`2. Certified value × effective rate is an ecological product of two means (APPROX-PRODUCT) — it bounds nothing at parcel grain and is labeled everywhere it appears.`
Replacement:
`2. e22 mean_effective_rate is an APPEAL-REDUCTION proxy (reduction_dollars / certified_value_sum), NOT a property-tax rate; no tax amount or levy rate exists in any frozen input. Certified value × mean_effective_rate is therefore an appeal-reduction-dollar product, an ecological product of two means (APPROX-PRODUCT) that bounds nothing at parcel grain and is labeled, as an appeal-reduction proxy, everywhere it appears.`
Why: the charge names and computes a "property-tax basis"/"certified-value burden" from a variable that measures appeal reductions, and e14 has no tax column — the central leg-B object is misidentified. The APPROX-PRODUCT label must sit on the corrected quantity.

**V1-A3 (pin identity + multi-row + boundary_mode; §ANALYSIS items 1–2 + §ACCEPTANCE Leg A/Leg B).**
Exact text to change — §ANALYSIS item 1, the clause `paired 2021↔2024 parcels: value delta distribution (raw dollars and percent, as-recorded), median paired delta per corridor.`
Replacement:
`paired 2021↔2024 parcels (parcel = pin10, first ten digits of keypin): value delta distribution (raw dollars and percent, as-recorded), median paired delta per corridor. A (pin10, year) cell may hold >1 e14 row (measured 52 cells, max 7; 23 duplicate (keypin,year); 15 pin10 collapse >1 keypin) — state the per-year representative/multi-row rule BEFORE pairing so each pin10 is in the paired pool xor the unpaired pool under one definition (measured 693 both-year pin10; 649 finalmarketvalue-both).`
AND exact text to change — §ACCEPTANCE:
`- [ ] Leg B conservation: panel rows reconcile exactly; crosswalk coverage sums to 5,133. FALSIFIER: any count gap.`
Replacement:
`- [ ] Leg B conservation: the named panel slice WARD44_ONLY/INCLUDING_APPROX reconciles exactly (51 rows measured; EXCLUDING_APPROX 46 and both 97 carried only as declared sensitivity, never mixed into the primary); crosswalk coverage sums to 5,133 (2,856 assigned + 2,277 unassigned). FALSIFIER: any count gap at the named slice.`
Why: same pin-identity and boundary_mode ambiguities as R1-A2/R1-A4; the denominators are otherwise unfalsifiable.

**V1-A4 (terminology: block GROUP; §ANALYSIS item 2 + §DEFECT LEDGER 4).**
Exact text to change — §ANALYSIS item 2, the clause `2. v1-tax-basis-by-corridor.csv (leg B): block groups × corridor composition (R1 crosswalk):`
Replacement: `2. v1-tax-basis-by-corridor.csv (leg B): block GROUPS (12-digit geoid = M5 block_full[:12]; the e22 panel grain) × corridor composition (R1 crosswalk):`
AND exact text to change — §DEFECT LEDGER 4, the clause `(e22 appeal_success_rate exists at block grain)`
Replacement: `(e22 appeal_success_rate exists at block-GROUP grain, 12-digit geoid)`
Why: the panel geoid is 12 digits (block group); "block grain" invites a seat to read a finer 15-digit block that the data does not carry.

**V1-A5 (operational NO-FETCH + determinism form; §ACCEPTANCE; port N1-A4/N2-A7).**
Exact text to change:
`- [ ] Zero network fetches; chunk-log sha
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49
      unchanged. FALSIFIER: any fetch event or sha change.`
Replacement:
`- [ ] Zero network fetches: no web_fetch, web_search, curl, or any HTTP/browser/search tool event in the seat's persisted cmd-lane session transcript (the jsonl whose usage.costUsd records the close sums); the only network-host strings are inert text already present in frozen inputs. The seat re-measures attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256 at gate AND close and asserts equality with 69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49. Determinism: outputs are re-produced by RE-RUNNING the same build procedure (not by paraphrase or re-write); byte-identical shas required. FALSIFIER: any fetch/search tool event, any chunk-log sha change, or any re-run sha drift.`
Why: the one-clause form is not the operational precedent form; determinism can otherwise be "passed" by rewriting.

**V1-A6 (defect ledger append: inherited cluster-level assignment; §DEFECT LEDGER).**
Exact text to change: `5. Commercial-universe selection (defect ledger 5 of R1) inherits here.`
Replacement (same item 5, then append 6):
`5. Commercial-universe selection (defect ledger 5 of R1) inherits here.`
`6. The R1 crosswalk is CLUSTER-level (pin inherits its cluster's block-group geoid; R1 defect ledger 6 inherits). Every leg-B corridor composition rests on a cluster assignment carried to parcels, not a parcel-centroid measurement; 2,277 of 5,133 pins carry no block group. Stated in every leg-B header.`
Why: the cluster-level limitation is the largest basis-inflation risk carried into V1 leg B and must be named as inherited.

---

## WHAT IS SOUND (no change needed)

- Both charges: R-B3 facts-only discipline is airtight; non-goals correctly single-home rent (R1) vs tax (V1) vs narrative (upstream); defect ledger bones are the right failure classes; cap/token discipline is plausible with real headroom; determinism-by-sha and chunk-log pinning are the correct instruments (needing only the operational form).
- R1: leg A is essentially executable (axis is a clean 5,133-pin join key; e14→axis leaves only carried UNCLASSIFIABLE rows); basis caveats keep assessor-model rent from being narrated as observed rent; two-snapshot ≠ trend is an honest guard.
- V1: `APPROX-PRODUCT` discipline and the tax-gap statement (named capture, route/grain/columns) are exactly right once the underlying variable is corrected; the paired-delta "both years numeric, no imputation" rule is a clean falsifier; no zero-valued 2021 denominators exist (0 rows), so percent deltas are well-defined.
- Cross-charge: the R1→V1 dependency is a correct, explicitly declared serial dependency (never parallel); the six shared frozen inputs are the same files with the same shas (verified 6/6 at disk).

## COST / METERING

Persisted cmd-lane session `~/.commandcode/projects/home-greenknight-ward44-model/4851a163-aefb-42cf-a77b-b824c3facb64.jsonl`: measured `usage.costUsd` records summed at verdict-authoring time (read-only local census, batched shells, no corpus re-reads) = **$0.0287361420 across 11 records** (measured, never estimated; the verdict-file write adds ≤1 record). Model `deepseek/deepseek-v4.1-flash` on the cmd lane throughout. T1 turns≈10/50.

JUDGE-COMPLETE
