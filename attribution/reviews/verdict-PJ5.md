# VERDICT-PJ5 — Independent blind review of five staged capture charges (S1–S5)

Seat: judge (blind). Lane/billing (verbatim per brief): this seat runs on the opencode lane via OpenRouter, model openrouter/meta/muse-spark-1.3-contributor. Not commandcode/GOAT, not Nous, not Xiaomi local CLI.
SHAs verified FIRST ACTION (all five, before any review; all MATCH, review proceeded):
- S1 CHARGE-ATTR-C1-CRIME-PANEL-v1.md sha256 345bf1c63ec8e9763b7757fa23ccfee93cb5be892ba79907c5c5e8abb0cf8dc5 MATCH
- S2 CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md sha256 a3901541a413433d9d268ffdf1544b8f1944b8c83193586ee53326f7f2082eb9e63 MATCH
- S3 CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md sha256 26ae214aeaceaff1148599c50d1dbeee949413f7297cc5bb5e4717b093022 MATCH
- S4 CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md sha256 371e24a4862d8df94db0fa504e6fa15e58af749f085faae24eebf7d76525b767 MATCH
- S5 CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md sha256 ccb0921d4f47853ec866ca9cdd90b06fc5f096e26f2c705ed0ae66b043340b MATCH
Method: judged the CHARGE TEXT ONLY against disk read-only. No charge edited; no fetches; no sibling-verdict reads (neither verdict-PA5 nor verdict-PE5 opened). Frozen-input shas re-measured at disk: M4 boundary cccea265… MATCH; n2-corridor-axis bd462753… MATCH; e22 panel (analysis path) 1c9dc8fc… MATCH; e5 permits 554c8289… MATCH; t13-precinct-universe 86b8d74c… MATCH; e13 universe 84c6c79b… MATCH. ONE PATH MISS: X1 frozen input 2 names `attribution/captures/e22-blockgroup-panel.csv`, which DOES NOT EXIST at disk (sha256sum: No such file or directory); the e22 panel exists only at `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`. Permitted precedents read (verdict-RVA, FOLD-VP1-panel) read-only.

## HEADER VERDICTS
- S1 C1 CRIME-PANEL: SOUND-WITH-AMENDMENTS (S1-A1 BLOCKING, S1-A2 BLOCKING; S1-A3..A6 non-blocking)
- S2 G1 DEMOGRAPHIC-PANEL: SOUND-WITH-AMENDMENTS (S2-A1 BLOCKING; S2-A2..A5 non-blocking)
- S3 X1 TAX-DELINQUENCY-CAPTURE: SOUND-WITH-AMENDMENTS (S3-A1 BLOCKING path-miss, S3-A2 BLOCKING scope; S3-A3..A6 non-blocking)
- S4 P1 CONSTRUCTION-VALUE-SERIES: SOUND-WITH-AMENDMENTS (no single blocking fail; S4-A1..A5 all required for dispatch)
- S5 V2 VACANT-LAND-INVENTORY: SOUND-WITH-AMENDMENTS (S5-A1 BLOCKING dependency-pin; S5-A2..A6 non-blocking)

## S1 — C1 CRIME-PANEL
Primary objective: ward (or bounding-tract) incident panel 2001–2026, block-level geocode, tract-year counts by FBI-urable vs non-urable classes; counts/rates only.

### S1-A. EXECUTABILITY — CONDITIONAL (needs S1-A1, S1-A2)
- The ward-boundary filter path resolves: `verified/stage-1/M4-ward44-boundary.geojson` exists, sha MATCH. The corridor axis resolves with sha MATCH.
- FAIL-1 (BLOCKING, S1-A1): the tract join is unexecutable as written. §ANALYSIS item 3 demands `c1-tract-year-counts.csv: counts by year × class group × tract/block-group` while §PRIMARY OBJECTIVE says "the ward (or bounding tracts)". Neither the frozen set nor any named guard supplies the bounding-tract universe: no tract list, no tract polygon source, no block→tract assignment rule, no vintage named (2010 tracer? 2020?). A seat cannot build "counts by tract" from a ward polygon plus an n2 axis alone, and the "or" leaves the denominator undefined (ward-filtered pins vs bounding-tract pins are different populations). The incident universe (which pins/incidents count) is therefore not constructible from the frozen inputs alone.
- FAIL-2 (BLOCKING, S1-A2): the classification mapping is unnamed. The charge requires an "urable vs non-urable" split of published Chicago crime types but names no mapping table, no FBI crosswalk source, and no deliverable holding the mapping — unlike P1 which at least requires its mapping table as a deliverable. With 25 years of published type-vocabulary drift, two seats will split the same incidents differently and both will pass the census falsifier (counts still reconcile). The falsifier is two-sided on counts but blind to classification.
- The census falsifier ("any count gap") is otherwise mechanical: incident-row count vs tract-year cell sum is checkable.

### S1-B. SPEC COMPLETENESS — PASS WITH S1-A1, S1-A2, S1-A3
- Framing discipline (counts/rates only, never characterizations) and the three-item defect ledger (block-anchored precision; reporting-practice caveats recorded not corrected; CITY record vs experience) are the right bones.
- Gap (S1-A3): the edge rule is declared-to-exist but not specified. "Edge incidents georeferenced to the ward boundary polygon are included with the edge rule declared" lets the seat invent any inclusion rule at runtime (touching? centroid-in? block-centroid-in?). The rule must be pinned pre-bulk (e.g. block-point-in-polygon, ties stated) or two runs disagree on the boundary cohort.

### S1-C. ACCEPTANCE FALSIFIABILITY — PASS WITH S1-A4
- Probe-precedes-bulk, conservation census, determinism-by-sha, chunk-log-no-foreign-host are each two-sided in intent.
- Gap (S1-A4): the chunk-log/NO-FETCH line is the thin one-clause form ("chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event"). It names no prohibited tool events, no session-ledger audit path, no inert-text carve-out, and no re-run-not-rewrite clause — the operational form the RVA precedent requires (R1-A6/V1-A5 port of N1-A4/N2-A7). As written a seat can satisfy "determinism" by rewriting rather than re-running.

### S1-D. RISK & DEFECT COVERAGE — PASS WITH S1-A5
- Ledger items 1–3 are the correct core classes. Missing (S1-A5): 25-year type-vocabulary drift has no mapping-version defect (the urable split needs a versioned mapping + unmapped-type rule — cf. P1's vocabulary-drift defect, which this charge lacks); and the ward-vs-bounding-tract denominator choice is itself a basis fact that must be fenced (a tract-denominated rate over a ward-filtered numerator is the classic silent mismatch).

### S1-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 100, flash tier, for a probe plus a 25-year filtered incident pull aggregated to tract-year cells: plausible with headroom. Session-persisted + costUsd measured is recorded. No citywide bulk is authorized (ward/bounding-tract filter only) — correctly fenced.

### S1-F. SCOPE DISCIPLINE — PASS WITH S1-A6
- Non-goals correctly single-home narrative and cross-corpus joins elsewhere (no demographic cross-references in this capture — a later analysis owns the join). No citywide bulk anywhere.
- Leak (S1-A6): "aggregated in the readout to tract-year counts" vs §ANALYSIS "counts by year × class group × tract/block-group" — the readout grain (tract) and the deliverable grain (tract/block-group) disagree. Pin one grain or declare both with the reconciliation between them.

### S1 AMENDMENTS (patch-ready; quoted text is the file's wording)
- **S1-A1 (BLOCKING — bounding universe + join rule; §PRIMARY OBJECTIVE + §ANALYSIS item 2/3).** Exact text to change — §PRIMARY OBJECTIVE: `Capture the crime incident panel for the ward (or bounding tracts)`. Replacement: `Capture the crime incident panel for the ward: incident rows ward-filtered by the edge rule in S1-A3; the TRACT-year table additionally carries the NAMED bounding-tract set (tract GEOIDs + vintage, declared in the probe from the published tract layer) so every incident lands in exactly one (year, class, tract) cell or a declared OUT-OF-UNIVERSE bin — ward-filtered pins and bounding-tract pins are never mixed in one denominator.` Why: "or" leaves the incident universe undefined; no tract source or block→tract rule exists in the frozen set.
- **S1-A2 (BLOCKING — urable mapping deliverable; §ANALYSIS).** Exact text to change — §ANALYSIS item 2: `c1-incidents-ward44.csv: incident rows as published (no reclassification), ward-filtered with the edge rule applied.` Replacement: `c1-incidents-ward44.csv: incident rows as published (no reclassification), ward-filtered with the edge rule applied. c1-class-map.csv (NEW deliverable): the published-type → URABLE / NON-URABLE mapping table as applied (versioned by the probe against the source's type vocabulary; unmapped types declared, never forced; the table is applied as written, never re-tuned).` Why: without a frozen mapping the urable split is seat-invented and 25-year vocabulary drift makes it unfalsifiable.
- **S1-A3 (edge rule pinned; §SOURCE LADDER).** Exact text to change: `BOUNDING: the ward boundary polygon is the filter; edge incidents georeferenced to the ward boundary polygon are included with the edge rule declared.` Replacement: `BOUNDING: the ward boundary polygon is the filter; edge incidents are included iff the published block geocode point falls inside the M4 polygon (point-in-polygon; boundary-touching = IN; ties/un-geocodable declared with reason, never absorbed).` Why: "declared" at runtime is not a rule.
- **S1-A4 (operational NO-FETCH + determinism; §ACCEPTANCE).** Exact text to change: `- [ ] chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event.` Replacement: `- [ ] Zero network fetches: no web_fetch, web_search, curl, or any HTTP/browser/search tool event in the seat's persisted session transcript; the only network-host strings are inert text already present in frozen inputs. chunk-log sha re-measured at gate AND close, equality asserted. Determinism: outputs re-produced by RE-RUNNING the same build procedure (not paraphrase/re-write); byte-identical shas required. FALSIFIER: any fetch/search tool event, any chunk-log sha change, or any re-run sha drift.` Why: ports the RVA R1-A6/V1-A5 operational form; blocks rewrite-passes-determinism.
- **S1-A5 (ledger append; §DEFECT LEDGER).** Append `4. Published type-vocabulary drift across 2001–2026 is handled SOLELY by the versioned c1-class-map.csv (S1-A2); unmapped types are declared, never forced. 5. The ward-filtered incident numerator and the bounding-tract denominator are different populations; any rate states both, never a tract-denominated rate over an undeclared numerator.` Why: names the two silent-mismatch classes.
- **S1-A6 (grain agreement; §PRIMARY OBJECTIVE).** Exact text to change: `aggregated in the readout to tract-year counts by FBI-urable vs non-urable classes`. Replacement: `aggregated in the readout to TRACT-year counts by FBI-urable vs non-urable classes (the deliverable's block-group split, if carried, reconciles cell-for-cell to the tract rollup; one grain is primary and named).` Why: readout says tract, deliverable says tract/block-group.

## S2 — G1 DEMOGRAPHIC-PANEL
Primary objective: tract/block-group demographic time panel 1990/2000/2010/2020 + ACS 2009–2024 (population, income, race/ethnicity shares, tenure, vacancy, education) at finest published grain.

### S2-A. EXECUTABILITY — CONDITIONAL (needs S2-A1)
- Both frozen inputs resolve with MATCH shas: M4 boundary cccea265…; e22 panel (analysis path `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`) 1c9dc8fc… — the charge's only path-form deviation ("attribution/analysis/..." given vs the brief's expectation) is benign: the file exists AT the stated path with the stated sha. Grain check + crosswalk/era-split declaration in the probe is the correct instrument for the 1990/2000-vs-2010 vintage break.
- FAIL (BLOCKING, S2-A1): year-window feasibility is pre-declared beyond what the ladder guarantees. The charge promises "1990/2000/2010/2020 decennial + ACS where offered, at the finest published grain" with 1990 tract income reachable via probe declaration, while its own defect ledger concedes "1990 tract income at tract tract grain is partially reconstructed in modern archives; reachability declared in the probe". A staged charge may not promise a 1990-income leg whose source the probe has not yet measured (FOLD-VP1 F3 / admissions-of-record class: no capture stages a data premise the probe has not measured). The probe must carry a STOP/EMPTY rule for the unreachable-era leg rather than a declaration.
- ACS MOE-carried-never-dropped is correctly specified; per-row source-table citation + era/vintage labels are the right lineage instrument.

### S2-B. SPEC COMPLETENESS — PASS WITH S2-A2
- Gap (S2-A2): "finest published grain" is ambiguous across eras (tract in 1990 vs block-group in 2010+). The panel deliverable says "geography × year × metric" without stating whether geography is one mixed-grain table (with grain column) or era-split tables. Require the grain column (GEOID + grain + vintage per row) so a 1990 tract row is never row-mixed with a 2010 block-group row.

### S2-C. ACCEPTANCE FALSIFIABILITY — PASS WITH S2-A3
- All four lines two-sided in intent. Same thin-form gap as S1: the chunk-log line lacks the operational NO-FETCH form (prohibited events, ledger path, re-run clause) → S2-A3 ports it.

### S2-D. RISK & DEFECT COVERAGE — PASS WITH S2-A4
- Ledger 1–3 are the right failure classes (vintage split, MOE, 1990 reachability). Missing (S2-A4): silent-splice prohibition needs a mechanical form — the era-split vs crosswalk choice must be ONE declared rule applied to ALL decades (no per-decade shopping), and any crosswalk application must carry the crosswalk's own error/approximation label into every affected cell.

### S2-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 100 flash for a Census-API panel build across ~5 censuses + ACS: plausible. No bulk violation (open-API tract/BG slices only).

### S2-F. SCOPE DISCIPLINE — PASS, NO AMENDMENT
- Non-goals airtight (no causal/narrative claims; no above-grain aggregation; R-B3 binds). No cross-charge conflict: correctly consumes nothing gated except the e22 2010+ anchor, and correctly refuses to splice silently.

### S2 AMENDMENTS
- **S2-A1 (BLOCKING — unreachable-era STOP rule; §SOURCE LADDER + §ANALYSIS).** Exact text to change — §SOURCE LADDER: `GRAIN CHECK IN PROBE: tract grain with 1990 reachability declared`. Replacement: `GRAIN CHECK IN PROBE: tract grain with 1990 reachability MEASURED; any era/metric unreachable at tract grain returns EMPTY: <reason> for those cells (never reconstructed, never imputed), and if no 1990 source exists at tract grain the 1990 leg is declared EMPTY: unreachable-digitally and named for a later capture.` Why: the charge's own ledger admits partial reconstruction; staged premise must be probe-measured (VP1-F3 class).
- **S2-A2 (grain column; §ANALYSIS item 2).** Exact text to change: `g1-demographic-panel.csv: geography × year × metric (population, median household income, race/ethnicity shares, owner/renter units, vacancy rate, bachelor's+ share), with source-table citation per row and era/vintage labels.` Replacement (append): `…era/vintage labels. Every row carries GEOID + GRAIN (tract/block-group) + VINTAGE; mixed-grain rows are never aggregated without the grain stated.` Why: "finest published grain" differs by era; unlabeled mixing is silent splicing.
- **S2-A3 (operational NO-FETCH; §ACCEPTANCE).** Same port as S1-A4 applied to the G1 chunk-log line. Why: identical thin form.
- **S2-A4 (splice fence; §ANALYSIS item 3).** Exact text to change: `g1-boundary-crosswalk.md: the tract-vintage handling record (crosswalk used or era-split declared).` Replacement: `g1-boundary-crosswalk.md: the tract-vintage handling record — EXACTLY ONE rule (published crosswalk with its version cited, or era-split) applied to ALL decades, never per-decade shopping; every crosswalked cell carries the crosswalk approximation label.` Why: per-decade rule shopping is the silent-splice vector.
- **S2-A5 (tolerance-free conservation; §ACCEPTANCE).** No text change to the census line (it already demands exactness: "any silent unit or count gap"); record as INTERPRETATION: the expected-unit denominator is the probe-declared year-window × geography set, frozen at probe-byte-stability, never narrowed at close to absorb gaps. Why: prevents the probe window from drifting to fit fetched rows.

## S3 — X1 TAX-DELINQUENCY-CAPTURE
Primary objective: annual delinquent-property lists (PIN grain, year, amount) + scavenger-sale cycles 1990–2026; same route to later carry the tax-bill series (named companion capture).

### S3-A. EXECUTABILITY — FAIL AS WRITTEN (needs S3-A1, S3-A2)
- FAIL-1 (BLOCKING, S3-A1): frozen input 2 does not resolve. `attribution/captures/e22-blockgroup-panel.csv sha256 1c9dc8fc…` — measured: NO SUCH FILE (sha256sum: No such file or directory). The bytes exist only at `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv` (same sha). A "frozen" input naming a nonexistent path cannot be gate-verified; the seat must either fail the gate or reach outside the frozen set. One-path fix, but blocking until repaired.
- FAIL-2 (BLOCKING, S3-A2): the pre-digital premise is staged but unmeasured. The ladder promises "scavenger-sale cycle records 1990–2026 where the source offers them" with "pre-digital depth named OPEN if absent", yet no probe measurement establishes what the Treasurer/Clerk open-data surfaces actually offer (earliest year? PIN grain throughout? amount columns?). Per the estate's VP1-F3 rule this is the same defect class as the VP1 "assumed archive": the probe must MEASURE earliest-reachable-year and grain before any bulk, with a STOP/EMPTY rule for the unreachable span — "named OPEN" alone lets a 1990–2026 promise ride on an unmeasured surface.
- The PIN-grain year-window declaration in the probe is otherwise the right instrument; purchaser-name handling under R-B3 (recurring-name facts, never identities) is correctly fenced.

### S3-B. SPEC COMPLETENESS — PASS WITH S3-A3
- Gap (S3-A3): delinquency-panel grain undefined under multi-record years. A PIN-year may carry multiple delinquency records (installments, duplicate lists); `PIN × year → delinquent flag/amount` needs the per-cell rule (row-identity or declared collapse, amount = sum vs max vs as-listed) stated before the census falsifier means anything — the same multi-row class as R1-A2.

### S3-C. ACCEPTANCE FALSIFIABILITY — PASS WITH S3-A4
- Four lines two-sided in intent; same thin chunk-log form → S3-A4 ports the operational NO-FETCH/determinism form.

### S3-D. RISK & DEFECT COVERAGE — PASS WITH S3-A5
- Ledger 1–3 correct (lag, as-published amounts, sparse pre-digital outcomes). Missing (S3-A5): list-vs-status confusion — a delinquency LIST is a publication event, not a payment-status measurement; the panel must carry list-date vs status-year distinctly, or a seat will narrate publication timing as delinquency timing.

### S3-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 100 flash for a Treasurer/Clerk probe + PIN-year panel: plausible. No citywide bulk authorized (ward-44 mechanism layer; PIN universe implied by axis — should be explicit but is not a cost risk).

### S3-F. SCOPE DISCIPLINE — PASS WITH S3-A2, S3-A6
- Cross-charge consistency CHECKED: the V1 tax-gap statement's "named capture (Cook County Treasurer tax-bill history per pin, or the assessor's tax calculation export) ... with route, grain, and columns" vs X1's "the same route that can later carry the tax-bill series (named companion capture)". These AGREE in direction (X1's Treasurer route = one of V1's two named routes) but X1's "the same route" overclaims: V1 names TWO candidate routes (Treasurer bill history OR assessor calculation export) while X1 presumes the Treasurer route is the one. S3-A6 narrows X1 to a route-measured statement.
- No citywide bulk: correctly ward-44 PIN-grain; Treasurer/Clerk hosts only.

### S3 AMENDMENTS
- **S3-A1 (BLOCKING — repair frozen-input path; §FROZEN INPUTS item 2).** Exact text to change: `2. attribution/captures/e22-blockgroup-panel.csv sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9 (the appeal/reduction panel cross-reference)`. Replacement: `2. attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9 (the appeal/reduction panel cross-reference)`. Why: the named path does not exist; bytes+sha exist at the analysis path (measured MATCH). Single-path repair.
- **S3-A2 (BLOCKING — probe-measured reachability + STOP; §SOURCE LADDER).** Exact text to change: `GRAIN CHECK IN PROBE: PIN grain and earliest reachable year declared; pre-digital depth named OPEN if absent.` Replacement: `GRAIN CHECK IN PROBE: PIN grain and earliest reachable year MEASURED on the named Treasurer/Clerk surfaces before any bulk; any year-span or column unreachable on the open surfaces returns EMPTY: <reason> (never reconstructed), and if the pre-digital span has no open source it is declared EMPTY: unreachable-digitally and named for a later capture — never carried as 1990–2026 on an unmeasured premise.` Why: VP1-F3 class; "named OPEN" is not reachability.
- **S3-A3 (per-cell rule; §ANALYSIS item 2).** Exact text to change: `x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as published.` Replacement: `x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as published, with the per-(PIN,year)-cell rule declared in the probe (multiple records in one year: row-identity vs declared collapse; amount = as-listed rule stated, never summed silently).` Why: multi-record years make the census unfalsifiable without the rule.
- **S3-A4 (operational NO-FETCH; §ACCEPTANCE).** Same port as S1-A4. Why: identical thin form.
- **S3-A5 (ledger append; §DEFECT LEDGER).** Append `4. A published delinquency list is a PUBLICATION event, not a payment-status measurement: every row carries list-date distinct from status-year; publication timing is never narrated as delinquency timing.` Why: the list/status confusion is the mechanism layer's classic misreading.
- **S3-A6 (route modesty; §PRIMARY OBJECTIVE).** Exact text to change: `and the same route that can later carry the tax-bill series (named companion capture)`. Replacement: `a route the V1 gap statement may later confirm as the tax-bill-series route (one of the two V1-named candidates; the probe measures which, never presumed)`. Why: V1 names two candidate routes; X1 cannot pre-select one.

## S4 — P1 CONSTRUCTION-VALUE-SERIES
Primary objective: year×corridor construction/renovation value series 2006–2026 from the already-captured e5 permit corpus (counts + declared values; new-construction vs alteration vs demolition-adjacent vs other).

### S4-A. EXECUTABILITY — PASS WITH S4-A1
- All three frozen inputs resolve with MATCH shas: e5 permits 554c8289… (exists; header carries `permit_type`, `issue_date`, `reported_cost`, `pin_list` — the series' load-bearing columns all present); axis bd462753…; t13-precinct-universe 86b8d74c… (25 rows; carries `ward_precinct` + `demolition_permits_n`).
- Gap (S4-A1, required): the e5→series join key is unnamed. The e5 header shows permits carry `pin_list` (free-text, possibly multi-PIN) while the axis/t13 universes are pin10-keyed; the charge never states the PIN-extraction rule (which PIN in a multi-PIN list? digits rule? unresolvable handling?) nor the corridor-assignment rule (via axis pin10? via situs snapshot with the axis's own year-of-address caveat?). Without it the "year × corridor" cell identity is seat-invented. Also undeclared: permit YEAR = issue_date year (vs application date) — defect ledger 3 says "permit year = issue year" but the e5 header carries both `application_start_date` and `issue_date`, so the rule must bind to the column name.
- The permit-type mapping table as a frozen-then-applied deliverable (never re-tuned) is exactly the right instrument (cf. S1-A2's missing equivalent).

### S4-B. SPEC COMPLETENESS — PASS WITH S4-A2
- Gap (S4-A2): present-n discipline per cell is under-specified. "Present-n declared per cell; values as recorded, never imputed" needs the explicit companion: reported_cost blanks/zeros handling (blank vs 0 vs exempt — cf. FOLD-VP1 F10 arms-length: blanks stay blank, never 0), so a mean over a cell with 40% blanks is not silently a mean over the non-blank 60% without saying so.

### S4-C. ACCEPTANCE FALSIFIABILITY — PASS WITH S4-A3
- Two lines, both mechanical in intent (determinism-by-sha; zero-fetch + chunk-log). The zero-fetch line ("Zero network fetches; chunk-log sha unchanged. FALSIFIER: any fetch event or sha change") is the thin form — but for an ANALYSIS seat with NO network fetches by law the more load-bearing gap (S4-A3) is: WHICH chunk-log? The charge sits under `analysis/p1-construction-series/` yet pins "chunk-log sha unchanged" without naming the chunk-log path (unlike capture charges whose chunk-log lives beside the bulk). Name the file + sha at dispatch or the falsifier has no pinned value.
- Determinism needs the same re-run-not-rewrite clause.

### S4-D. RISK & DEFECT COVERAGE — PASS WITH S4-A4
- Ledger 1–3 are the right classes (self-reported values; vocabulary drift via declared table; issue-year pipelining). Missing (S4-A4): multi-PIN permits + zero/blank-cost handling belong in the ledger as enumerated failure classes (they are the two silent-denominator vectors in this corpus).

### S4-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 60 for an on-disk join + aggregation over the e5 corpus: ample. NO-FETCH analysis seat — zero network cost by construction. Correctly the cheapest tier.

### S4-F. SCOPE DISCIPLINE — PASS, NO AMENDMENT
- Non-goals airtight (no cost-truth; no narrative; no cross-corpus joins beyond the axis). "Cross-referenced as counts only" for the demolition-band years is the correct fence. No citywide anything (corpus already ward-filtered). Correctly consumes the t13 precinct universe without recomputing demolitions.

### S4 AMENDMENTS
- **S4-A1 (join key + year column; §ANALYSIS item 1/2).** Exact text to change — §ANALYSIS item 2: `p1-value-series.csv: year × corridor × class — permit count and declared construction-value sum (present-n declared per cell; values as recorded, never imputed).` Replacement: `p1-value-series.csv: year × corridor × class — permit count and declared construction-value sum (present-n declared per cell; values as recorded, never imputed). JOIN RULE (declared in the mapping deliverable): corridor via axis pin10 extracted from e5 pin_list by the stated PIN rule (multi-PIN lists: rule stated; unresolvable declared, never dropped silently); YEAR = year(issue_date) (not application_start_date); permits without issue_date declared, never defaulted.` Why: pin_list is free-text multi-PIN; year column ambiguous between two date fields.
- **S4-A2 (blank/zero-cost rule; §ANALYSIS item 2).** Append to the S4-A1 replacement: ` reported_cost blanks stay blank (never 0); any zero is as-published; means state their denominator (non-blank count) in every cell.` Why: FOLD-VP1 F10 class; blank→0 silently inflates means.
- **S4-A3 (name the chunk-log; §ACCEPTANCE).** Exact text to change: `Zero network fetches; chunk-log sha unchanged. FALSIFIER: any fetch event or sha change.` Replacement: `Zero network fetches (analysis seat; NO-FETCH law binds absolutely — same operational event list as S1-A4). The chunk-log path + sha are recorded at dispatch (the log that gates this analysis seat) and re-measured at gate AND close with equality asserted. Determinism by RE-RUN, byte-identical shas. FALSIFIER: any fetch/search tool event, any chunk-log sha change, or any re-run sha drift.` Why: the chunk-log is unnamed and un-sha'd; thin form otherwise.
- **S4-A4 (ledger append; §DEFECT LEDGER).** Append `4. Multi-PIN permit lists and blank/zero reported_costs are enumerated failure classes: the join rule (S4-A1) and the blank discipline (S4-A2) absorb them; residual unresolvables are counted, never absorbed.` Why: names the corpus's two known denominator vectors.
- **S4-A5 (axis-caveat inheritance; §ANALYSIS item 3).** Exact text to change: `p1-summary.md: the series readout; the demolition-band years cross-referenced as counts only; every OPEN named.` Replacement: `p1-summary.md: the series readout; the demolition-band years cross-referenced as counts only; the axis's own year-of-address caveat (class = 2026-situs, not year-of-permit) is inherited in every corridor-year statement; every OPEN named.` Why: the axis header carries the caveat that corridor class reflects today's address; a 2006–2026 corridor series that forgets this launders timing.

## S5 — V2 VACANT-LAND-INVENTORY
Primary objective: vacant-lot / parking-lot inventory from gated geometry — N4 parcel areas + B1 footprints, ward-wide and per corridor; teardown-to-surface-lot lens; cross-tab vs demolition bands as counts, no causal language.

### S5-A. EXECUTABILITY — CONDITIONAL (needs S5-A1)
- Axis MATCH; e13 universe MATCH (class codes present in header: `class`, `char_*` — the assessor vacancy signal exists as a column). N4/B1 closes exist at disk with gate language (B1 close: "N4 dependency GATED"; N4 close carries gate verification). The vacancy rule (VACANT iff no-footprint AND assessor-class-in-declared-set, never footprint-absence alone) is the correct double-gated design and its falsifier is genuinely mechanical (a footprint-absent non-vacant-class PIN labeled VACANT = FAIL).
- FAIL (BLOCKING, S5-A1): the dependency pins are unmeasurable. §FROZEN INPUTS items 1–2 pin N4/B1 outputs as directories ("sha pinned in the close at first read") with NO file named and NO sha stated. "Pinned at first read" delegates the frozen set to the seat's runtime read — the opposite of frozen. The gate cannot verify what the charge does not name. Name the files + shas (or name the close-file lines that carry them) at dispatch, or the STOP-if-ungated guard has no verifiable object.

### S5-B. SPEC COMPLETENESS — PASS WITH S5-A2, S5-A3
- Gap (S5-A2): the vacant-compatible class set and the parking threshold are both "declared" at runtime — correctly flagged as declared, but with no provenance fence. Require: the vacant-compatible set is CENSUSED from the e13 class column (the charge already freezes e13) and published as a list before application; the footprint-ratio threshold is a single stated number with its formula (ratio = footprint_area / parcel_area, areas from N4/B1 in stated units), never tuned to hit a target vacancy count.
- Gap (S5-A3): e14 parking fields are invoked ("parking-indicative class or e14 parking fields") without e14 being a frozen input. A seat has no authority to read e14 here (FOLD-VP1 F8 class: e22 named in review angle but not in charge = no authority). Either freeze the e14 surface used or strike the reference.

### S5-C. ACCEPTANCE FALSIFIABILITY — STRONGEST OF THE FIVE, PASS WITH S5-A4
- The axis-exhaustiveness falsifier ("every axis PIN exactly once as BUILT/VACANT/PARKING-SUSPECT or UNRESOLVED-with-reason; FALSIFIER: any silent PIN") and the class-anchored-vacancy falsifier are both genuinely two-sided and mechanical — exemplary. Determinism + zero-fetch lines need only the operational port (S5-A4).

### S5-D. RISK & DEFECT COVERAGE — PASS WITH S5-A5
- Ledger 1–3 are the right classes (footprint vintage gaps; parking proxy; tax-status lag) and ledger 1's partial-absorption honesty is good. Missing (S5-A5): the 99xx-aggregate exclusion class — the N4 close measures assessor-aggregate 99xx pins (1420999001 et al., 24 polygons spanning the ward) and the FOLD-VP1 F2 ruling excludes 99xx pins from the 5,133 universe; the charge's "every axis PIN exactly once" census must state the 99xx handling (excluded per F2 with reason code, or carried distinctly) or the census denominator is ambiguous at its edge.

### S5-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 60, flash, on-disk geometry join: ample. NO-FETCH analysis seat. Dependency STOP (never partial-run) is the correct cost guard — an ungated dependency fails the seat rather than burning turns on a partial.

### S5-F. SCOPE DISCIPLINE — PASS WITH S5-A6
- Non-goals airtight (no use/market judgments; R-B3 binds). Consumes N4+B1 as gated dependencies with an explicit never-partial-run guard — the correct serial-dependency form (cf. V1-A1's dispatch guard, which this charge already matches in force).
- Leak (S5-A6): defect ledger 3 names "cross-tab with e19 condition onsets is a named secondary view, not computed here" — e19 is not a frozen input and no e19 surface is established in this review's evidence; a "named secondary view" over an unfrozen surface invites scope creep. Strike or freeze.

### S5 AMENDMENTS
- **S5-A1 (BLOCKING — name the dependency files + shas; §FROZEN INPUTS items 1–2).** Exact text to change: `1. attribution/captures/parcel-geometry-v1/ (N4 outputs; sha pinned in the close at first read) 2. attribution/captures/building-footprints-v1/ (B1 outputs; sha pinned in the close at first read)`. Replacement: `1. attribution/captures/parcel-geometry-v1/<named N4 output file(s)> sha256 <measured at dispatch, recorded at gate; STOP on mismatch/absence> 2. attribution/captures/building-footprints-v1/<named B1 output file(s)> sha256 <measured at dispatch, recorded at gate; STOP on mismatch/absence> (the closes' gate lines are corroboration, never the pin).` Why: directories with runtime-pinned shas are not frozen inputs; the gate cannot verify them.
- **S5-A2 (provenance fence for the two declared parameters; §ANALYSIS items 1–2).** Exact text to change — item 1: `(declared list from the class census)`. Replacement: `(declared list from a census of the frozen e13 class column, published before application, never tuned to a target count)`. AND item 2: `footprint ratio < declared threshold`. Replacement: `footprint ratio (= footprint_area/parcel_area in stated units) < ONE stated threshold, published before application, never tuned to a target count`. Why: "declared" without provenance is tunable at runtime.
- **S5-A3 (e14 authority; §ANALYSIS item 2).** Exact text to change: `with parking-indicative class or e14 parking fields`. Replacement: `with parking-indicative class (e13-frozen) or, ONLY IF frozen at dispatch with path+sha, the named e14 parking columns — otherwise struck`. Why: F8 class; no authority to read unfrozen surfaces.
- **S5-A4 (operational NO-FETCH; §ACCEPTANCE).** Same port as S1-A4 applied to the V2 zero-fetch line. Why: identical thin form.
- **S5-A5 (99xx handling; §ACCEPTANCE first line).** Exact text to change: `Every axis PIN appears exactly once as BUILT / VACANT / PARKING-SUSPECT, or is declared UNRESOLVED with reason.` Replacement: `Every axis PIN (the 5,133-pin universe; 99xx assessor-aggregate pins excluded per the program's F2 ruling with reason code, never silently unmatched) appears exactly once as BUILT / VACANT / PARKING-SUSPECT, or is declared UNRESOLVED with reason.` Why: N4-measured 99xx aggregates sit at the census edge.
- **S5-A6 (strike e19; §DEFECT LEDGER 3).** Exact text to change: `cross-tab with e19 condition onsets is a named secondary view, not computed here`. Replacement: `no e19 cross-tab is computed or promised here (no e19 surface is frozen in this charge)`. Why: unfrozen "named view" is scope creep.

## WHAT IS SOUND (no change needed)
- All five: staged-not-dispatched status with addressee seats correctly scoped (C1/G1/X1 capture-seat host-fenced; P1/V2 single-station NO-FETCH analysis seats); 25-/36-year windows honestly carried with era/vintage machinery where needed (G1) or demanded by amendment (X1); defect ledgers carry the right core failure classes in every charge; non-goals correctly single-home narrative/joins elsewhere; no citywide bulk in any charge.
- S1: CITY-record-vs-experience + counts-only framing is the right honesty pair for a crime panel.
- S2: MOE-carried-never-dropped + per-row source-table citation are exemplary lineage.
- S3: R-B3 purchaser-name fencing + no-interest-recomputation are exactly right.
- S4: mapping-table-frozen-then-applied + declared-values-never-imputed + demolition-crossref-as-counts-only are the strongest pre-registration instruments in the set.
- S5: the class-anchored vacancy rule + axis-exhaustive census + never-partial-run dependency guard are the strongest acceptance design in the set; defect 1's partial-absorption honesty is noted.

## COST / METERING
- Opencode session DB (`~/.local/share/opencode/opencode.db`), session table: this seat's session `Independent review of capture charges S1–S5` (model `meta/muse-spark-1.3-contributor` via openrouter), measured at verdict-authoring time: cost **0.010352582**, tokens input+output **87820**. No estimates; re-measured from the ledger, not projected. Meter turns (this seat): T1 turns≈14/120 at JUDGE-COMPLETE authoring.

## AMBIGUITIES
- None independently encountered beyond those recorded as amendments above (each carries both readings + evidence in its Why clause). Blindness observed: no verdict-PA5/PE5 reads, no subject edits; `git status` containment truth not disturbed (read-only review, no working-tree writes except this verdict file).

JUDGE-COMPLETE
