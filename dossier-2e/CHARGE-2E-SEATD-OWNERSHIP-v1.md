---
charge_id: CHARGE-2E-SEATD-OWNERSHIP-v1
subject: Ownership clustering + assessment-reduction analysis over the full
  frozen inventory (Seat D, plan PLAN-seatD-ownership.md with the O1 long
  history now ON DISK)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directives 2026-11-24 — Seat D approved with the
  long history ruled in (O1 = CAPTURED via CHARGE-2E-HISTVAL-v1) and the
  practitioner layer captured (O2 = CAPTURED via CHARGE-2E-APPEALS-SCOUT-v1)
addressee_seat: analysis seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 120
status: STAGED FOR DISPATCH
stage: /home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership
related_plan: /home/greenknight/ward44-model/dossier-2e/PLAN-seatD-ownership.md
related_deliverable: /home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly/donor-development-dossier.md

## FROZEN INPUTS (verify every sha FIRST ACTION; mismatch = STOP, report
NOT-DONE, never re-retrieve. Paths relative to /home/greenknight/ward44-model.
KEY-DERIVATION RULE (judge round, binding on G1/G3/G4/G5): R6, SLICE-A and the
Assessor capture carry a 14-digit `pin` and NO pin10 column — derive
pin10 = pin.replace('-','')[:10] (judge-measured: Assessor pins contain ZERO
dashes; the earlier "dashed pin14" claim was wrong and is struck). R6 is
COUNTY-WIDE (34,578 derived pin10s) — filter to the 5,137-universe before any
computation. GRAIN RULE: pin14-grain sources carry multiple rows per
pin10-year (condominium units); reductions and values are computed PER PIN14
and SUMMED per pin10-year — the rollup policy is declared once here and binds
G3/G5. De-duplication in G1 is on (pin10, year, owner_name) — collapsing
(pin10, year) alone would erase co-owners (judge-measured example:
1420118044/2018 carries many distinct owner strings).)

| input | path | role |
|---|---|---|
| parcel universe | tables/w44_parcels_stage8.csv (5,230 rows; 5,137 distinct pin10) | keys |
| owner+mailing names, all years | dossier-2e/slices/slice-b-parcel-addresses.csv (457,565) | clustering |
| sales | dossier-2e/slices/slice-a-parcel-sales.csv (35,985, 1999-2026) | ratios |
| current assessment values 2022-2026 | verified/stage-5/R6-assessed-values.csv (mailed/certified/board) | reductions |
| HISTORICAL assessed values 1999-2021 | dossier-2e/dossier-work/h-histval/histval-uzyt-m557.csv (367,868; mailed/certified/board; source fields per h-histval/census_histval.md) | reductions |
| historical cross-check series | dossier-2e/dossier-work/h-histval/histval-tnes-dgyi.csv (195,723, 2010-2020) | cross-check |
| BOR appeal decisions + practitioner layer | dossier-2e/dossier-work/i-appeals/work/captures/slice-appeals-bor-7pny-nedm.csv (120,697, 2010-2025; appellant + attorney fields; native pin10) | appeals |
| Assessor appeals + agent layer | dossier-2e/dossier-work/i-appeals/work/captures/slice-appeals-assessor-y282-6ig3.csv (42,070 rows; year coverage MEASURED 2026-11-24: 1999=265, 2000=7,241, 2003=3, 2004=1, 2020=1, 2021-2026 substantive; agent fields; pin = PLAIN 14-digit, zero dashes) | appeals |
| historical recorder activity | dossier-2e/slices/historical/slice-historical-4f2q-h3b7.csv (6,980 logical rows; 16,549 physical lines — multi-line location field; 2013-2015; no names) | context |
| tax-sale buyers | dossier-2e/slices/context/slice-j-tax-sale-buyers.csv (209; buyer_name) | joins |
| roster (from dossier A) | dossier-2e/dossier-work/a-census/tables/donor_entity_roster.csv (95) | joins |
| donor hits (from dossier B) | dossier-2e/dossier-work/b-crossmatch/donor_property_hits.csv (137) | joins |

SHAS: each input's sha256 is in its producing manifest — full paths:
dossier-2e/slices/REFERENCE-MANIFEST-2e.csv (SLICE-A/B, historical, tax-sale);
dossier-2e/dossier-work/h-histval/source_manifest_histval.csv (HISTVAL);
dossier-2e/dossier-work/i-appeals/source_manifest_appeals.csv (BOR + Assessor);
Seat A/B handoff blocks in a-census/close-a.md and b-crossmatch/close-b.md.
Two inputs have NO manifest entry — their shas are pinned HERE and verified at
first action: R6 = verified/stage-5/R6-assessed-values.csv sha
75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48;
parcel universe = tables/w44_parcels_stage8.csv sha
24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3.
Re-verify all at first action; a mismatch STOPs the charge.

## PRIMARY OBJECTIVE

Produce the ownership-and-reduction analysis over the full frozen inventory:
(a) ownership clusters built by exact mailing-address and exact name mechanisms
from the all-years owner data; (b) the per-parcel appeal-reduction history
1999-2026 assembled from HISTVAL + R6 (mailed vs certified vs board, dollars
and percent, per stage); (c) appeal-decision facts joined per parcel from the
BOR/Assessor captures (including practitioner names as filed); (d)
assessment-to-sales ratios 2022-2026; (e) classification shifts; and (f) the
facts-only ownership-and-reduction appendix keyed to the donor dossier's
entity sections. Every output number traces to a frozen input row; every
cluster/connection carries its mechanism label. Analysis that cannot cite its
inputs fails this charge.

## SECONDARY GOALS (dependency order)

- G0 INVENTORY VERIFICATION: first action — reproduce the shas of every frozen
  input (from the manifests named above) and print the verification table.
  STOP on any mismatch.
- G1 OWNER-YEAR NORMALIZATION: assemble one owner-year table from SLICE-B (all
  captured years, pin10+year+owner_name+mail_name) and from HISTVAL/tnes where
  they carry owner-class columns (record what each source actually carries —
  HISTVAL may NOT  carry owner names; if it does not, say so and exclude it
  from clustering; owner names come from SLICE-B only). De-duplicate on
  (pin10, year, owner_name) per the KEY-DERIVATION/GRAIN RULE above; declare
  the duplicate policy.
- G2 OWNERSHIP CLUSTERS (A1): cluster parcels by EXACT mail_address_name
  string (the mailing key we hold) AND by exact owner_address_name; a cluster
  is a set of distinct owner strings sharing one exact mailing name, or one
  owner string spanning multiple PINs. Every cluster labeled: CLUSTER-BY-MAIL
  or CLUSTER-BY-NAME, member strings, PIN count, assessed total (latest year),
  member PINs. NO address-street clustering (not held); NO fuzzy matching.
  Flag the known false-positive classes (street-name-derived owner strings,
  e.g. "<N> W SURF LLC") as EXCLUDED-STREET-ARTIFACT with the rule you applied.
- G3 REDUCTION HISTORY (A4): per pin10-year 1999-2026 (computed per pin14 and
  summed per pin10-year per the GRAIN RULE): mailed, certified,
  board (from HISTVAL for 1999-2021, R6 for 2022-2026 — reconcile the overlap
  years if any; if HISTVAL and R6 disagree on an overlap year, record BOTH
  values, never average), reduction dollars and % at each stage, per year.
  Aggregate per owner string and per cluster: count of reduction events,
  total dollars reduced, largest single reduction. Output:
  appeal_reductions.csv (pin10, year, stage, values, deltas) +
  reduction_by_owner.csv + reduction_by_cluster.csv.
- G4 APPEAL-DECISION FACTS (A2/A7): join BOR decisions to pin10 (native key;
  2010-2025) and Assessor appeals to pin10 (dash-stripped; 1999-2004,
  2021-2026): appeal counts per parcel, outcomes as recorded (no
  characterization), practitioner names AS FILED verbatim, fill rates as
  captured. Output: appeal_decisions.csv (parcel-year-decision rows) —
  practitioner names ride on their decision rows, never as standalone
  owner attributions.
- G5 RATIOS (A5): for 2022-2026 sales: sale_price vs same-year mailed/certified/
  board value per pin10 (SLICE-A year strings are mixed int/float forms —
  normalize to a single integer year form and print the rule; sales whose year
  form cannot be normalized are counted, not dropped); ratio distribution
  printed; per-owner and per-cluster ratio summaries. Output: sale_ratios.csv.
  (1999-2021 sales have no assessment counterpart on disk — declared, not
  computed.)
- G6 CLASS SHIFTS (A6): pin10s whose class changed within 2022-2026 (R6 class
  column), each shift listed with years and classes. TAX-RELEVANCE RULE
  (redefined per judge round — no semantic field exists on disk): a shift is
  marked tax-relevant IFF the assessed value moved in the direction the class
  change predicts (measured from the same pin10's R6 values around the shift
  year); the reference table tables/class_translation.csv (sha
  5632f8893e36d6df72ae92abbd3e1dd667f8929254c3e24d15a257bf0aa7daba, code ->
  plain-English bucket, Stage 8b hashed doc) supplies the class names. Output:
  class_shifts.csv.
- G7 APPENDIX (A8): ownership-reduction-appendix.md — facts-only: cluster
  summaries, per-cluster reduction/ratio/class-shift tables, and the overlap
  section with the donor roster (ALL 95 roster entities treated uniformly —
  AMENDMENT 2026-11-24, principal directive: no entity is named or prioritized
  by virtue of the principal's attention; Peak/BJB appear only as ordinary
  matches; exact roster-string or cluster-member matches only; a cluster
  containing a donor entity's owner string is a FACT of co-mailing, labeled as
  such). Plus close-report-d.md with this schema: (1) per-goal DONE/NOT-DONE with artifact
  paths; (2) declared gaps with named blockers; (3) AMBIGUITIES (both readings
  + reading taken); (4) HANDOFF block — every output path + sha256 + row
  counts. No cost figures from the seat.

## RULING CONTEXT (do not reopen)

- Facts-only: the following fixed-string grep list applies to every
  deliverable, ZERO hits required (the inline list, per the campaign standard):
  [gentrif, corrupt, pay-to-play, kickback, upscale, displac, speculat,
  patronage, shady, scheme, "tied to", "linked to", "bought the alderman",
  capture]. Reductions, ratios and clusters are numbers with mechanisms; no
  characterization of any person, firm, or government body — including the
  Assessor and BOR.
- Exact matching only; every connection labeled by mechanism.
- Seat writes ONLY inside
  /home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/.
  Never git write; never rm/delete; no cleanup; no cost figures.
- Analysis on private data about identifiable persons stays at the
  aggregation level of this charge (per-parcel and per-cluster tables of
  public-record facts); no profiling beyond what the tables state.

## ACCEPTANCE (each with falsifier)

- A0 G0 verification table printed for every frozen input. FALSIFIER: an input
  skipped, or a mismatch proceeded past.
- A1 owner-year table exists; its pin10 coverage and duplicate policy are
  printed; HISTVAL owner-name presence/absence is stated with evidence.
  FALSIFIER: a clustering that used a source without owner names; an
  undeclared duplicate collapse.
- A2 clusters: every cluster carries its mechanism label; zero street-artifact
  false positives in the output (the "<N> <street name> LLC" rule applied and
  its exclusions counted). FALSIFIER: an unlabeled cluster; a cluster whose
  member strings share no exact key; a street-artifact owner string in a
  cluster.
- A3 reduction table covers every pin10-year present in HISTVAL+R6 (union),
  with per-year per-stage values; overlap-year conflicts (if any) recorded
  with BOTH values. FALSIFIER: a pin10-year dropped silently; an averaged
  conflict; a reduction computed against a missing baseline.
- A4 appeal-decision rows carry practitioner names verbatim from the capture
  (spot-check 5 decisions: names byte-equal to the capture rows). FALSIFIER:
  any spot-check name differing from the capture; a practitioner name
  attributed to an owner without its decision row.
- A5 ratios: computed only for sales with a same-year assessment; the count
  of excluded sales (no counterpart) is printed. FALSIFIER: a ratio with no
  same-year assessment; an unprinted exclusion count.
- A6 class shifts each cite the R6 rows they derive from. FALSIFIER: a shift
  with no row citation.
- A7 appendix: every number traces to an output CSV row (spot-check 5 facts);
  dossier-entity overlaps labeled by mechanism; facts-only grep 0 hits.
  FALSIFIER: an untraceable number; an overlap claimed without a mechanism
  label; any grep hit; a roster entity named or prioritized by the principal's
  attention rather than by an exact match (per AMENDMENT 2026-11-24).
- A8 close report: per-goal status, declared gaps, AMBIGUITIES, HANDOFF block
  (all output paths + shas + row counts). FALSIFIER: an EMPTY slot carrying a
  value.

## NON-GOALS

- No new retrieval (everything is frozen; if an input is missing, STOP).
- No messaging, framing, or recommendation. No characterization of any actor.
- No CRS queries (Phase B's tier covered verification; this charge is local).
- No writes outside d-ownership/. No git operations.

## DEFECT LEDGER

- D1: HISTVAL may not carry owner names (its schema is assessment-stage
  values); G1 forces the explicit statement — clustering runs on SLICE-B
  names only.
- D2: owner strings are truncated to 20 chars by the assessor; distinct
  strings may be fragments of one real owner — the exact-match rule stands;
  fragmentation is a declared limitation.
- D3: HISTVAL/R6 schema differences (column names, basis) are reconciled by
  RECORDING both, never by silent normalization.
- D4: practitioner names in the BOR capture include pro-se appellants
  (appellant == owner of record in many rows); decision rows are reported as
  filed — no attorney-vs-owner distinction beyond what the fields state.
- D5: compute load: BOR capture is 88MB; use ~/miniconda/bin/python with
  chunked reads; intermediate outputs land in the workspace as they are
  produced.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe 5,137 distinct (5,230 rows, 93 dup rows / 49 dup PINs).
- HISTVAL coverage: 1999-2021 all captured (per census_histval.md); R6
  2022-2026, 5,097 pin10s. Union window for reductions: 1999-2026.
- BOR capture 120,697 rows 2010-2025; Assessor capture 42,070 rows.
- Re-derive each at first action; report any difference; never tune to match.
