# CHARGE-ATTR-CAP-LOB-CLIENTS-v1 — Chicago lobbyist-clients registry (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Discovery basis (pinned)
- Dataset `g8p5-y4m5` @ data.cityofchicago.org — verified in the skill
  record and previously probed in the dossier targeted-clark resolution
  (commit 96ca3d4: 10 rows retained for CLARK APARTMENTS LLC, sha
  4ab44bf5dc676de8). This charge is the FULL-UNIVERSE capture.
- Absorption note (principal-approved item 3): the "E2 period/candidate-side
  expansion" suggestion is CLOSED-BY-ABSORPTION here — this capture IS the
  employer/operator bridge to E2's gifts; no separate join charge is staged.

## CITED-SCOUT-FACTS — cite, don't re-probe
- Host: data.cityofchicago.org (Socrata; same portal conventions as E2/E3/E5,
  all gated PASS today). Registrations read '<ENTITY> C/O <INDIVIDUAL NAMES>'
  — official City filings naming who the client LLC operates through.
- NO prior full-universe count exists (the prior capture was a targeted
  10-row slice). This charge therefore uses COUNT-THEN-CAPTURE (E3/E5
  precedent): the seat's first data action is `$select=count(*)`, recorded
  as EXPECTED-COUNT; pagination must reproduce it exactly; the gate re-runs
  the count query independently. Magnitude guard: 0 < EXPECTED-COUNT <=
  1,000,000 (a registry of this class; a count outside the band including 0
  is STOP-and-report).

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Target file: `attribution/captures/lob-clients-full.csv`.
2. Endpoint: `https://data.cityofchicago.org/resource/g8p5-y4m5.csv`.
3. FIRST DATA ACTION: `$select=count(*)` → record EXPECTED-COUNT in
   lob-clients-close.md with the query URL. Magnitude guard per above.
4. FULL capture: template
   `$select=*&$order=:id&$limit=50000&$offset={offset}` — full-field capture
   (no select narrowing: the client/officer name columns are the payload and
   this dataset is small). Paginate until short page. If the count projects
   past 500,000 rows, SIZE-GATE-STOP at a page boundary and report.
5. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; third
   failure = STOP-and-report.
6. No joining, no filtering, no interpretation, no deduplication.

## First action (A0 baseline)
Close file records git HEAD (full sha) + full `git status --short` FIRST.

## Checkpoint blocks (after every page)
Pages done, cumulative rows, HTTP statuses, retries, line count, plus T1
lines (`usage-turns:`, `usage-estimate:`) and the burn-rate CAP-BREACH-STOP
rule.

## Census
- sha256 of the target file; total rows == EXPECTED-COUNT (delta verbatim).
- Header verbatim (full field list — this is the record of the schema).
- Distinct client/entity-name values count (informational); rows carrying a
  'C/O' pattern in any field (count only).
- Empty-field census per column.
- Page sum == total.
- Source manifest row appended to `attribution/captures/lob-clients-source-manifest.csv`
  (schema as `dossier-2e/slices/source_manifest.csv`): row id LOB-CLIENTS-CAP,
  DONOR, g8p5-y4m5, endpoint, final query template, fields (verbatim list),
  pages, captured_at, file, sha256, row_count.

## Acceptance (verdict vocabulary)
CAPTURE-CLEAN | ROW-DELTA-STOP | CHUNK-FAILED-STOP | SIZE-GATE-STOP |
DECLARED-GAP | CAP-BREACH-STOP — same semantics as the E5 charge (count ==
recorded EXPECTED-COUNT exactly; header byte-match; page sum == total;
two-source at the gate).

## SHARED RULES (verbatim)
Write-first cadence after every page; batch shell per turn; no exploration
beyond named files/endpoints; do not tidy anything outside
attribution/captures/ (except the source-manifest append); no git commits;
no deletions; stream, don't load whole; off-manifest findings REPORTED,
never acted on; checkpoints are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 20.
