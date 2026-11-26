---
charge_id: CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-25: "All five lanes approved" for the
  service-then-give pattern sweep. STAGED — NOT DISPATCHED; this staging
  report is not a launch.
addressee seats: TWO-seat sequential pipeline, BOTH on cmd (Command Code CLI)
  model tencent/hy4-flash, GOAT billing plan (api.commandcode.ai auth.json —
  billing-route verification receipt REQUIRED at gate; see LANE AND BILLING).
  Seat A = capture leg; Seat B = analysis leg (fires only after A gates).
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/servicetogive/

## PRIMARY OBJECTIVE
Find every instance in the captured record of the SERVICE-THEN-GIVE pattern:
a recipient of city service or official attention (permits, zoning, TIF,
licenses) who subsequently donated to Friends of Bennett Lawson (committee
38699) — as a measured donor×service crosswalk with date-ordering tests,
out-of-ward flags, a corporate-donor lane, and an other-committee baseline
contrast. Framing (principal-set): strategy-of-servicing-the-business-
community hypothesis; facts only, no illegality language, no causal language
beyond 'donation follows service'.

## LANE AND BILLING (verify BEFORE any spend; gate receipt required)
- Lane: `cmd -p --yolo --tools-all` (Command Code CLI), model id
  `tencent/hy4-flash` (resolved against cmd's LIVE roster 2026-11-25;
  smoke-tested SMOKE-OK same lane, same id).
- Billing: cmd seats bill the GOAT plan via cmd's own auth.json key against
  api.commandcode.ai — NOT Nous, NOT OpenRouter, NOT Xiaomi. The seat brief
  must include this sentence verbatim; the gate must record the lane line
  from the launch command + the session ledger path as the cost source
  (usage.costUsd). FALSIFIER: any dispatch whose auth surface or roster
  differs from the cmd lane (e.g. an openrouter/… or hermes-profile id) —
  check `cmd --list-models` output and the launch log header before
  accepting.

## FROZEN INPUTS (verify sha FIRST ACTION; mismatch = STOP, NOT-DONE)
- 5955412374e0f334 attribution/captures/isbe-filing-index.csv (365 filings
  enumerated 1990-2026; count-then-build base)
- a9c25d20e5f86572 attribution/captures/isbe-source-manifest.csv
- 2cf8030f978cffef attribution/captures/isbe-d2-38699-contributors.csv (187
  rows, Q2+Q3 2026 only)
- 554c8289ea13ba2d attribution/captures/e5-permits-ward44.csv (18,336 rows;
  contact slots 1-2 captured — the 15-slot city-wide sweep precedent lives
  in targeted-clark/permits-contacts.csv)
- fb1d50a53afab9a2 attribution/captures/e3-business-licenses-ward44.csv
- d0f5168c01b54e0d attribution/captures/e6-redev-agreements.csv
- b65c7cefd6f0b06e attribution/captures/e7-matters-filed.csv
- f9eb2e513bfcf27a attribution/captures/e7-matters-sponsored.csv
- eb4a1f0083c82996 tables/crosswalk_legacy_to_2023.csv
- 24775f4d6f53cf45 tables/w44_parcels_stage8.csv (in/out-of-ward placement)
- 82c1808ccd6999de attribution/captures/geocache-cluster-addresses.csv
- D2 text corpus (21 files): shas pinned in isbe-source-manifest.csv +
  dossier-2e/slices/source_manifest.csv — verify each at A0.
> Re-derive every figure at disk; report differences; do not tune to match.

## MEASURED BASELINE (orchestrator probe, 2026-11-25, at disk — re-derive)
- Captured D2 receipt text corpus: 21 files, 765,978 chars. Filing index:
  365 filings. So donor-recall is currently window-limited; the capture leg
  exists to fix exactly this.
- Individual donor name lines (distinct): 241. Corporate-entity donor lines:
  23 (incl. Blue Raven Campaigns LLC, Barrett Homes LLC, Victorian
  Independent Properties LLC, Lincoln Ashland & Belmont LLC, Southport
  Operating LLC).
- Donor↔permit-contact exact-normalized matches: 9 — POSITIVE CONTROL:
  MANGAN JOHN + MANGAN ROBERT (case #1, gated at
  attribution/analysis/targeted-clark/); new leads: DUFRESNE JEAN, GOLD
  BRAD, LOUKAS GEORGE, MCCOY GARY, MCLINDEN JOHN, MILLER PATRICK, RAFFETY
  MICHAEL. The analysis leg MUST reproduce the Mangan pair with its own
  parse before any new lead is trusted (positive control), and MUST
  reproduce the 241/23/9 census within its own parse rules or report the
  difference with the parse-shape explanation (a stricter/looser name-line
  regex is a DEFINITION difference, not drift — report both counts).

## SEAT A — CAPTURE LEG (hy4-flash, cmd GOAT, cap 150 turns)
- Retrieve the D2 receipt schedules for committee 38699 filings NOT already
  captured, per the filing index (count-then-build: census retrievable
  filings first; OUTSIDE-WINDOW/on-paper entries declared, never counted as
  retrievable).
- Extraction pattern per the existing corpus: pdf_saved/link_text per index
  row; save raw under attribution/captures/isbe-d2-receipts-v2/; extract
  text; chunk log BEFORE each capture (E1/E13 precedent); two-source count
  where the surface allows.
- Data-quality walls: pre-2000 rows, on-paper filings, image-only PDFs —
  each class COUNTED and DECLARED, never dropped silently. Cadence stops:
  on rate-limit refusal, stop and declare partial with the chunk log —
  no retry storms.
- Outputs: raw files + receipts-v2-close.md (filing census: captured /
  on-paper / failed-with-trail / outside-window) + manifest rows.
- ACCEPTANCE: [ ] filing census sums to 365 exactly across the four classes
  (falsifier: any orphan filing id); [ ] every captured file sha-pinned in
  the manifest (falsifier: any unlisted file); [ ] no non-38699 committee
  rows fetched (falsifier: any foreign committee id in the manifest);
  [ ] chunk log complete before-first-capture through last (falsifier: any
  capture without a pre-log row).

## SEAT B — ANALYSIS LEG (hy4-flash, cmd GOAT, cap 80 turns; fires after A gates)
- Build the crosswalk under analysis/servicetogive/:
  1. Donor universe: ALL captured receipt texts (21 + Seat A yield), parse
     rule PINNED in the charge-close (name-line shape, variants carried
     separately per RECIPIENT-LAWSON precedent); entity donors as lane 2.
  2. Service universes: e5 contacts (slots 1-2 in the ward file; the
     15-slot city-wide sweep for the nine matched names only — bounded),
     e3 license names, e6 developers, e7 sponsors/applicants.
  3. Exact-normalized matching ONLY (no fuzzy, no nickname folding);
     surname-only hits labeled SURNAME-LEVEL-UNRESOLVED, never merged.
  4. Date-ordering test per hit: earliest service date vs each donation
     date; outcome vocabulary DONATION-FOLLOWS-SERVICE / DONATION-PRECEDES-
     SERVICE / NO-DATE-ORDERING-POSSIBLE / INDETERMINATE.
  5. Out-of-ward flag per hit (parcels crosswalk placement of the service
     event vs ward 44).
  6. Baseline contrast: same matched donors searched in captured receipt
     corpora of OTHER committees held on disk (e.g. 18,257) —
     LAWSON-SPECIFIC / NOT-LAWSON-SPECIFIC / INSUFFICIENT-COVERAGE per hit.
     PRINCIPAL RULING 2026-11-26: the other-committee contrast is OUT OF
     SCOPE as a decision input — the principal does not care whether donors
     give to other aldermen. The column is retained only as recorded
     coverage status (it may remain INSUFFICIENT-COVERAGE permanently).
     The decision question is TEMPORAL: the donor's giving timeline
     relative to their own service events, carried in
     CHARGE-ATTR-GIVING-TIMELINE-v1.
- POSITIVE CONTROL FIRST: reproduce Mangan pair + the 2022/2026 donation
  sequence; if the control fails, STOP and report, no new-lead output.
- Output: servicetogive-crosswalk.csv (one row per donor×service hit with
  all of: name variants, service dataset+row ref, service date, service
  address, in/out-of-ward, donation rows+dates+amounts, outcome class,
  baseline class) + close-report with the census + the pinned parse rule.
- ACCEPTANCE: [ ] Mangan control reproduces (falsifier: control mismatch
  without a reported parse-rule difference); [ ] every crosswalk row traces
  to a service row ref AND a donation row ref (falsifier: any row with a
  missing ref — hits with only one leg are listed separately as
  ONE-LEAD-ONLY, never silently dropped); [ ] baseline contrast present for
  every lead (falsifier: any lead without a baseline class);
  [ ] determinism byte-identical re-runs conjoined with the census
  (falsifier: sha drift or census change between runs); [ ] facts-only scan
  clean (no illegality/causal language; falsifier: any hit on the charge's
  stems — describe stems, do not quote them).

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1. METERING: every checkpoint line logs `T1 turns=<n>/<cap> proj=<peak>` where
   proj = turns_used/turns_elapsed extrapolated; projection > cap forces
   write-first completion (append remaining sections, close, stop) — no
   silent breach, no mid-air scope expansion.
2. READ-ORDERING: read index/manifest artifacts FIRST
   (wave-manifest.csv, register-index.csv, source manifests, close-report
   headers); NEVER load a raw corpus where the index answers the question —
   register.csv (1,037MB, disk-only) is grep/row-ref access only, never a
   full read. Never re-read a file the seat has already read this run.
3. BATCHING: batch shell commands (one call, multiple greps/passes); never
   spend a turn on a single wc/sha that could ride an existing batch.
4. WRITE-FIRST: deliverable skeleton written first action, sections appended
   as completed, completion marker last — a cap death then leaves salvage.
5. TIERING: assigned seat model is the cheapest tier that can carry the leg
   (flash tiers for capture/analysis); advisory/judge passes route to the
   Nous FREE lane only with principal approval; routers barred from
   attribution-gated seats.
6. COST ACCOUNTING: sessions PERSISTED (no --no-session) on every metered
   seat; `usage.costUsd` from the session ledger recorded in the close and
   ledger.md — estimated cost is an authoring defect.
7. CONTINUATION OVER RE-DISPATCH: a cap death with artifacts at disk gets a
   micro-continuation scoped to the missing sections only — never a full
   re-run, never a re-submission of data already fetched.
## NON-GOALS
No bulk county captures (T13 lane stays separate); no CRS; no OpenCorporates;
no outreach/messaging; no editorial memo (orchestrator/principal lane); no
inference beyond the outcome vocabulary; the nine leads are CANDIDATES until
each carries service+donation refs and dates.

## DEFECT LEDGER
1. Name-line parse shape differs across filing eras (1990s on-paper vs
   modern) — the parse rule is pinned and its census diff vs the baseline is
   reported as DEFINITION difference, never reconciled by tuning.
2. Common surnames (MILLER, GOLD) have high false-match risk — a
   surname-only match NEVER joins first names silently; each candidate's
   first-name/initial agreement is a separate column, mismatch = labeled
   SURNAME-LEVEL-UNRESOLVED.
3. Donation coverage gaps (image-only PDFs, on-paper filings) bias toward
   the modern era — the close must state the era census so 'no other
   examples' is never claimed from windows that were never searched.
4. The 15-slot permit-contact sweep is bounded to the nine matched names
   only (cost discipline); a full-sweep variant is a named deferral.
5. One-lead-only hits (donor matched but no donation date, or vice versa)
   are first-class output rows with their own class, not noise.
