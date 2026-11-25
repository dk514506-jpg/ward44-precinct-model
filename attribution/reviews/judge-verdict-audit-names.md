# JUDGE-VERDICT-AUDIT-NAMES — independent pre-dispatch judge for two staged charges (disk-only, no network)

Scope: (1) CHARGE-ATTR-ANA-GRAPH-AUDIT-v1 (read-only second-eyes QA, cap 12);
(2) CHARGE-ATTR-NAMES-REGISTER-v1 (principal-authorized naming module, cap 30).
Method: disk-only; max 5 spot-verifies (used 4: git-gate pins for D2/lob-clients/CRS; disk row-count census; sha spot-check of 5 register inputs; E20 gate 19233d9 log read). Incremental lens writes.

Spot-verifies (disk-only):
- S1: gates 8e85610 (187 D2 rows, 150 distinct donors), 6769c0c (22,467 lob-clients), 5d89203 (105 CRS rows) all present in git log with matching figures. PASS.
- S2: row counts at disk match charge figures: owner_year 407,797 / appeal_reductions 405,582 / practitioner_by_owner 96,901 / e15 8,713 / D2 187 / lob-clients 22,467 / e2 9,315 / crs 105. (Note: lob-clients at disk = 22,467 rows incl. header? counted 22,467 data rows; matches gate. e20-matched-detail 17,175 rows — working file only, not a register input per se; the E20 gate, not the detail file, is the cited bridge.) PASS.
- S3: sha256 of 5 register inputs match author-supplied prefixes: owner_year ba217009…, appeal_reductions 525c5ef3…, practitioner_by_owner 51239c05…, e15 64f52de9…, e2 883f0bc1…. PASS. (Remaining prefixes — donors 8e85610 / lob-clients 6769c0c / crs 5d89203 / E20 19233d9 — verified as gate commits, not file shas; consistent with author framing.)
- S4: E20 gate 19233d9 present: 150 donors 121/25/4/0, exact-string R1-R4, flag-not-filter wall verbatim. PASS.

Register volume census (for the count-then-build guard question):
- Distinct non-blank strings at disk: owner_name 39,209 / practitioner_key 528 / donor_name_verbatim 150 / lob-client name 8,367 / E15 respondents 1,693 / E2 lobbyist first+last combos 515. Upper bound on register.csv rows (one row per name×role×source-row) is dominated by owner_year (407,797 rows) + practitioner (96,901) + appeal events (405,582, if OWNER-role rows) + lob-clients (22,467) + E15 (8,713) + donors (187) + E2-derived lobbyist events (9,315) ≈ ~950k rows worst case. Bounded on disk inputs — no unbounded scrape — but ~1M-row CSV at cap 30 in the GOAT lane is tight-but-plausible for deterministic pandas work; a count-then-build guard is cheap insurance and recommended (see amendments).

## L1 — Executability
- GRAPH-AUDIT (cap 12): read-only recompute over staged-but-unbuilt graph deliverables. Executable as specified; cost drivers are the degree profile + TOTALITY check + ≤6 spot-checks, all bounded. Fires-after-build-gates precondition is stated. No defect.
- NAMES-REGISTER (cap 30): inputs all exist at disk with verified counts/shas. Volume: bounded (~950k worst-case rows) but the charge has NO row-count guard and no per-role build order; a single 30-turn seat writing register.csv + index + close + manifest row in one pass is feasible but fragile (one cap-kill mid-write = partial CSV with no resume surface — cf. the E18 labeled-rescue precedent). AMENDMENT: add a count-then-build guard (emit per-role distinct counts first, then build in role order OWNER→PRACTITIONER→DONOR→LOBCLIENT→RESPONDENT→TRUSTEE with checkpoint appends; resume = next role). Minor.
- L1 finding: both executable; register needs the count-then-build guard amendment.

## L2 — Acceptance integrity
- GRAPH-AUDIT: verdict vocabulary AUDIT-CLEAN | WALL-FAIL-STOP | AUDIT-BREACH-STOP is deterministic; wall scan is grep-level PASS/FAIL with method printed — reproducible. The ≤6 cited-figure spot-check is bounded and verifiable against gated sources. No defect.
- NAMES-REGISTER: REGISTER-CLEAN requires all-rows-citation-backed + disjoint-per-row roles + complete censuses + byte-identical re-run. Determinism is checkable (re-execute script, compare shas). Citation-backed rows verifiable (file+sha+row ref per row). One gap: the charge lists 10 inputs including e20-matched-detail.csv and appeal_reductions.csv and e2-lobbyist-contributions.csv but the SCOPE role classes (OWNER/PRACTITIONER/DONOR/LOBCLIENT/RESPONDENT/TRUSTEE) never explicitly map appeal_reductions→which role (OWNER-event rows? or PRACTITIONER via join?) and e2→LOBBYIST role is absent from the INCLUDED list (E2 lobbyist names are a natural LOBBYIST class, yet only LOBBYIST-CLIENT is listed; RECIPIENT unmentioned). AMENDMENT: pin the input→role mapping explicitly (appeal_reductions emits OWNER-role rows via the owner_year (pin10,year) join; E2 emits LOBBYIST (+RECIPIENT if in scope, else state excluded); e20-matched-detail is citation-only bridge context, not a name source). Without this pin, two seats could build different registers from the same charge. Minor but load-bearing for determinism.
- L2 finding: acceptance tokens sound; input→role mapping must be pinned.

## L3 — Attribution / data safety
- Does the register leak anything not already public in gated records? No — every row is verbatim from a gated public record with file+sha+row citation; no new data, no inference, no cross-source merge beyond existing gates. The register re-presents but does not expand the public estate. PASS.
- E5 exclusion sufficient? Yes — E5 contact/applicant names excluded as W-1 extension with stated rationale (working professionals named incidentally, not record principals). The extension beyond the graph's W-1 is conservative and sound. PASS.
- E15 respondent class confined to court-record context? The charge types RESPONDENT as "public ordinance-court records" and every row carries its docket-row citation; no characterization, no commentary. Confinement is structural (verbatim + citation + role-typed), not merely asserted. PASS, with one note: the close should carry the same no-characterization wall the graph charges carry (E17/E18 exclusion-wall lineage) so downstream readers cannot mistake the respondent ledger for a finding of culpability — the charge's "no characterization, no commentary, no adjectives" wall already covers this; recommend the close restate it adjacent to the respondent census. Informational, folded into the A-role-mapping amendment as a close-requirement line.
- Two-Lawson separation applies verbatim — correctly carried. PASS.
- L3 finding: no safety defect; respondent-context restatement recommended in close.

## L4 — Boundary
- No-characterization: register charge wall ("verbatim-only; no characterization, no commentary, no adjectives") is explicit and matches the graph family's facts-only posture. PASS.
- Prime directive verbatim in every deliverable: required by charge. PASS.
- Same-string-different-role REPORTED-never-resolved: sound — it is the only posture consistent with "name-match-not-identity" (E20) and with refusing non-gated merges. Resolving would BE the barred inference. PASS.
- R-B3 (beneficial-owner/trust-beneficiary inference) barred: correctly scoped; TRUSTEE class confined to "bank trust strings only". PASS.
- GRAPH-AUDIT walls: read-only, no fix/rebuild/tidy, no commits/deletions, respondent/applicant/donor names as counts-only — sound second-eyes posture; WALL-FAIL-STOP (stop, report, change nothing) is the correct fail-closed behavior. PASS.
- L4 finding: no boundary defect.

## L5 — Coordination
- Fires-after-graph-build-gates (audit): stated in STATUS. The graph build itself is STAGED (linkage-graph/ absent at disk — confirmed) so the audit correctly cannot run yet. Sequencing sound. PASS.
- Disjoint trees: audit reads linkage-graph/* + amended charge; register reads gated captures/behavior inputs + E20 bridge. Neither writes the other's tree (audit→linkage-graph-audit/, register→names-register/). No overlap. PASS.
- GOAT lane + session persisted (--no-session prohibited) on both: consistent with wave cost discipline. PASS.
- Session persistence note: verdict files in this wave persist across turns; both charges' checkpoints resume surfaces are specified. PASS.
- L5 finding: no coordination defect.

## Verdicts
- CHARGE-ATTR-ANA-GRAPH-AUDIT-v1: DISPATCH-READY. Read-only second-eyes QA with schema/duplicate/orphan/degree/wall-scan/TOTALITY/spot-check spec complete; fail-closed WALL-FAIL-STOP; cap 12 adequate for bounded recompute; no amendments required. (Fires after the LINKAGE-GRAPH build gates — sequencing unchanged.)
- CHARGE-ATTR-NAMES-REGISTER-v1: DISPATCH-READY-WITH-AMENDMENTS. Two minor amendments: (A) count-then-build guard — per-role distinct counts first, then build in pinned role order with checkpoint appends and next-role resume; (B) pin the input→role mapping — appeal_reductions→OWNER-role rows via owner_year (pin10,year) join, E2→LOBBYIST role (add LOBBYIST to INCLUDED or explicitly exclude with reason; same for RECIPIENT), e20-matched-detail→citation-only bridge context not a name source — plus a close-requirement line restating the no-characterization wall adjacent to the respondent census. No safety or boundary defect; volume bounded (~950k worst case); E5 exclusion and R-B3 bar sound.
