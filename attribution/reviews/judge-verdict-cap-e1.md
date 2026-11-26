# JUDGE VERDICT — CHARGE-ATTR-CAP-E1-MAILING-v1 (pre-dispatch, incremental)

Judge: independent pre-dispatch seat. This file is the ONLY artifact written.
Charge under review: attribution/captures/CHARGE-ATTR-CAP-E1-MAILING-v1.md (114 lines, read in full).
Charge sha256 measured on disk: 36070068367c540ae70eda133e69c8510c49fd36b05ed999b0fd7b3ab9b8aaff — MATCHES the mandate pin exactly.
Mandate: attribution/reviews/judge-prompt-cap-e1.md.
Scope discipline: disk-only verification; NO seat launched; NO network probe; spot-checks capped at 5 (5 used, declared below); no git write; no deletion; no charge/dispatch/manifest/capture artifact touched.
Verdict vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-DISPATCH-READY.
Repo state at review time: STAGED (git HEAD ba1e865); attribution/captures/ holds the charge only — none of the four E1 output files exist yet, so A0 and the acceptance items are judged as SPECIFIED, not executed.

## SPOT-CHECKS (disk only; 5 of 5 budget used)
- SV1 scout manifest A: sha256 = 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca — MATCH; verdict token "E1 MAILING-ADDRESS SUPPLEMENT — PROBED" present (manifest-candidates-A.md L20).
- SV2 universe.json: sha256 = e00805ba6f4ba7ef822d3a1f107732725d1f05d9e29a953c6fac9617d1df58ed — MATCH; contents read exactly: rows 5230, distinct_pin10 5137, duplicate_rows 93, pins_with_multiple_rows 49, chunk_size 500, chunks 11 (sizes 500×10 + 137; total pins 5137).
- SV3 SLICE-B precedent row (dossier-2e/slices/source_manifest.csv L7): dataset 3723-97qp, chunk_count 11, sha 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135, row_count 457565, select list = 7 narrower columns — MATCH.
- SV4 (HEADLINE) SLICE-B capture file recounted from disk: 457,565 data rows, **distinct pin10 = 5,133 — NOT 5,137**. The 4 universe pin10 absent from the source: 1420999001, 1421999001, 1428999001, 1429999001. Also: all 11 universe.json chunk boundaries equal SLICE-B's chunk-log.csv pin_first/pin_last (confirms universe.json IS the partition SLICE-B used).
- SV5 citywide counts cross-read: scout manifest A L31-34 states count(*) 50,672,323 / count(mail_address_full) 48,015,481 / count(owner_address_full) 48,505,372 — MATCH; the charge's null figures 2,656,842 / 2,166,951 are the exact arithmetic complements (50,672,323−48,015,481 and −48,505,372).

---

# LENS 1 — EXECUTABILITY

L1 VERDICT: PASS WITH ONE MAJOR AMENDMENT (A-ORDER). Chunk construction, file paths and the retry policy are unambiguous; the pagination URL is under-specified in the execution steps.

- CHUNK CONSTRUCTION — unambiguous. The charge says "chunk universe from universe.json, 500 PINs per chunk (reuse SLICE-B's chunking)". universe.json carries a literal `chunks` array (11 lists; 500×10 + 137). SV4 shows those boundaries equal SLICE-B's chunk-log pin_first/pin_last for all 11 chunks, so "reuse SLICE-B's chunking" is mechanically satisfiable by reading the array verbatim. No seat must re-derive the partition. PASS.
- FILE PATHS — all four outputs (`e1-mailing-address-supplement.csv`, `e1-chunk-log.csv`, `e1-close.md`, `e1-source-manifest.csv`) are named inside attribution/captures/ and collide with nothing (the dir holds only the charge). Caveat: every path is REPO-RELATIVE and the charge never binds the working directory — see A-CWD in L5.
- PAGINATION — **the defect**. §4 gives the filter, §5 gives `$limit=50000&$offset={offset}` "until a page returns short". The `$order=:id` clause appears ONLY inside the cited "proven query template" (charge L26) and is NOT restated in the execution steps. It is load-bearing here: the pinned SLICE-B chunk log shows chunks 5/6/7/8 returned 56,603 / 82,235 / 59,696 / 106,557 rows — 2–3 pages each at $limit=50000 — and census.md L153 records that the precedent fetched every chunk WITH `$order=:id`. Socrata offset paging with no explicit stable order is not guaranteed stable across pages; a literal seat building the URL from §4/§5 alone can duplicate or drop rows on precisely those multi-page chunks, producing a wrong total that then masquerades as ROW-DELTA-STOP (see L2). FIX (A-ORDER): state the full template in the execution steps — `$where=substring(pin,1,10) IN ({chunk_pins})&$select=<the 11 columns>&$order=:id&$limit=50000&$offset={offset}`.
- "SHORT PAGE" IDIOM — fine: terminate on any page < 50,000. No chunk here is an exact multiple of 50,000, so the terminal empty page is moot. PASS.
- RETRY POLICY — well-defined and bounded: one retry on 5xx @15s, one more @60s, a third failure = chunk FAILED + STOP-and-report (never a silent skip, never a re-filter). PASS.
- TURN CAP (45) — sized as "11 chunks × ~4 + census + close". Four chunks need 2–3 pages; there are 4 checkpoint appends (every 3 chunks) + census + manifest append + close on top. Plausible but tight. The §SHARED-RULES checkpoint/resume surface is the declared mitigation; accept cap 45 as staged, no change required.

---

# LENS 2 — ACCEPTANCE INTEGRITY

L2 VERDICT: PASS WITH ONE MAJOR AMENDMENT (A-PIN10). The 457,565 row-count logic is sound; the distinct-pin10 acceptance criterion is contradicted by the charge's own pinned precedent.

- MECHANICALLY CHECKABLE FROM THE DELIVERABLE? Yes for five of six CAPTURE-CLEAN clauses, all readable from the target file and the chunk log alone: row count == 457,565 (line count, cross-checked by the chunk-log sum); header byte-for-byte == the select list (fixed 11-col order); chunk sum == total; sha recorded; chunk log complete for all 11 chunks. The sixth clause ("distinct pin10 == 5,137") is checkable but has the wrong VALUE (below). PASS on checkability.
- 457,565 HARD-VALUE LOGIC — SOUND. Socrata `$select` does not filter; identical `$where`, identical chunk universe, identical `$order=:id` ⇒ identical ROW SET, only the column set changes. Widening the select cannot add or drop rows, so 457,565 is the correct expectation. It is CONDITIONAL on the source being unchanged since SLICE-B (captured 2026-11-24T15:06:02Z); the charge prices that explicitly via ROW-DELTA-STOP ("a legitimately changed source may explain it"). Sound as written.
- A-PIN10 (MAJOR) — the distinct-pin10 criterion is FALSIFIED BY THE CHARGE'S OWN PRECEDENT, and is internally inconsistent.
  * CAPTURE-CLEAN requires `distinct pin10 == 5,137`, and §Census repeats "expected = universe size". SV4 measured distinct pin10 = **5,133** in the on-disk SLICE-B capture of this exact dataset over this exact universe; census.md L59 states the same ("distinct pin10: 5,133 (universe 5,137)"). The gap is 4 universe pin10 the source simply does not carry: 1420999001, 1421999001, 1428999001, 1429999001.
  * It is an INTERNAL CONTRADICTION: the charge's own row-count logic ("same filter, wider select → same rows") forces the widened capture to hold SLICE-B's exact row set. That row set has 5,133 distinct pin10. So the demanded 5,137 is unreachable BY CONSTRUCTION — the two acceptance bases (row-count identity and pin10 == universe) cannot both be true.
  * A faithful literal seat will measure 5,133 and will find NO vocabulary token that fits: CAPTURE-CLEAN fails its own equality; ROW-DELTA-STOP is a row-COUNT token (rows would be exactly right); CHUNK-FAILED-STOP and DECLARED-GAP do not apply. The seat is stranded, or is tempted to fudge 5,133→5,137 to pass.
  * FIX (A-PIN10): set the expected distinct pin10 to **5,133** (the value the charge's own precedent yields), OR rewrite the clause as "distinct pin10 == the count present in the source for this universe; print it alongside the universe's 5,137 and record the 4 known-absent pin10 by value." Either form is mechanically checkable and non-contradictory.
- ROW-DELTA-STOP — well-defined: "any amount ≠ 457,565 → stop, write the measured difference verbatim, deliver nothing else, end." Two-sided and observable. One coupled caveat: because of the L1 order-clause gap, a pagination artifact could MANUFACTURE a delta; applying A-ORDER makes ROW-DELTA-STOP a clean source-change signal rather than a possible mechanics error.

---

# LENS 3 — ATTRIBUTION / DATA SAFETY

L3 VERDICT: PASS. Every load-bearing claim in the charge traces to a pinned on-disk artifact; no unpinned assertion found.

- PINS PRESENT AND VERIFIED: charge sha256 (== mandate), scout manifest A sha256 (SV1), universe.json sha256 + the "verify at first action and record it" instruction (SV2), SLICE-B source_manifest.csv row sha256 + row_count (SV3). The deliverable-side provenance is also specified (e1-source-manifest.csv appended with the same 11-column schema as dossier-2e/slices/source_manifest.csv: slice_id, scope, dataset_id, endpoint, query_template, fields, chunk_count, captured_at, file, sha256, row_count — the charge's named fields map 1:1). Sufficient.
- "universe.json IS the exact list SLICE-B chunked" — not merely asserted, it is CORROBORATED at disk: all 11 chunk boundaries (pin_first/pin_last) match SLICE-B's chunk-log.csv exactly (SV4). The identity of the pin set is therefore evidenced, not assumed.
- CITED-SCOUT-FACTS — all back to the pinned scout manifest A: host/id/name/field-list at L21-30; the citywide counts at L31-34 (SV5); the widened select list equals the scout's own "Later-capture select list" (manifest L42-45) — the charge invents no column. The charge's null figures (2,656,842 / 2,166,951) are not new measurements: they are exact arithmetic complements of pinned counts. No unsourced claim.
- ENDPOINT: the capture uses `…/resource/3723-97qp.csv`; this is the standard Socrata CSV export and is recorded in the pinned source_manifest SLICE-B row, while the scout verified the sibling /api/views metadata surface. Both pinned. Fine.
- ONE INHERENT LIMIT (not a defect, priced by the charge): the 457,565 expectation trusts that the source is unchanged since SLICE-B; the charge names ROW-DELTA-STOP as the guard. Acceptable.
- The only provenance-relevant amendment elsewhere (A-ORDER) is a query-template matter, not a pin: the "final query template" written into e1-source-manifest.csv must include `$order=:id` so the provenance record matches the retrieval.

---

# LENS 4 — BOUNDARY

L4 VERDICT: PASS. The no-join / no-interpretation / no-cleanup boundary is airtight, the A0 baseline is present, and the shared rules are sufficient for a pure-capture seat.

- NO-JOIN / NO-INTERPRETATION / NO-CLEANUP: §8 states "No joining, no clustering, no interpretation, no deduplication of any source rows. The deliverable is the frozen raw capture + census." SHARED RULES add: do not clean/tidy/modify any file outside attribution/captures/ (except the manifest append, itself inside captures/); other seats' workspaces are snapshots, never tidied; no git commits; no deletions; stream, never load the file whole; off-manifest findings are REPORTED in e1-close.md, never acted on. This wall is airtight for the stated task.
- A0 BASELINE PRESENT: §First action requires git HEAD (full sha) + full `git status --short` recorded into e1-close.md as the FIRST file action. PASS.
- WRITABLE SCOPE is exactly four files, all under attribution/captures/. Reads (universe.json, source_manifest.csv as a schema reference, the scout manifest) are read-only and do not touch any live seat's outputs. Consistent with the write-first, every-3-chunks checkpoint cadence and the "chunk log + checkpoints are the resume surface" rule.
- THE ONE NEAR-EDGE (not a defect): §Census asks for a "distinct pin10 count" and a per-column "null census". These are in-scope census arithmetic, not interpretation, and the dedup prohibition governs SOURCE rows, not the census's distinct-count readout. No conflict; the wording is clear enough.
- SHARED RULES SUFFICIENT? For the capture's own risks, yes (write-first cadence, batch-per-turn, no open-ended exploration, no git, no deletion, stream, off-manifest reporting, resume surface). The only additions this review requires live in L1/L2/L5, not here.

---

# LENS 5 — COORDINATION

L5 VERDICT: PASS WITH TWO MINOR AMENDMENTS (A-CWD, A-PREFIX-WORDING). The launcher mechanics are otherwise supplied by the standing campaign pattern, not by the charge's own text.

- SINGLE SEAT: yes — one seat prompt body (the charge itself, L4 "This file is the seat prompt body"). PASS.
- GOAT-BILLED CMD LANE: stated (§Cost gate "GOAT-billed cmd lane"). PASS. (No model id is named in the charge; the orchestrator selects per lane — acceptable for a single seat, noted only because the scout charge named ids per seat.)
- SESSION PERSISTED, --no-session PROHIBITED: stated (§Cost gate). PASS.
- TURN CAP 45: stated and sized. PASS (tight — see L1).
- TEXT-PREFIX LAUNCHER RULE: the charge ASSERTS "it begins with alphanumeric text" (L4). MEASURED (od on the file): the first byte is `#` (0x23) — a markdown H1, NOT an alphanumeric character. The rule's actual purpose (avoid a leading `---` YAML frontmatter block that the cmd arg parser eats → $0 dead launch; PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md L55-57) is still satisfied, because `#` is not `---`. So the launch is safe, but the in-charge self-description is inaccurate. FIX (A-PREFIX-WORDING, cosmetic): say "begins with a non-`---` text character" rather than "alphanumeric".
- BACKGROUND LAUNCH WITH NOTIFICATION: NOT stated in the charge. This is a launcher/orchestrator convention (HANDOFF-2026-11-24-DOSSIER-2E.md L36-38: per-seat, background terminal; `cmd -p --yolo --tools-all --max-turns <cap> -m <model> "$(cat <brief>)" > <log>`). It lives outside the charge's text; the orchestrator must supply it. Listed so it is not missed — not charged as a charge defect.
- CD-TO-REPO BEFORE LAUNCH: NOT stated in the charge, and the charge uses REPO-RELATIVE paths throughout (§Capture spec). If the launching seat's cwd is not the repo root, every write resolves to the wrong place. The standing pattern does `cd ~/ward44-model &&` first, but the charge itself never binds the cwd. FIX (A-CWD, minor): either prepend the absolute repo root to the four output paths (as the DISPATCH-slices-donor-v1.md precedent did with /home/greenknight/ward44-model/...) or state "cd /home/greenknight/ward44-model before any action".
- A0 / first-action, checkpoint cadence, resume surface: present and sufficient (see L4). PASS.

---

# OVERALL VERDICT

The charge is executable and its headline hard value is sound and triple-pinned (source_manifest row + census.md + a fresh disk recount all give 457,565 rows; charge sha, scout sha and universe sha all match). Two text amendments are PRECONDITIONS; two cosmetic ones fold into the same pass. Nothing requires redesign or re-measurement.

## Amendments

| id | class | location | defect (with evidence) | required edit |
|---|---|---|---|---|
| A-PIN10 | MAJOR (precondition) | CAPTURE-CLEAN bullet + §Census ("distinct pin10 == 5,137; expected = universe size") | Falsified by the charge's own precedent and internally contradictory. On-disk SLICE-B (same dataset 3723-97qp, same universe, same filter) has distinct pin10 = **5,133** (SV4; census.md L59). The 4 absent pin10: 1420999001, 1421999001, 1428999001, 1429999001. Because the charge's own "same filter, wider select → same rows" logic forces the new capture to hold SLICE-B's exact row set, 5,137 is unreachable by construction; a faithful seat measures 5,133 and has no vocabulary token that fits (rows would be exactly right). | Set expected distinct pin10 = 5,133, OR reword to "distinct pin10 == the count present in the source for this universe; print it alongside the universe's 5,137 and record the 4 known-absent pin10 by value." |
| A-ORDER | MAJOR (precondition) | §Capture spec 5 (pagination) | `$order=:id` appears only in the cited "proven query template" (L26), not in the execution steps (§4/§5). It is load-bearing: SLICE-B chunks 5/6/7/8 returned 56,603 / 82,235 / 59,696 / 106,557 rows (2–3 pages each at $limit=50000), and census.md L153 records the precedent fetched every chunk WITH `$order=:id`. Without a stable order, Socrata offset paging across those multi-page chunks can duplicate/drop rows → wrong total → spurious ROW-DELTA-STOP. | State the full template in the execution steps: `$where=substring(pin,1,10) IN ({chunk_pins})&$select=<the 11 columns>&$order=:id&$limit=50000&$offset={offset}`; carry `$order=:id` into the "final query template" written to e1-source-manifest.csv. |
| A-CWD | MINOR | §Capture spec (all output paths) | Paths are repo-relative and the charge never binds the working directory; a seat launched from elsewhere writes to the wrong place. The standing launch pattern does `cd ~/ward44-model &&`, but the charge does not. | Prepend the absolute repo root (/home/greenknight/ward44-model/) to the four output paths, or state "cd /home/greenknight/ward44-model before any action". |
| A-PREFIX-WORDING | MINOR (cosmetic) | STATUS line (L4) | Asserts "begins with alphanumeric text"; the first byte is `#` (0x23), measured. The launch is still safe because `#` ≠ `---` (the actual failure mode), but the claim is inaccurate. | Reword to "begins with a non-`---` text character". |

## What passed (no amendment required)
- Charge sha256 reproduced exactly: 36070068367c540ae70eda133e69c8510c49fd36b05ed999b0fd7b3ab9b8aaff.
- All three provenance pins verified at disk (scout manifest A, universe.json, SLICE-B manifest row) and the citywide/null figures reconcile exactly.
- universe.json contents match the charge (5230 rows / 5137 distinct pin10 / 93 dups / 49 multi-row pins / chunk_size 500 / 11 chunks) and its chunk boundaries equal SLICE-B's chunk-log partition.
- 457,565 hard-value logic is sound (wider select cannot change the row set); ROW-DELTA-STOP is two-sided and well-defined; the widened 11-column select exactly equals the scout's own later-capture list.
- Boundary is airtight (no join/cluster/interpret/dedup; no cleanup outside captures/; no git; stream; off-manifest reporting); A0 baseline present; shared rules sufficient.
- Chunk construction is read from universe.json verbatim (no re-derivation); retry policy is bounded and explicit; single seat, GOAT-billed cmd lane, session persisted, cap 45 — all stated.

## Review discipline
Only this file was written. No seat launched; no network probe; no git write; no deletion; no charge, dispatch, manifest, capture or log artifact modified. All verification used local reads and sha256sum against on-disk files; the spot-check budget (5) was fully used and is declared in the header. No cost figures appear in this verdict.

DISPATCH-READY-WITH-AMENDMENTS
