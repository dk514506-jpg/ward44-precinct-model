# JUDGE VERDICT — CAPTURE LEG 3 (E3 LICENSES + E6E7 ELMS, pre-dispatch, incremental)

Judge: independent pre-dispatch seat. This file is the ONLY artifact written.
Charges under review (both, verbatim):
- `attribution/captures/CHARGE-ATTR-CAP-E3-LICENSES-v1.md` — measured sha256
  a6ba16755e38799d295c92ed19b34a0886bbe22008d0066d4e0aed214ffd0396 — **MATCHES** the mandate pin.
- `attribution/captures/CHARGE-ATTR-CAP-E6E7-ELMS-v1.md` — measured sha256
  194664d089df83dcd3cf73aa9f72e4778745cbb07e3cfe2787e4edbbe8a02792 — **MATCHES** the mandate pin.
Mandate: `attribution/reviews/judge-prompt-cap-leg3.md`.
Scope discipline: disk-only; NO seat launched; NO network probe; spot-check
budget capped at 5 (5 used, declared below); no git write; no deletion;
neither charge, nor any dispatch/manifest/capture/log artifact, was modified.
Verdict vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-DISPATCH-READY.
Repo state at review time: STAGED, git HEAD 2796338f4901287d3e9cddd7962e01e8896625cd.
`attribution/captures/` holds the four charge files + the completed leg-1/leg-2
outputs (E1, E11, E2); NONE of the E3/E6/E7 output files exist yet, so A0 and
every acceptance item are judged as SPECIFIED, not executed.
Precedent: `attribution/captures/e1-close.md` and `e11-close.md` — the two
CAPTURE-CLEAN runs of this SHARED RULES / T1 / checkpoint pattern. Both read in
full as the working examples; `judge-verdict-cap-leg2.md` read as the bar.

## SPOT-CHECKS (disk only; 5 of 5 budget used)
- SC1 E3 charge sha256 = a6ba16755e38799d295c92ed19b34a0886bbe22008d0066d4e0aed214ffd0396 — MATCH.
- SC2 E6E7 charge sha256 = 194664d089df83dcd3cf73aa9f72e4778745cbb07e3cfe2787e4edbbe8a02792 — MATCH.
- SC3 scout manifest A: sha256 = 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca — MATCH; E3 section reads "PROBED" with the 37-field list, the "NO separate license-holder INDIVIDUAL name column" note, count(*) = 52,998 / count(ward) = 48,888, and the measured `$where=ward = 44` filter path — every E3 CITED-SCOUT-FACT reproduced verbatim.
- SC4 scout manifest B: sha256 = 03e5f847006337e898dadccbd735856359035031a6c0aea46d4224a01a4b913f — MATCH (full sha taken from close-scout-B.md, resolving the charge's "03e5f847" prefix); close-scout-B corroborates 318 redev matters, 213/318 address-bearing titles, developer-in-title / no-PIN-field, and E7 367 sponsored / 130 filed / 1,035 zoning.
- SC5 pinned schema `dossier-2e/slices/source_manifest.csv` = exactly 11 columns
  `slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count`; the leg-2 `e2-source-manifest.csv` and `e11-source-manifest.csv`
  both conform — so the "schema as dossier-2e/slices/source_manifest.csv" language in both leg-3 charges resolves to a real on-disk 11-column schema.
Supporting structural reads (NOT counted against the budget): full reads of both
charges, both scout-adjacent closes, the E1/E11/E2 closes, both leg-2/l1 manifests,
the leg-2 verdict, and the E1-v2/E11 charge texts; `git rev-parse HEAD`; a
`attribution/captures/` listing + `ls | grep -E '^(e3|e6|e7)-'` (returned **none** —
no pre-existing/colliding leg-3 outputs).

---

# LENS 1 — EXECUTABILITY

## E3 — CHARGE-ATTR-CAP-E3-LICENSES-v1

L1(E3) VERDICT: PASS. Executable as written; cap 20 is generous; count-then-capture logic is sound; no blocking ambiguity.

- CAP SIZING — AMPLE. The spec is a count query + a single-page capture (ward-44 subset ≈ 1/50th of 52,998; far under `$limit=50000`) + census/manifest. E1-v2 cleared 11 multi-page chunks + census in 8 turns; 20 turns for this is ample. PASS.
- ENDPOINT + SELECT — PINNED AND UNAMBIGUOUS. Endpoint `…/resource/uupf-x98q.csv`; the 22-column `$select` is named in fixed order in §3, and §5 references "the 22 columns above" — count verified = 22, self-consistent. `$order=:id`, `$limit=50000`, `$offset={offset}` all inline. PASS.
- COUNT-THEN-CAPTURE — SOUND AS A SEQUENCE: record EXPECTED-WARD44-COUNT first, then paginate to reproduce it exactly. The first action is explicitly ordered AFTER the A0 baseline. No ordering ambiguity. PASS (magnitude soundness is an L2 matter — see A-E3-MAGNITUDE-GUARD).
- PAGINATION — WELL-DEFINED: offset += 50000 until a short page; `$order=:id` present and labelled load-bearing. PASS.
- RETRY — BOUNDED: one retry 5xx @15s, one more @60s, third = STOP-and-report. PASS.
- RESIDUAL (non-blocking, carried to L2): the expected value is `count(license_id)` while the CSV comparator is a row count — a null-dependent mismatch is possible. Raised as A-E3-COUNT-KEY, not a blocking defect.

## E6E7 — CHARGE-ATTR-CAP-E6E7-ELMS-v1

L1(E6E7) VERDICT: PASS. Executable; the ~330-GET workload fits cap 70 with the stated batching; checkpoint/resume surface is adequate for mid-detail death. One sizing tightness noted, covered by the burn-rate valve.

- CAP SIZING — PLAUSIBLE (margin depends on checkpoint folding). Enumerated work: E6 list 4 pages (318 @ top=100) + E6 detail 318 GETs ÷ 10/turn = 32 turns + E7 lists 7 pages (filed 1 + sponsored 1 + zoning 3 + persons 1 + bodies 1) = **43 fetch turns**. The charge's own sizing ("~4 + 32 + ~7 + census/close + checkpoint appends") matches. Overhead: ~13 detail-checkpoint appends + ~8 list-checkpoint appends; if each append is its own turn the total approaches ~68 vs cap 70 (TIGHT), but the write-first cadence permits folding an append into the same turn as its batch (the E1 precedent did exactly this — checkpoints landed on fetch turns 5/6/7/8), which yields ~50-55. Either way the burst is covered. PASS (tightness noted).
- BURN-RATE SAFETY VALVE — PRESENT AND WELL-NAMED: "if the projection exceeds your turn cap, STOP at the next detail boundary, append `projected-cap-breach: true` with the resume point (last completed recordNumber), and end." A cap overrun degrades to CAP-BREACH-STOP-WITH-RESUME, not a silent death. PASS.
- CHECKPOINT / RESUME SURFACE — ADEQUATE for mid-detail death: append after every 25 details and after each list; each append carries phase, records done/total, HTTP statuses, retries, files written, plus T1 lines; the resume point is the last completed recordNumber and the E6 list is already persisted (so remaining recordNumbers are recoverable). Max re-fetch after a checkpoint miss ≤ 24 details, and detail writes are idempotent by filename. PASS.
- ENDPOINTS + TEMPLATES — PINNED AND CONCRETE: E6 list uses `top=100&skip={n}&filter=…&sort=introductionDate desc`; E6 detail `/matter/recordNumber/{recordNumber}`; the five E7 streams each name their exact filter string; person/body `top=500`. No inferred path. PASS.
- RETRY / NOT-DONE — BOUNDED and two-sided: one retry 5xx @15s, one more @60s, third on ANY endpoint = STOP-and-report; "a missing detail record is NOT-DONE with its recordNumber named — never skipped silently." PASS.
- CWD — bound in-charge ("Every action runs from /home/greenknight/ward44-model"). PASS.
- MINOR WORDING (non-blocking, carried to L2/L3): the census asks for "a single sha over the e6-details/ directory," which has no standard meaning, but it is immediately defined by "file count + total bytes + per-file sha list appended to the census" — the durable evidence is the per-file list, so a literal seat has a deterministic fallback. Noted, not charged.

---

# LENS 2 — ACCEPTANCE INTEGRITY

## E3 — CHARGE-ATTR-CAP-E3-LICENSES-v1

L2(E3) VERDICT: PASS ON MECHANICS, WITH TWO MINOR AMENDMENTS. Every acceptance token is mechanically checkable, but the sole magnitude anchor is self-referential and has a blind spot, and its expected-key choice is null-sensitive.

- HEADER BYTE-MATCH / PAGE-SUM / SHA — all mechanically checkable from the deliverable's own contents, exactly as in the E1/E11 precedents. PASS.
- EXPECTED-WARD44-COUNT SELF-CONSISTENCY — CHECKABLE, BUT SELF-REFERENTIAL. The seat measures the count, then must reproduce it via pagination; the gate "re-runs the count query independently." This is a genuine guard against pagination drop/duplicate/truncation and against the seat mis-recording its own count. It is NOT a guard against a wrong or empty filter result: the gate's "independent" re-run is the SAME query, so a `ward = 44` result of 0 (or any grossly wrong magnitude) would be self-consistent and would pass as CAPTURE-CLEAN on an empty/near-empty file. No scout-pinned ward-44 magnitude exists to anchor it. This is acceptable as a pagination-integrity check ONLY IF paired with a non-empty/plausibility guard. → A-E3-MAGNITUDE-GUARD (MINOR).
- EXPECTED-KEY NULL SENSITIVITY — the expected is `count(license_id)`; the capture counts CSV rows = count(*) over the same filter. If any ward-44 row carries a null `license_id`, EXPECTED < rows and a faithful capture false-triggers ROW-DELTA-STOP. → A-E3-COUNT-KEY (MINOR; fix = use count(*), or record both with count(*) as the comparator).
- GATE INDEPENDENT REPRODUCTION PATH — EXISTS (gate re-runs the count URL and compares to the recorded EXPECTED and the CSV row count), but is filter-blind per above. PASS with the guard recommended.
- ROW-DELTA-STOP — WELL-DEFINED and two-sided: any difference from EXPECTED → stop, write both figures verbatim, deliver nothing else, end. PASS.
- CHUNK-FAILED-STOP / DECLARED-GAP / CAP-BREACH-STOP — present with clear triggers. PASS.
- NO CONFLICTING SECOND CRITERION (unlike the historical E1-v1 pin10 defect): distinct-license_id / distinct-legal_name are "printed; no analysis," not gates. Clean. PASS.

## E6E7 — CHARGE-ATTR-CAP-E6E7-ELMS-v1

L2(E6E7) VERDICT: PASS. All hard values are scout-pinned and mechanically checkable; the E6 detail-count and the attachment-links checks are well-defined (the latter intentionally descriptive, not gated).

- E6 LIST COUNT — CHECKABLE: list record count vs expected 318; ROW-DELTA-STOP on any delta, both figures verbatim. PASS.
- E6 DETAIL-COUNT CHECK — WELL-DEFINED: "detail records fetched / 318" and CAPTURE-CLEAN requires "details == 318 files"; checkable as a file count in `e6-details/` against a 318-record numerator, and a missing record is NOT-DONE with its recordNumber named. PASS.
- ATTACHMENT-LINKS CHECKS — WELL-DEFINED, AND CORRECTLY NON-GATED: "records whose saved detail contains attachments (count only)" and "total attachment links enumerated (count only, into e6-attachment-links.csv)" carry no pinned expected value (the scout measured attachment-link presence, not a count), so they are descriptive censuses, not pass/fail gates — and the charge frames them exactly that way ("count only"). The gated part is "zero attachment bytes fetched," which is checkable by the absence of any PDF bytes/file. PASS.
- E7 COUNTS — MECHANICALLY CHECKABLE: filed 130, sponsored 367, zoning 1,035, persons 123, bodies 140, each compared to the saved list length; deltas verbatim; ROW-DELTA-STOP on any mismatch. All five are scout-pinned (SC4 corroborates). PASS.
- PAGE-SUM ARITHMETIC — "page sums == totals per list" printed per stream. PASS.
- NO CONFLICTING CRITERION — the two E7 matter streams (filed 130 / sponsored 367) legitimately overlap and no dedup is required; the charge states "no deduplication," so overlap is not a contradiction. PASS.
- TWO-SIDED STOP TOKENS — ROW-DELTA-STOP / CHUNK-FAILED-STOP / DECLARED-GAP / CAP-BREACH-STOP all defined with clear triggers. PASS.
- RESIDUAL (non-blocking): "source manifest rows … No blank cells" is asserted but the row spec maps only slice_id, scope, dataset_id, endpoint, fields, chunk_count, captured_at, file, sha256, row_count explicitly; `query_template` is not named per stream. A literal seat can supply "the final template" per §Census ("endpoint = the final template" language in the stream spec is close), so this is a completeness nit, not a defect (leg-2's analogous E11 shortfall was 3 columns; here it is 1, and §Census already says "endpoint = the final template"). Noted, not charged.

---

# LENS 3 — ATTRIBUTION / DATA SAFETY

## E3 — CHARGE-ATTR-CAP-E3-LICENSES-v1

L3(E3) VERDICT: PASS. Provenance fully pinned; every citation traces to a verified on-disk artifact; no unpinned claim.

- PINS PRESENT AND VERIFIED: scout manifest A sha256 = 34de97b0… (SC3) matches the charge's §Discovery basis; the charge's own sha matches the mandate (SC1). PASS.
- CITED FACTS — VERBATIM FROM MANIFEST A (SC3): host 200 on `uupf-x98q.json`; filtered view of `r5kz-chrr` with `expiration_date > 2026-11-24` AND `upper(license_status)='AAI'`; 37-field list; `count(*) = 52,998`, `count(legal_name) = 52,998`, `count(ward) = 48,888`; the "NO separate license-holder INDIVIDUAL name column" note; measured filter `$where=ward = 44`. All reproduced. PASS.
- DELIVERABLE-SIDE PROVENANCE: the `e3-source-manifest.csv` row spec maps the 11-column pinned schema 1:1 — slice_id=E3-CAP, scope=DONOR, dataset_id=uupf-x98q, endpoint, query_template (with `$order=:id`), fields, page count, captured_at, file, sha256, row_count. Complete (as E2's was). PASS.
- NO UNPINNED CLAIM: the 22-column select is a subset of the manifest's 37-field list; no invented column, no invented value. The one self-chosen number (EXPECTED-WARD44-COUNT) is explicitly flagged in-charge as the seat's own measurement, not a scout fact. PASS.
- INHERENT LIMIT (priced, not a defect): 52,998 trusts the source is unchanged since the scout probe; ROW-DELTA-STOP is the guard. Acceptable.

## E6E7 — CHARGE-ATTR-CAP-E6E7-ELMS-v1

L3(E6E7) VERDICT: PASS. Pins sufficient and verified; the rate/batching phrases are seat-set (not cited as scout-measured) and are specified consistently; no unpinned claim is asserted as fact.

- PINS PRESENT AND VERIFIED: scout manifest B — the charge cites "03e5f847 — full sha in close-scout-B.md"; the full sha 03e5f847006337… resolves and matches (SC4). Traceable. PASS. (The 8-char prefix in §Discovery is informal but points at the resolving full sha; not a defect.)
- CITED FACTS — CORROBORATED: E6 318 redev matters (2010–2026), 213/318 address-bearing titles, developer-name-in-title / no dedicated field, no PIN in metadata, attachments = links; E7 personId 1628D550-6CF3-ED11-A7C6-001DD804FC2B, filed 130 / sponsored 367 / zoning 1,035 / persons 123 / bodies 140 — all corroborated by close-scout-B (SC4) and matching the mandate's pre-computed facts. PASS.
- LEGISTAR WALL — PINNED: the host and its WebAPI client are declared dead with an explicit "do not attempt either." PASS.
- RATE / BATCHING — SPECIFIED CONSISTENTLY (the specific L3 question): §Capture spec says "all GETs sequential, 1s between requests"; §SHARED RULES says "strictly sequential requests with 1s spacing" and "Batch shell commands per turn (e.g. 10 detail GETs per turn)"; the §Cost gate sizing says "32 detail-turn batches at 10/turn." The two numerals (1s spacing; 10 GETs/turn) are used identically in every occurrence — no drift. Crucially, the scout's rate is labelled "unmeasured — paginate top=100 with skip, strictly sequential, never parallel," so 1s is a seat-imposed discipline, NOT a claim of a measured source limit; no unpinned fact is smuggled in. PASS.
- DELIVERABLE-SIDE PROVENANCE: `e6e7-source-manifest.csv` rows (E6-LIST, E6-DETAIL, E7-FILED, E7-SPONSORED, E7-ZONING, E7-PERSONS, E7-BODIES) map scope=ELMS, dataset_id=api.chicityclerkelms.chicago.gov, endpoint, fields, chunk_count, captured_at, file, sha256, row_count; "No blank cells." `query_template` is not named per row — minor completeness nit (L2 residual), not a safety defect. PASS.

## Cross-charge note
Both charges cite junior-precision scout facts and construct their outputs from pinned endpoints; neither asserts a measured source value it does not pin (E3's EXPECTED count is self-declared; E6E7's rate is self-imposed). No fabricated provenance in either.

---

# LENS 4 — BOUNDARY

## E3 — CHARGE-ATTR-CAP-E3-LICENSES-v1

L4(E3) VERDICT: PASS. The no-interpretation wall is airtight; A0 baseline present; cleanup wall present.

- NO NAME NORMALIZATION / NO GEOCODING — explicit: §6 "No joining, no geocoding, no name normalization, no interpretation, no deduplication." The deliverable is defined as "the frozen raw capture + census" — a byte-faithful CSV plus arithmetic census only. PASS.
- CENSUS STAYS ARITHMETIC: distinct-license_id and distinct-legal_name counts are tagged "(printed; no analysis of contents)"; empty-field census and page-sum are arithmetic. No semantic step anywhere. PASS.
- NO-CLEANUP WALL: §SHARED RULES forbid touching any file outside `attribution/captures/` (bar the in-captures e3-source-manifest append); "Other seats may be live; their workspaces are snapshots, never tidied"; no git commits; no deletions; off-manifest findings REPORTED not acted on. Airtight. PASS.
- A0 BASELINE PRESENT: §First action requires git HEAD (full sha) + full `git status --short` into `e3-close.md` as the FIRST file action. PASS.
- RESIDUAL: the boundary is stated only as prose (no forbidden-action verb list), but the enumeration is specific and matches the E1/E2 template word-for-word in intent. Acceptable.

## E6E7 — CHARGE-ATTR-CAP-E6E7-ELMS-v1

L4(E6E7) VERDICT: PASS. No title parsing, no developer extraction, no PDF bytes; A0 baseline present; cleanup wall present.

- NO TITLE PARSING / NO DEVELOPER EXTRACTION — explicit and reinforced: §6 "No joining, no title parsing, no developer-name extraction, no interpretation, no deduplication"; and §CITED-SCOUT-FACTS pre-emptively walls the characterization ("Developer name is IN THE TITLE (free text — … that characterization stays OUT of this capture)"). The E6 rows CSV records `title` as a value, never as a source for a derived developer field. PASS.
- NO PDF BYTES — DOUBLE-WALLED: step 2 "LINKS ONLY — never fetch any attachment/PDF bytes," and CAPTURE-CLEAN gates "zero attachment bytes fetched." The attachment-links CSV holds `recordNumber,fileName,attachmentType,path` (the URL), no content. PASS.
- FROZEN-RAW DELIVERABLE: raw JSON pages concatenated verbatim + normalized row CSVs + census; no transformation beyond serialization. PASS.
- NO-CLEANUP WALL: §SHARED RULES mirror E3 (only `attribution/captures/` writable, bar the e6e7-source-manifest append; other seats' snapshots never tidied; no git; no deletions; off-manifest findings reported). Airtight. PASS.
- A0 BASELINE PRESENT: §First action — git HEAD (full sha) + full `git status --short` into `e6e7-close.md` as the FIRST file action. PASS.
- RESIDUAL: CSV serialization of free-text `title` requires proper quoting/escaping (commas, embedded quotes). That is a mechanical correctness concern, not a boundary breach; the charge does not forbid it. Noted, not charged.

---

# LENS 5 — COORDINATION

L5 VERDICT (both): PASS. The two seats write fully disjoint outputs, both bill the GOAT cmd lane with a persisted session, both bind the cwd, both launch safely (non-`---` first byte), and both can run concurrently with the (now-complete) leg-2 outputs without collision.

- TWO SEATS — CONFIRMED: two distinct charge files, each self-declared "the seat prompt body."
- DISJOINT OUTPUT FILES — CONFIRMED, no collision: E3 writes `e3-business-licenses-ward44.csv` / `e3-close.md` / `e3-source-manifest.csv`; E6E7 writes `e6-redev-agreements-list.json` / `e6-redev-agreements.csv` / `e6-details/` / `e7-matters-{filed,sponsored,zoning}.json+csv` / `e7-persons.json` / `e7-bodies.json` / `e6-attachment-links.csv` / `e6e7-source-manifest.csv` / `e6e7-close.md`. Zero shared paths — verified by an `ls attribution/captures/ | grep -E '^(e3|e6|e7)-'` that returned nothing (no pre-existing or colliding outputs). PASS.
- NO COLLISION WITH LEG-2 OUTPUTS — the leg-2 deliverables (`e2-*`, `e11-*`, both closes, both manifests) are COMPLETE and share no filename with E3/E6E7; the completed E1 artifacts are likewise untouched. No seat appends to a shared manifest (each has its own source-manifest file). PASS.
- CONCURRENT-RUN SAFETY — both charges carry the live-seat clause ("Other seats may be live; their workspaces are snapshots, never tidied") and confine all writes to `attribution/captures/`; with disjoint filenames, E3 and E6E7 can run simultaneously. PASS.
- GOAT CMD LANE — both §Cost gate: "GOAT-billed cmd lane, session persisted (--no-session prohibited)." PASS.
- SESSION PERSISTED — both. PASS.
- CWD BOUND IN-CHARGE — both §Working directory: "Every action runs from `/home/greenknight/ward44-model`." PASS.
- NON-`---` FIRST BYTE — both charge files begin `# CHARGE-…` (first char `#`, 0x23, not `-`); the §STATUS lines correctly say "begins with a non-`---` text character." Launcher rule satisfied. PASS.
- TURN CAPS — E3 = 20, E6E7 = 70, both stated. PASS.
- BACKGROUND LAUNCH — not stated in either charge; as in leg-1/leg-2 this is an orchestrator/launcher convention (`cmd -p … > logs/…`), not a charge-text defect. Flagged for the launcher, not charged. Acceptable.

---

# OVERALL VERDICT

Both leg-3 charges are executable, mechanically checkable, provenance-pinned, boundary-clean, and cleanly coordinated; all leg-1/leg-2 fixes (in-line `$order=:id`, cwd binding, non-`---` wording, complete 11-column manifest mapping) are carried forward. E6E7 is dispatch-clean as written. E3 carries TWO MINOR, non-blocking defects, both in its sole integrity mechanism (the self-count): a self-referential magnitude blind spot and a null-sensitive expected key.

## Amendments

| id | class | charge | location | defect (with evidence) | required edit |
|---|---|---|---|---|---|
| A-E3-COUNT-KEY | MINOR (non-blocking) | E3 | §Capture spec step 4 (FIRST ACTION count query) | Expected value is `$select=count(license_id)&$where=ward = 44`, but the comparator is a CSV ROW count (= count(*) over the same filter). If any ward-44 row has a null `license_id`, EXPECTED < rows and a faithful capture false-triggers ROW-DELTA-STOP. The scout pinned no license_id-null statement, so null-freedom is unestablished. | Use `$select=count(*)&$where=ward = 44` (aligns the expected with the row-count comparator), or record BOTH count(*) and count(license_id) and designate count(*) as the acceptance comparator. |
| A-E3-MAGNITUDE-GUARD | MINOR (non-blocking) | E3 | §Capture spec step 4 / §Acceptance (CAPTURE-CLEAN) | The count-then-capture check is self-referential: it catches pagination drop/dup/truncation but not a wrong/empty filter result (a 0-row or grossly-wrong `ward = 44` would be self-consistent and pass CAPTURE-CLEAN on an empty file). The gate's "independent" re-run is the SAME query, so it shares the blind spot; no scout-pinned ward-44 magnitude exists to anchor it. | Add a non-empty/plausibility guard: require `0 < EXPECTED-WARD44-COUNT ≤ count(ward)=48,888`, record that band in the census, and have the gate assert the deliverable is non-empty and its row count falls inside the band in addition to equalling the recorded count. |

## Per-charge disposition
- CHARGE-ATTR-CAP-E3-LICENSES-v1 — **DISPATCH-READY-WITH-AMENDMENTS**. L1/L3/L4/L5 PASS; L2 PASS on mechanics with the two MINOR amendments above (A-E3-COUNT-KEY, A-E3-MAGNITUDE-GUARD). Both concern the E3 self-count integrity mechanism; neither blocks a literal run, but both should be folded before dispatch because they govern the only magnitude check the charge has.
- CHARGE-ATTR-CAP-E6E7-ELMS-v1 — **DISPATCH-READY**. All five lenses PASS. Residuals only (directory-sha wording, per-stream `query_template` cell, CSV title-quoting, cap tightness), each of which a literal seat resolves without a defect.

## Review discipline
Only `attribution/reviews/judge-verdict-cap-leg3.md` was written. No seat launched; no network probe; no git write; no deletion; no charge, dispatch, manifest, capture or log artifact modified. All verification used local reads, `sha256sum`, `git rev-parse`, and directory listings against on-disk files; the spot-check budget (5 of 5) is declared in the header. No cost figures appear in this verdict.

## What passed without amendment (both charges)
- Both charge sha256 pins reproduced exactly from disk (SC1, SC2).
- Both scout-manifest pins verified (SC3, SC4); E3 facts read back verbatim; E6/E7 headline facts corroborated.
- E3 select list (22 cols) is a pinned subset of manifest A's 37-field list; `$order=:id` load-bearing and inline; retry policy bounded.
- E6E7 turn cap 70 fits the ~43-fetch-turn workload with the burn-rate valve; checkpoint/resume surface names the resume point; E7 hard values (130/367/1035/123/140) all scout-pinned and mechanically checkable; attachment checks correctly non-gated with a gated zero-bytes rule.
- Both boundaries airtight (E3: no normalization/geocoding/join; E6E7: no title parsing/developer extraction, links-only); both A0 baselines present.
- Two seats disjoint (verified: no pre-existing e3/e6/e7 outputs), GOAT cmd lane, session persisted, cwd bound in-charge, non-`---` first byte, own source-manifest files (no shared append).

DISPATCH-READY-WITH-AMENDMENTS
