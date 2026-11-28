---
charge_id: CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: attribution/analysis/p1-construction-series/

## PRIMARY OBJECTIVE
Derive the construction/renovation value time series from the
already-captured e5 permit corpus: new-construction vs alteration vs
demolition permit counts and declared construction values by year and
corridor, 2006-2026 — the investment-side companion to the demolition
bands, from data already on disk.

## SOURCE LADDER (probe before bulk)
- N/A (analysis seat; NO-FETCH law binds absolutely).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/e5-permits-ward44.csv
   sha256 554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/analysis/t13-demolition/t13-year-contrast.csv (the
   demolition-BAND year series: columns year,wrecking_permits_n,
   description_demolition_permits_n,wrecking_permits_with_pin10_n,
   renovation_first_yes_pins_n,e19_transitions_n) — sha recorded at
   first read; AND attribution/analysis/t13-demolition/
   t13-precinct-year-demolition.csv (precinct × year demolition share)
   — sha recorded at first read. NOTE: the previously pinned
   t13-precinct-universe.csv carries NO year column and cannot supply
   "demolition-band years"; it may be retained only as a precinct
   roster, never as a band-year source.

## ANALYSIS (pre-registration)
Under analysis/p1-construction-series/:
1. p1-permit-class-census.csv: the e5 permit-type vocabulary census.
   The 9 observed values are (measured): PERMIT - NEW CONSTRUCTION
   (975); PERMIT - RENOVATION/ALTERATION (3,786); PERMIT -
   WRECKING/DEMOLITION (653); PERMIT – EXPRESS PERMIT PROGRAM (5,456,
   EN-DASH, a process CHANNEL not a work class); PERMIT - EASY PERMIT
   PROCESS (4,395, a CHANNEL); PERMIT - SIGNS (1,945); PERMIT -
   ELEVATOR EQUIPMENT (630); PERMIT - SCAFFOLDING (364); PERMIT -
   REINSTATE REVOKED PMT (132). The mapping table maps EACH value to
   EXACTLY ONE class (NEW-CONSTRUCTION / ALTERATION /
   DEMOLITION-ADJACENT / OTHER-WORK / OTHER-CHANNEL), is a deliverable
   applied as written, never re-tuned; an unmapped value is carried
   UNMAPPED, counted, never forced. EXPRESS/EASY are OTHER-CHANNEL and
   are NEVER reclassified as construction/alteration from
   work_description. Matching is exact-string including the en-dash
   variant; the census reports the value counts and the class totals.
2. p1-value-series.csv: year × corridor × class — permit count and
   declared construction-value sum (present-n declared per cell;
   values as recorded, never imputed). CORRIDOR = axis `class`
   (street carried only as a declared secondary split).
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
   that year's e5 row count (measured 2006=307 … 2026=619). YEAR =
   year(issue_date) (not application_start_date); permits without
   issue_date declared, never defaulted. reported_cost blanks stay
   blank (never 0); any zero is as-published; means state their
   denominator (non-blank count) in every cell.
3. p1-summary.md: the series readout; the demolition-band years
   cross-referenced as counts only from t13-year-contrast.csv /
   t13-precinct-year-demolition.csv (the year-dimensioned artifacts);
   the axis's own year-of-address caveat (class = 2026-situs, not
   year-of-permit) is inherited in every corridor-year statement; every
   OPEN named.

## ACCEPTANCE (falsifier each)
- [ ] Conservation census: every one of the 18,336 e5 rows lands in
      exactly one (year × corridor × class) cell or an UNASSIGNED-*/
      UNMAPPED-TYPE bucket; each year's bucket sum equals that year's
      row count. FALSIFIER: any row counted twice, any row missing
      from every bucket, or any bucket-sum gap.
- [ ] Determinism: outputs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
- [ ] Zero network fetches: no webfetch, web_search, curl, or any
      HTTP/browser/search tool event in the seat's persisted session
      transcript; the only network-host strings are inert text already
      present in frozen inputs. The chunk-log path + sha are recorded
      at dispatch (the log that gates this analysis seat) and
      re-measured at gate AND close with equality asserted. FALSIFIER:
      any fetch/search tool event, any chunk-log sha change, or any
      re-run sha drift.

## NON-GOALS
No cost-truth claims (declared values are applicant-stated);
no narrative; no cross-corpus joins beyond the axis.

## DEFECT LEDGER
1. Declared construction values are self-reported at application —
   a basis caveat carried in every cell.
2. Permit-class vocabulary drift across years is handled by the
   declared mapping table (§ANALYSIS item 1): each of the 9 measured
   permit_type values maps to EXACTLY ONE class; EXPRESS/EASY are
   process CHANNELS (OTHER-CHANNEL), never inferred to work classes
   from work_description; en-dash matching is exact-string; unmapped
   types are carried UNMAPPED, counted, never forced.
3. Permit year = issue year; pipelining effects are named, not
   modeled.
4. Multi-PIN permit lists and blank/zero reported_costs are
   enumerated failure classes: the join rule (§ANALYSIS item 2) and
   the blank discipline absorb them; residual unresolvables are
   counted, never absorbed.
5. reported_cost is BLANK on 752 of 18,336 rows (orchestrator-
   confirmed measured figure; 17,584 present). 453 present rows carry
   a literal '0' — present but zero, never imputed and never counted
   missing. present-n is declared per cell; blanks/zeros are never
   imputed. permit_status is blank on many rows; status is not a basis
   for inclusion.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 60.