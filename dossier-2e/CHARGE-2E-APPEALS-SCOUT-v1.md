---
charge_id: CHARGE-2E-APPEALS-SCOUT-v1
subject: Scout + retrieval — Assessor appeals-filings dataset for the ward PIN
  universe, WITH the practitioner layer (O2, capture-on-confirm)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directives 2026-11-24 — O2 ruled: scout probe
  AND capture the practitioner layer; run concurrently with CHARGE-2E-HISTVAL-v1
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 90
status: STAGED FOR DISPATCH (concurrent with HISTVAL; disjoint workspaces)
stage: /home/greenknight/ward44-model/dossier-2e/dossier-work/i-appeals
related_plan: /home/greenknight/ward44-model/dossier-2e/PLAN-seatD-ownership.md (A7)
read_only_inputs:
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv

## PRIMARY OBJECTIVE

Scout the Cook County open-data catalog for an Assessor appeals-filings dataset;
if a candidate is CONFIRMED (host-verified, PIN-scopable, schema carrying the
filing facts), capture the ward slice INCLUDING the practitioner layer — the
attorney/practitioner/representative name fields the schema exposes — into
dossier-2e/dossier-work/i-appeals/ as hash-pinned captures with a per-year
census. If no candidate confirms, the close is an honest declared gap with the
probe trail. Either outcome is valid; fabricating neither is the point.

## SECONDARY GOALS (dependency order)

- G0 CATALOG SCOUT (DOMAIN-FILTERED; LIVE-VERIFIED CANDIDATES from the judge
  round of 2026-11-24 — verify at dispatch, then capture):
  CANDIDATE 1: y282-6ig3 "Assessor - Appeals" (judge-verified on the Cook
  domain; includes agent_code + agent_name; aggregate probe showed
  1,601,772 agent_name rows county-wide).
  CANDIDATE 2 (the rich practitioner source): 7pny-nedm "Board of Review
  Appeal Decision History" (judge-verified; fields include appellant +
  appellant_address/city/state/zip, attorneycode, attorney_firstname,
  attorney_lastname, attorney_firmname; aggregate probe showed 5,907,146
  Attorney_LastName rows county-wide).
  BOTH must appear in the scout verdict table with evidence rows (a named
  candidate family skipped without evidence fails A1).
  SCHEMA RULE (BLOCKER-class, judge-measured): practitioner-field PRESENCE
  verdicts come from /api/views/<id>.json metadata ONLY — never from a
  $limit=1 sample row (Socrata omits all-null columns from sample rows; a
  y282-6ig3 row-1 probe showed no agent_name despite 1.6M county-wide
  agent_name rows). Use $limit=1 probes for format/date observations only.
  Verify each candidate's host via /api/views/<id>.json; discard federated
  artifacts (it54-y4c6 / 7qie-z5gv / 6z8x-wfk4 precedent).
- G1 SCOUT VERDICT: for each candidate — dataset id, host, schema (full
  column list FROM /api/views METADATA, with the practitioner field
  checklist explicitly answered: appellant fields Y/N; attorney fields Y/N;
  agent fields Y/N — by field NAME, never by sample-row presence), PIN
  field name/format, year coverage, ward-scopable (Y/N, by what field).
  Written to scout_appeals.md BEFORE any capture.
- G1b SOURCE MANIFEST: i-appeals/source_manifest_appeals.csv — manifest-locked
  BEFORE any substantive capture (same schema as the donor manifest, scope=
  APPEALS); A2 checks THIS artifact.
- G2 CAPTURE (only if G1 confirms a scopable candidate): ward slice by the
  PIN field (pin10 normalization per observed format; chunked <= 500 values;
  retry once at 250), ALL available years, capturing the full field list
  INCLUDING every practitioner/attorney/representative name field the
  metadata lists (captured as SEPARATE verbatim fields — attorney_firstname /
  attorney_lastname / attorney_firmname / attorneycode / appellant /
  appellant_address / agent_name / agent_code are never merged, parsed, or
  normalized into each other). If the dataset is
  ward-scopable only by township or another coarser key, capture the coarse
  slice and record the deviation; if not scopable at all, declare EMPTY with
  the probe evidence.
- G3 CENSUS + INTEGRITY: per capture — sha256, rows, distinct pin10 (or coarse
  key), per-year row counts, duplicate key count, practitioner-field fill
  rates (how many rows carry a practitioner name — a census number, not an
  analysis). Write census_appeals.md.
- G4 CLOSE REPORT: close-report-appeals.md — scout verdict table (every
  candidate probed and its disposition), per-goal status, declared gaps,
  AMBIGUITIES, HANDOFF block (paths + shas + row counts). No cost figures.

## RULING CONTEXT (do not reopen)

- Free public Socrata only; no login; no purchases.
- Practitioner names are captured AS FILED (public record, filed by name on
  appeal forms). The deliverable records them with their filing facts; it
  draws NO inferences about anyone — analysis is Seat D's job under the
  facts-only guardrail.
- Seat writes ONLY inside
  /home/greenknight/ward44-model/dossier-2e/dossier-work/i-appeals/.
  The seat never runs git. Concurrent with HISTVAL (disjoint workspaces;
  courtesy: >= 2s between catalog/endpoint calls).
- No reductions, no clusters, no analysis — pure scout + capture.

## ACCEPTANCE (each with falsifier)

- A1 the scout verdict table covers every probed candidate — INCLUDING both
  named live-verified candidates (y282-6ig3, 7pny-nedm), each with an
  evidence row: host + schema source (metadata, not sample row) + year
  coverage + scopability + practitioner-field verdicts. FALSIFIER: a probed
  candidate absent from the table; a verdict without probe evidence; a
  named family skipped without an evidence row.
- A2 if captured: sha256 reproduced by the orchestrator; pin10 (or declared
  coarse-key) set inside the in-ward universe (subset check printed);
  practitioner fields present in the capture header and named in
  source_manifest_appeals.csv's fields column. FALSIFIER: a sha that does not
  reproduce; an out-of-universe row in a PIN-sliced capture; a practitioner
  field absent from the capture header while claimed.
- A3 if NOT captured: the close declares the gap with the full probe trail
  (every candidate, every probe, every failure) and NOTHING is written beyond
  the scout artifacts + close report. FALSIFIER: a gap declaration with no
  probe trail, or capture files present after a gap close.
- A4 per-year row counts present for every captured year; years present in
  the source but not captured are declared with the reason. FALSIFIER: a
  silent missing year.
- A5 no writes outside i-appeals/. FALSIFIER: any file created or modified
  outside the workspace.

## NON-GOALS

- No analysis of practitioners or owners; no joins to the dossier; no
  characterization. No CRS queries. No git. No context-layer captures.

## DEFECT LEDGER

- D1: federated-catalog trap (campaign lesson) — host verification mandatory
  before any candidate counts.
- D2: appeals datasets may be keyed by PIN, by appeal id, or by township; the
  scout verdict states the actual join key — a non-PIN key is a declared
  deviation, never a forced join.
- D3: practitioner fields may be free-text with variants; captured verbatim,
  census-counted for fill rate, never normalized.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe = 5,137 DISTINCT pin10 values from
  tables/w44_parcels_stage8.csv (5,230 data rows; 93 duplicate rows across
  49 duplicated PINs). Re-derive and print; report any difference.
