# JUDGE VERDICT (CONTINUATION) — CHARGE-ATTR-CAP-E1-MAILING-v2 (fold verification)

Judge: independent continuation seat. This file is the ONLY artifact written.
Artifact under review: attribution/captures/CHARGE-ATTR-CAP-E1-MAILING-v2.md
(153 lines, read in full).
Charge sha256 measured on disk: 201c08ed9fa9684d105a7b3a8fa30c683687a4290a48726ea2e0fa2fb3c6ed48
— MATCHES the continuation mandate pin exactly.
Supersedes v1 (sha 36070068367c540ae70eda133e69c8510c49fd36b05ed999b0fd7b3ab9b8aaff),
whose verdict was DISPATCH-READY-WITH-AMENDMENTS (attribution/reviews/judge-verdict-cap-e1.md).
Mandate: fold verification of A-PIN10, A-ORDER, A-CWD, A-PREFIX-WORDING + principal
amendment T1.
Scope discipline: fold verification only; NO new disk measurement beyond the 5-spot-verify
budget of my OWN prior findings (2 of 5 used, declared below); NO seat launched; no network
probe; no git write; no deletion; no charge/dispatch/manifest/capture artifact touched.
Verdict vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-DISPATCH-READY.
Repo state at review time: STAGED (v2 registered by commit 56550da); none of the four E1
output files exist yet, so the folded acceptance/census clauses are judged as SPECIFIED.

## FOLD STATUS (one line per amendment)

- A-PIN10: FOLDED-VERIFIED — §Census (L108-113) states expected distinct pin10 = **5,133** ("the count the charge's own precedent yields"), prints the universe's 5,137 alongside, and records the 4 known-absent pin10 by value (1420999001, 1421999001, 1428999001, 1429999001); §Acceptance CAPTURE-CLEAN (L124-127) now reads "distinct pin10 == 5,133 (with the universe's 5,137 printed alongside and the 4 known-absent pin10 recorded)". The v1 internal contradiction (5,137 demanded against a 5,133 row set) is resolved.
- A-ORDER: FOLDED-VERIFIED — §Capture spec step 4 (L56-62) carries the FULL template verbatim in the execution steps: `$where=substring(pin,1,10) IN ({chunk_pins})&$select=<the 11 columns above>&$order=:id&$limit=50000&$offset={offset}`, explicitly flagging `$order=:id` as LOAD-BEARING; and the source-manifest census instruction (L118-121) requires the "final query template (including `$order=:id`)" to be written into e1-source-manifest.csv. Both halves of the amendment land.
- A-CWD: FOLDED-VERIFIED — new "## Working directory (A-CWD)" block (L47-49) binds every action to `/home/greenknight/ward44-model` and declares the paths below repo-relative to that root ("never resolve them elsewhere").
- A-PREFIX-WORDING: FOLDED-VERIFIED — STATUS line (L4) now reads "it begins with a non-`---` text character"; the false "alphanumeric" claim is gone (the actual failure mode, a leading `---` frontmatter block, is what the wording now excludes).
- T1: FOLDED-VERIFIED — "## Mid-run token metering (T1...)" block (L83-96) requires, in the last two lines of every checkpoint append, `usage-turns: <...>` and `usage-estimate: <...>`, and states the burn-rate rule (project (usage so far / chunks done) x remaining chunks; if projection exceeds turn cap 45, STOP at the next chunk boundary with a final block carrying `projected-cap-breach: true`); §Checkpoint blocks (L98-102) restates the two required T1 lines; and §Acceptance (L134-135) adds the token **CAP-BREACH-STOP** to the verdict vocabulary.

All five amendments: FOLDED-VERIFIED. None OPEN.

## SPOT-VERIFIES (disk only; of my own prior findings; 2 of 5 budget used)
- SV1 v2 charge sha256: 201c08ed9fa9684d105a7b3a8fa30c683687a4290a48726ea2e0fa2fb3c6ed48 — MATCHES the continuation mandate pin (sha256sum, disk).
- SV2 A-PIN10 precedent (my v1 SV4, census.md L59): dossier-2e/slices/census.md L20 and L59 both state SLICE-B = 457,565 rows, distinct pin10 = **5,133** (universe 5,137) — the value v2 now expects. Premise of the A-PIN10 fold corroborated at disk.

## FOLD-VERIFICATION NOTES
- The folded A-PIN10 value (5,133), the universe figure (5,137), and the 4 absent pin10 (1420999001, 1421999001, 1428999001, 1429999001) are all present in v2 and consistent with SV2 and with my v1 findings; no re-derivation was performed (SV2 only re-reads the pinned census.md line).
- A-ORDER, A-CWD and A-PREFIX-WORDING are textual folds confirmed by direct read of the corresponding v2 lines; no measurement required or taken.
- T1 is a new mechanical clause; verified present and internally consistent (checkpoint lines ↔ burn-rate rule ↔ CAP-BREACH-STOP token all mutually referenced; turn cap 45 matches the §Cost gate).
- No amendment's required edit is missing, weakened, or contradicted elsewhere in v2. No new defect surfaced in the folded regions.

## Review discipline
Only this file was written. No seat launched; no network probe; no git write; no deletion;
no charge, dispatch, manifest, capture or log artifact modified. Fold verification used the
artifact read plus 2 in-budget spot-verifies of my own prior findings against on-disk files.
No cost figures appear in this verdict.

DISPATCH-READY
