# JUDGE VERDICT — CHARGE-ATTR-CAP-E15-VIOLATIONS-v1

Independent pre-dispatch judge. Disk-only; NO network used. Max 5 fact
spot-verifies (ledger below). Lenses written incrementally as completed.
Charge under review: `attribution/captures/CHARGE-ATTR-CAP-E15-VIOLATIONS-v1.md`
(capture of Buildings ordinance violations, `6br9-quuz`, ward 44, all-time,
against LOCKED scout source `close-scout-VIOL.md` / gate 70c61e1 /
`manifest-candidates-VIOL.md` §4 RETR-1).

## Spot-verify ledger (≤5)

1. `attribution/scout/close-scout-VIOL.md` — READ. MATCHES charge claims:
   6br9-quuz ward-44 = 8,713 all-time (gate live re-query 2026-11-25), 102 in
   24 months, native numeric `ward`, Buildings-issuing 100% of ward-44 rows,
   2000→2026 depth, REJECTED list exactly {kc9i-wq85, crg5-4zyp, ujwc-724r,
   awqx-tuwv, ezdy-f2qs, 6mkv}, RETR-1 LOCKED, 22u3-xenr UNLOCKED pending
   polygon-join scope (orchestrator-owned).
2. `attribution/scout/manifest-candidates-VIOL.md` §4 RETR-1 — READ. MATCHES:
   endpoint `https://data.cityofchicago.org/resource/6br9-quuz.csv`, filter
   `$where=ward=44` (issuing_department measured redundant), expected 8,713
   all-time, 16-col sketch text labeled "17 columns" in close file — the
   locked select enumerates exactly 17 fields (see L1 finding).
3. `dossier-2e/slices/source_manifest.csv` — READ (header). EXISTS; schema the
   charge cites for the manifest append resolves: `slice_id,scope,dataset_id,
   endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count`.
4. `attribution/captures/e13e14-close.md` — READ (head). Sibling family
   convention confirmed (A0-first with full HEAD sha + git status, precondition
   shas); E13E14 CAPTURE-CLEAN verdict recorded in gate commit 4299e98.
5. `git log --oneline -1 70c61e1` — RUN (local). Gate commit EXISTS; message
   matches charge claims verbatim (8,713 all-time / 102 24mo, RETR-1 LOCKED,
   22u3-xenr UNLOCKED pending polygon-join scope, 6 rejected with evidence).
   Bonus disjointness check: `git status --short` on the three e15 output
   paths returns empty — outputs do not yet exist, no collisions.

Lenses follow.

## L1 — Executability: PASS WITH AMENDMENT A1

- Turn cap 15 is adequate for a single ≤20k-row capture with census. The step
  budget at mandated batching: A0 (1) + format probe (1) + E_t count (1) +
  capture/paginate (1) + write-first CSV/close (1–2) + census (2) + manifest
  append (1) + final write (1) ≈ 9–11 turns, leaving headroom for the bounded
  retry ladder (15s/60s, third failure STOP).
- Single-capture no-chunk at 8,713 rows is sound. With `$limit=50000`, one page
  of 8,713 rows IS the short page — pagination terminates after one request.
  SIZE-GATE at >20,000 gives >2.3× headroom over the scout prior; drift math
  (~335 rows/yr all-time average, 102/24mo recent rate) makes a >20k trip
  unreachable within this capture. Census load is trivial for one file. Sibling
  E1 chunked (larger universe) and E13E14 chunked (28 year snapshots) for scale
  reasons E15 does not have — the no-chunk decision matches the size class.
- Format probe is properly bounded: `$limit=1` quoted verbatim, scout shape row
  as reference, column drift = FORMAT-MISMATCH-STOP.
- E_t is self-measured with the SAME filter as the capture (`$where=ward=44`),
  so the acceptance comparison is like-for-like; distinct-`id` + page-sum +
  sha256 give machine-checkable closure; census date min/max cross-checks the
  measured depth 2000-04-11..2026-09-15.
- Schema citation resolves (spot-verify 3); deliverable paths are explicit.
- DEFECT (A1 — column-count contradiction): Discovery basis says "17 select
  columns per the locked sketch", and step 4 opens with "$select= the 17 locked
  columns" — but the step-4 first list is NOT the locked 17 (it swaps
  violation_description/respondents/latitude/longitude for four street
  components, then re-adds the four) and closes "= 21 columns total". The
  locked RETR-1 sketch enumerates exactly 17 fields; the charge executes 21 =
  locked 17 + street_number, street_direction, street_name, street_type. The
  enumerated list is explicit and machine-checkable, so the charge stays
  executable, but a verbatim-executing seat meets two contradictory counts and
  the four added native columns are an UNFLAGGED expansion of a LOCKED select
  under a cite-don't-re-decide header. Risk is bounded: a non-native column in
  `$select` 400s and lands in the retry-ladder STOP. **AMENDMENT A1 (one
  line, both places):** state "21 columns = the locked 17 + 4 native
  address-component fields (street_number, street_direction, street_name,
  street_type) — flagged addition to the LOCKED sketch" (or drop the four to
  stay strictly locked; recommend keep+flag, they are native, inference-free,
  and serve the parcel-join lane).

## L2 — Acceptance integrity: PASS WITH AMENDMENT A2

- The operative gate — paginated rows == E_t exactly, ROW-DELTA-STOP otherwise
  with both figures verbatim — is two-sided: over-delivery AND under-delivery
  relative to E_t both stop. Ungameable in the anticipated direction: upward
  drift vs the scout prior is explicitly EXPECTED (daily cadence), so no false
  STOP, and acceptance is pinned to E_t, not to the prior.
- Cross-checks make silent loss detectable: scout prior 8,713 (2026-11-25)
  recorded verbatim as the prior (a self-declared E_t is visibly
  cross-checkable), page sum vs row count, distinct `id`, sha256, date
  min/max vs measured depth, short-page termination rule.
- GAP (A2): the charge declares upward drift EXPECTED but is silent on DOWNWARD
  drift vs the prior. E_t < 8,713 is not cadence drift — it signals upstream
  revision/deletion. The rows==E_t gate still holds in that case, so this does
  not break integrity, but the prior comparison should be declared
  one-directional-safe. **AMENDMENT A2 (one line):** "E_t below the scout
  prior 8,713 is NOT expected drift — record both figures verbatim and REPORT
  as a revision signal; do not silently accept."

## L3 — Attribution / data safety: PASS

- The `respondents` column contains PERSON NAMES. The charge keeps the capture
  raw verbatim: step 6 is "No joining, no filtering beyond `ward=44`, no
  interpretation", the acceptance vocabulary contains no inference step, and
  the census is mechanical (sha256, row/page/distinct counts, per-column
  empty-field counts, date bounds, raw value counts for case_disposition and
  violation_code only). No owner/donor inference, no enrichment, no
  cross-referencing against the donor/owner lanes (E1 mailing, LOB clients
  remain separate charges). The facts-only wall is respected.
- The data is public-record (City of Chicago open data portal); verbatim
  capture of named respondents without characterization is the established
  family methodology and the correct safety posture here.

## L4 — Boundary: PASS

- `case_disposition` + `violation_code` value censuses are explicitly bounded
  to "raw counts only" — never characterized, classified, or interpreted.
- `violation_description` and `respondents` are captured verbatim but are NOT
  value-censused — the boundary between mechanical census and characterization
  is correctly drawn exactly where free text and person names begin.
- Empty-field census is per-column mechanical; no interpretive step exists
  anywhere in the capture spec, deliverables, or acceptance.

## L5 — Coordination: PASS

- Disjoint outputs: `e15-ordinance-violations-ward44.csv`, `e15-close.md`,
  `e15-source-manifest.csv` do not exist in `attribution/captures/`
  (directory listing + git status both confirm); per-capture manifest naming
  matches the sibling family (e1-, e2-, e3-, e5-, e6e7-, e11-, e13e14-, …).
- GOAT-billed cmd lane, session persisted (`--no-session` prohibited), turn
  cap 15 — matches family convention; write-first checkpoints after the
  download and again after the census; checkpoints are the resume surface.
- Charge body begins with `# CHARGE-ATTR-CAP-E15-VIOLATIONS-v1` — non-`---`
  first byte confirmed on disk.
- No git commits, no deletions, off-manifest findings REPORTED never acted on.
- Scope fences prevent lane collision: "DO NOT probe other datasets";
  22u3-xenr stays UNLOCKED (polygon-join scope is orchestrator-owned, out of
  this charge); the scout REJECTED list is settled and not re-probed.
- Observation (non-blocking): the SHARED RULES exception "(except the
  source-manifest append)" is technically vacuous since the named append
  target `attribution/captures/e15-source-manifest.csv` sits inside the
  allowed directory. If the wave convention also wants the E15-VIOL row in the
  shared `dossier-2e/slices/source_manifest.csv`, that is orchestrator
  bookkeeping outside this charge's write fence — correctly not delegated to
  the seat.

## VERDICT

Both lenses that found defects (L1, L2) are one-line amendments; neither
blocks staging, and every other lens passes clean. The charge is executable
verbatim as written; the amendments remove a self-contradiction a seat would
otherwise have to resolve unilaterally and close the one prose gap in the
prior-comparison rule.

AMENDMENTS REQUIRED BEFORE DISPATCH: A1 (reconcile 17-vs-21 column wording;
flag the 4 added native address-component columns explicitly), A2 (declare
downward E_t drift vs the scout prior a REPORT-level revision signal).

DISPATCH-READY-WITH-AMENDMENTS
