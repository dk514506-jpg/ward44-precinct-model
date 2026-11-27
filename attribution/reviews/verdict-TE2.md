# VERDICT — Seat TE2 (engineer, primary angle: mechanical executability; pairwise second to TA2)

S1 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md`
S1 charge sha256 (verified FIRST ACTION): `90ba6ddabaaea33fb7d9bd30e88501ff2a69a08868bb2ac64bc30a2891cee45d` — FULL sha MATCH to the brief, review proceeds.
Blindness honored: no verdict-TA/TE/TJ (prior panel) read; the only sibling file read is `verdict-TA2.md` (pairwise protocol input); charge NOT edited. Convention precedents read read-only: `verdict-NQ.md`, `FOLD-T-panel.md`.

## HEADER VERDICT

**SOUND-WITH-AMENDMENTS** — I concur with TA2's blocking set A1–A5 and add three engineer amendments of my own (TE-1 BLOCKING, TE-2, TE-3). The probe's fetch discipline and probe-vs-capture boundary are genuine, and the endpoint-discovery problem the charge seems to pose is already solved at disk (the working OData filter forms are literally on disk in `e6e7-source-manifest.csv`). What is NOT yet mechanical: the 5MB abort is not realizable as written by any fetch instrument the charge names (it names none), the 40-request budget is not unambiguously countable (aborted/retry accounting unnamed), the chunk-log's "sha of response header" option is a dead alternative on this lane, and Q3's sample-selection rule lets the seat choose its own evidence. Not dispatchable until A1–A5 + TE-1..TE-3 land.

## LANE / BILLING (verbatim per brief)

cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.

## METERING

T1 turns≈10/80 at verdict authoring (measured from this seat's session ledger: assistant-role records = 10). Session persisted. Measured `usage.costUsd` from this seat's persisted cmd session ledger (`~/.commandcode/projects/home-greenknight-ward44-model/4933afd6-1686-4834-af77-a62b56b4950b.jsonl`, `"costUsd"` records summed, no estimates): **9 records, $0.0256334** measured at last read before verdict write (verdict-file write adds ≤1 further record; figure re-stated exact in close).

## METHOD (pairwise + disk)

Pairwise protocol: read `verdict-TA2.md` first, then disk-verified its load-bearing claims before responding per finding. All re-measured this pass with `~/miniconda/bin/python` + `sha256sum`, no network:

- Subject charge sha verified FIRST ACTION: full 64-hex MATCH (above).
- **e6e7-source-manifest.csv** sha `a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6` MATCH — **7 data rows** (TA2 cites 5 of them; immaterial), each with `endpoint` + `query_template`: the EXACT working OData filters are on disk — `filingSponsorId eq '1628D550-6CF3-ED11-A7C6-001DD804FC2B'` → 130; `sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.')` → 367; `controllingBody eq 'Committee on Zoning, Landmarks and Building Standards'` → 1035.
- **e6-attachment-links.csv** sha `23244f67d19038eb30aeefaff745f77509ad781c8cf4a5db5ee74d88705dba26` MATCH — 1006 rows, schema `recordNumber,fileName,attachmentType,path`, ALL 1006 paths resolve to the single host `occprodstoragev1.blob.core.usgovcloudapi.net` (measured: 1 distinct netloc).
- **e7-matters-filed.csv** sha `b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba` MATCH — 130 rows, `fileYear` 2023–2026 (0 blanks), single `filingSponsor` = `Lawson, Bennett R.` NOTE: the CSV carries **no `filingSponsorId` column** (columns: recordNumber, title, introductionDate, fileYear, status, controllingBody, filingSponsor).
- **e7-matters-sponsored.csv** sha `f9eb2e513bfcf27a24919468b7fcb7f5256a6849bc3661bf7fe418214cc39018` MATCH — 367 rows, `fileYear` 2023–2026.
- **e7-zoning-docket.csv** sha `ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0` MATCH — 1035 rows, `fileYear` min **2010** max 2026, **pre-2010 = 0** (0 blanks), single `controllingBody` (1035).
- **e6-details/*.json** — 318 files (glob count), **0 ward-substring keys** (full recursive scan over ALL 318, not a sample — strengthens TA2's claim). Top-level keys measured: `introductionDate, finalActionDate, actions, timeline, sponsors, attachments, committeReferral, filingSponsorId, legacyRecordNumber, matterCategory, type` etc.
- SponsorId `1628D550-6CF3-ED11-A7C6-001DD804FC2B` **on disk**: `e7-matters-filed.json` `data[0].filingSponsorId`; `e7-persons.json` `personId`; `e7-bodies.json` `members[].personId`; and the manifest E7-FILED `query_template` (row_count 130). TA2's A2 pin resolves — via the raw JSON captures + manifest, NOT the CSV (see pairwise response A2).
- Earliest E6 record: first of the 318 sorted recordnumbers = `O2010-6657` — MATCHES TA2.
- **e6e7-close.md** l.133 verbatim: "total attachment links enumerated: 1006 (into e6-attachment-links.csv; **0 attachment bytes fetched**)" — MATCHES TA2's A6 premise.
- **CHARGE-ATTR-T13R-PINPLACEMENT-v1.md** PINS block l.80–106: 7 numbered self-contained pins (METERING/READ-ORDERING/BATCHING/WRITE-FIRST/TIERING/COST-ACCOUNTING/CONTINUATION) — MATCHES TA2; the by-reference resolution is sound (not the NQ N1-A1 failure mode).
- Stage dir `attribution/captures/z2-policy-probe/` ABSENT (seat creates it) — MATCHES.
- Append targets: repo-root `ledger.md` EXISTS; `attribution/analysis/wave-manifest.csv` header is exactly `slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count` — MATCHES TA2's A9 schema quote.
- TIF assets (A7 premise): `attribution/captures/tif-pdfs-close.md`, `tif-pdfs-pins.csv`, `dossier-2e/slices/context/slice-i-tif-projects.csv` all EXIST — MATCHES.

No charge edited; no network fetches made (local reads + python only).

---

## PAIRWISE RESPONSES — PER TA2 FINDING

**TA2-A1 (feasibility never operationally defined) — AGREE, BLOCKING.** Verified: charge l.14–21 (objective), l.62–70 (deliverable), l.72–83 (acceptance) contain no verdict vocabulary, no GO/NO-GO threshold, and no acceptance falsifier that fires when the receipt assigns no verdict. The receipt is the deliverable; a receipt that cannot fail is decorative — the estate law applies to the probe's own output. A1's three-value vocabulary (FEASIBLE / FEASIBLE-WINDOWED / INFEASIBLE) is mechanical enough to gate. Concur as blocking.

**TA2-A2 (no ward field; roster not singular; exact counts) — AGREE + EXTEND (precision).** Disk-verified and STRONGER than TA2 stated: 0 ward keys across ALL 318 details (full recursive scan, not sample-only); single sponsor `Lawson, Bennett R.` = 130 (fileYear 2023–2026, 0 blanks). The sponsorId pin resolves — but NOT in `e7-matters-filed.csv`, which has no `filingSponsorId` column; the id lives in `e7-matters-filed.json` (`data[0].filingSponsorId`), `e7-persons.json`, `e7-bodies.json`, and the manifest E7-FILED `query_template` (filter → row_count 130). EXTEND A2's replacement by one citation: the proof-of-record for the sponsorId+130 is the manifest E7-FILED row (path + sha already pinned in A4/A9), with `e7-matters-filed.json` as the raw carrier — so the probe seat reads the right artifact on the first try instead of hunting a column the CSV does not have. Not a dissent: the id value and the =130 figure are both true at disk.

**TA2-A3 (pre-2010 leg first-class; coverage reconciliation) — AGREE, BLOCKING.** Disk-verified exactly: e7-zoning-docket 1035 rows, fileYear min 2010 / max 2026, pre-2010 = 0, 0 blanks; earliest of 318 recordnumbers = O2010-6657. The floor is 2010; 1990–2009 is 20/36 years with zero ELMS coverage measured. The coverage-reconciliation acceptance append is the right two-sided gate. EXTEND with a budget guard via TE-3 below (the ladder is the one open-ended leg that can eat the 40).

**TA2-A4 (citation falsifier contradicts reuse-first) — AGREE, BLOCKING.** Verified as a genuine two-sided contradiction: acceptance l.73–74 demands fetch-row citations while Q3 l.38–39 commands a REUSE FIRST check against a disk artifact — a correct reuse-first answer for Q1/Q2/Q4 (citing the manifest, exactly what the standing reuse-first law and FOLD convergence demand) FAILS the falsifier as written, while a redundant fetch passes. A4's either-citation-form repair is correct. Concur as blocking.

**TA2-A5 (no-citywide bar not enforceable as written) — AGREE, BLOCKING.** Verified: `e7-zoning-docket.csv` is 1035 CITYWIDE rows on disk, and FETCH LAW l.57–58 ("counting rows by filingSponsor is permitted as a factual attribute count") names no artifact and no sponsorId — as written it licenses a group-by over the citywide docket, which is precisely what the principal's 2026-11-27 directive bars. The pinned-surface repair (E7-FILED 130 / E7-SPONSORED 367 / named filters; citywide group-by = gate FAIL; server-side-filtered queries permitted) matches both the Z1 ruling and the manifest's proven filter forms. Enforceable once pinned: the gate can test any receipt figure against its named surface. Concur as blocking.

**TA2-A6 (attachment text-layer unknown + blob host) — AGREE + EXTEND.** Verified: close l.133 "0 attachment bytes fetched" verbatim; all 1006 links on the single Azure host (1 distinct netloc measured). The text-layer question is the largest unmeasured cost driver and Q3 as written does not force a byte-fetch. EXTEND: TA2's amendment says "Q3 MUST byte-fetch 1-2 sample PDFs" but never says WHICH records — the sample selection rule is a separate hole (TE-2 below); a 1-2 sample chosen ad hoc from 318 candidate records is a seat guess, and an era-skewed pick would over-generalize the text-layer conclusion.

**TA2-A7 (instrument boundary) — AGREE.** Verified the TIF/landmark assets exist on disk as cited. The boundary sentence (zoning-map amendments + PD only; TIF/L1 explicitly out) prevents a GO from being read as complete policy history. Concur.

**TA2-A8 (timeline anchor field unpinned) — AGREE.** Verified detail keys: `introductionDate`, `finalActionDate`, `actions`, `timeline` all present top-level; the charge never names which anchors an event. Anchoring silently on introductionDate dates every event at filing, not enactment. Concur; note TE-3 patches the same deliverable sentence as A8 — the two compose (merge instruction given in TE-3).

**TA2-A9 (append targets + reuse inputs) — AGREE.** Verified: `ledger.md` at repo root; `wave-manifest.csv` header matches the quoted schema exactly. Precision note (no change): the manifest carries 7 data rows, TA2 cites 5 — immaterial. The REUSE INPUTS declaration is what makes Q1/Q2/Q4 disk-answerable without a single discovery fetch. Concur.

**No DISSENT findings.** 7 AGREE, 2 AGREE+EXTEND.

---

## OWN ANGLE — EXECUTING THE PROBE AS WRITTEN

I walked the probe as if dispatched, asking the three assigned questions:

**1. Are the bounded-fetch mechanics real (40-request budget, 5MB cap, chunk-log)?**
- **40-request budget: not countable as written.** "Total fetch budget ≤ 40 requests" has no accounting rule: does an ABORTED (>5MB) response consume a unit? Does a RETRY after a 429/timeout consume one or zero? The charge is silent; two seats obey the same text with different totals. The budget becomes mechanical only when counted as chunk-log rows with a status column (TE-1).
- **5MB cap: not realizable as written.** The charge names no fetch instrument. On this lane's default fetch tool, a response cannot be aborted by size before it is returned — there is no pre-persist byte gate. The abort rule is only mechanically real via an instrument that enforces the cap pre-persist (e.g. `curl --max-filesize 5242880`, or a HEAD Content-Length pre-check). Without naming the mechanism, "aborted and recorded" is aspirational, and "streaming bulk is a gate FAIL" has no mechanical trigger. TE-1 names it.
- **chunk-log: one dead option.** "sha of response header or saved sample" — response headers are not exposed by this lane's fetch tool, so the "header" alternative cannot be executed; the seat would guess. The saved-sample sha is the only workable form. Also the chunk-log path is only implied (stage dir), and the row schema has no slot for an ABORTED record. TE-1 pins path, columns, and sha subject.
- Rate limits / session-dependence (brief axis D): LOW risk measured — the known endpoints are keyless public JSON fetched by plain GET in the CLEAN capture (no auth in any `query_template`); no paywall observed on either known host. The residual risk is 429/timeout handling, which folds into the retry-accounting rule of TE-1; pagination/timeout quirks are already defect-ledger item 4.

**2. Is the endpoint discovery path concrete?**
YES — and this is the charge's strongest suit once A9's reuse inputs land. The discovery problem Q1 seems to pose is already solved at disk: `e6e7-source-manifest.csv` carries the endpoint (`api.chicityclerkelms.chicago.gov/matter`) and the EXACT working OData filter forms with their measured yields (filingSponsorId eq → 130; sponsors/any sponsorName eq → 367; controllingBody eq → 1035). Measured state of Q1: ward filter = NO (0 ward keys, 318/318 details); sponsor filter = YES (two proven forms); committee filter = YES (proven); **date-range composition = the single genuinely open sub-question** (no `query_template` on disk combines a date predicate — 2–4 fetches to answer). Zero discovery fetches needed before the open probes.

**3. Does the running-host-ledger rule work as written?**
YES, with one refinement. The receipt is "skeleton first, marker last" (write-first pin), so the ledger exists before any fetch; the gate can mechanically diff every netloc in chunk-log URLs against the receipt's host section — an unnamed host = a fetch without a ledger row = falsifiable. Refinement (folded into TE-1): two hosts are already known at disk (the ELMS API host and the Azure blob host); the ledger should be SEEDED with them at skeleton time rather than "discovering" them on first fetch — otherwise the rule's first invocation is a fiction (the seat already knew the host before fetching).

**Every step a seat would guess (named per role):** (a) the fetch instrument; (b) abort mechanics for >5MB; (c) budget counting for aborted/retry attempts; (d) chunk-log sha subject (header vs sample) + path; (e) Q3's 3–5 sample selection (which records, from which surface); (f) the pre-2010 ladder's budget share; (g) where `filingSponsorId` actually lives (the CSV lacks the column — raw JSON + manifest carry it). (a)–(d) are TE-1, (e) is TE-2, (f) is TE-3, (g) is the A2 precision note above. None is resolvable from the charge text alone today.

---

## AXES (own measurements)

**A. EXECUTABILITY — CONDITIONAL PASS (needs A2, A3, A9 + TE-1, TE-2).** Each of Q1–Q5 is answerable with bounded fetches: Q1 reduces to one open sub-question (date-range composition) with everything else disk-proven; Q2's ELMS floor is disk-measured (2010) leaving the ladder as the open leg; Q3's attachment lists for all 318 records are already on disk (1006 links) so only PDF bytes are new fetches; Q4's counts are exact per named sponsor (not sample rates) once A2's roster branch lands; Q5 is answerable entirely from e6-details on disk. Blocked on the mechanics: TE-1 (budget/abort/chunk-log) and TE-2 (sample rule) are the difference between executing and improvising.

**B. SPEC COMPLETENESS — FAIL AS WRITTEN without A1 (concur TA2); A8 adopted.** No verdict vocabulary, no threshold — the receipt cannot adjudicate its own subject. A1's three-value pre-registered vocabulary is the fix. A8 (anchor field) adopted: the detail schema carries all three candidate dates and the charge names none.

**C. ACCEPTANCE FALSIFIABILITY — PASS IN INTENT, needs A4 (blocking) + TE-1 countability.** With A4's either-form citation rule, every falsifier becomes two-sided. The budget falsifier ("budget breach") is only mechanical after TE-1 (counting rule); the >5MB falsifier ("a bulk artifact") is mechanically checkable at gate by size-scan of the stage dir; the chunk-log-sha falsifier is mechanical as written.

**D. RISK & DEFECT COVERAGE — A6/A7 adopted; TE-1/TE-3 add the two missing mechanical guards.** Ledger items 1–4 are real. Missing: rate-limit/retry accounting (TE-1), the pre-2010 ladder's open-ended budget exposure (TE-3), and the Q3 sample-selection risk (TE-2 — an era-skewed sample would launder "2010s PDFs are scanned" into "the PDFs are scanned").

**E. COST/TOKEN DISCIPLINE — PASS, no cap change.** My independent walk: Q1 2–4 (date composition only), Q2 2–4 ELMS + ladder 5–12, Q3 3–5 PDF byte-fetches (details disk-first), Q4 0–3 (counts reusable; roster resolvable largely from `e7-persons.json`/`e7-bodies.json` at disk), Q5 0 (disk). ≈14–33 typical — inside 40 with headroom IF the ladder is bounded. The charge carries two distinct 40s (the ≤40-request FETCH budget and the 40-turn T1 cap per PINS) — no conflict, but TE-3's budget table labels which 40 each row reports, so the receipt never conflates turns with requests. Estimated expected probe cost well under this seat's judge pass ($0.0256 measured) once the ladder is bounded.

**F. SCOPE DISCIPLINE — PASS WITH A5 (blocking).** The probe-vs-capture boundary is airtight and size/count-enforceable (≤40 requests; >5MB abort; no dataset capture; no timeline; bulk = gate FAIL). The no-citywide bar is NOT enforceable as written (A5 concur) — with A5's pinned surface it becomes mechanically checkable: any receipt figure whose citation resolves to the 1035-row citywide docket as an aggregate = FAIL; any ward-membership claim from titles = FAIL; address-projection = FAIL.

---

## AMENDMENTS (patch-ready against the real file's line wrapping)

**TE-1 (BLOCKING — fetch mechanics: instrument, abort, budget counting, chunk-log schema; §FETCH LAW bullets 2–3).**
Exact text to change: `- BOUNDED: total fetch budget ≤ 40 requests; any single response > 5MB is aborted and recorded (streaming bulk is a gate FAIL — this is a probe, not a capture).` AND `- chunk-log.csv one row per fetch (url, purpose, bytes, sha of response header or saved sample); every probe conclusion cites its fetch rows.`
Why: no fetch instrument is named, so the >5MB abort has no mechanical trigger on this lane (the default fetch tool cannot abort by size pre-persist); the 40-budget is uncountable (aborted/retry units unnamed); "sha of response header" is unobtainable on this lane (headers not exposed) — a dead alternative the seat must guess around; the chunk-log path and an ABORTED row slot are unpinned; and the two already-known hosts should seed the host ledger rather than be "discovered."
Replacement: `- BOUNDED: total fetch budget ≤ 40 requests, counted as chunk-log rows — one unit per HTTP request attempt (an ABORTED response and each RETRY each count one unit). Any single response > 5MB is aborted BEFORE persisting and recorded: fetches are issued only via a mechanism that enforces the byte cap pre-persist (e.g. curl --max-filesize 5242880, or a HEAD Content-Length pre-check before the GET); streaming bulk is a gate FAIL — this is a probe, not a capture. HOST LEDGER SEED: the two hosts already known at disk (api.chicityclerkelms.chicago.gov; occprodstoragev1.blob.core.usgovcloudapi.net) are entered in the receipt's host ledger at skeleton time, before any fetch.` AND `- chunk-log.csv at attribution/captures/z2-policy-probe/chunk-log.csv, one row per fetch with columns url,purpose,status(FETCHED|ABORTED),bytes,sha256_of_saved_sample — the sha is always over the SAVED response sample file on disk (the "response header" alternative is struck: response headers are not exposed on this lane); every probe conclusion cites its fetch rows.`

**TE-2 (Q3 sample-selection rule; §PROBE QUESTIONS Q3; composes with A6).**
Exact text to change: `Record the attachment route (the e6-attachment-links.csv on disk may already carry the link pattern — REUSE FIRST check).`
Why: "a sample of 3-5 ward-44-relevant zoning ordinance records" names no selection rule — which 3–5, drawn from which surface? An ad hoc or era-skewed pick from 318 candidates over-generalizes the text-layer conclusion (A6's central test), and nothing bars the seat from sampling the citywide docket instead of the working filter.
Replacement: `Record the attachment route (the e6-attachment-links.csv on disk may already carry the link pattern — REUSE FIRST check). SAMPLE RULE (mechanical): the sample is selected DISK-FIRST from the on-disk reuse surface (e6-details/*.json + e6-attachment-links.csv — 318 records / 1006 links already enumerated), drawn ONLY from working-filter / sponsor-scoped results, never from the citywide docket; it spans eras (earliest available + latest available + up to 3 middle), each selection recorded in the receipt by recordNumber with its attachment link; only then are the PDFs byte-fetched under the >5MB rule.`

**TE-3 (budget table + pre-2010 ladder sub-budget; §DELIVERABLE; composes with A8 — apply both inserts to the same sentence).**
Exact text to change: `containing: Q1-Q5 answers with evidence, the recommended route for the full policy-timeline capture (endpoint + filter + text route + year coverage + estimated volume + estimated turns/cost for the full capture), the host ledger, the chunk-log sha, and `usage.costUsd`.`
Why: the ≤40-request cap has no live accounting — a seat discovers a breach at close instead of at fetch; TA2 Axis E recommends per-question spend recording but no amendment text carries it; and the pre-2010 source ladder (A3) is the one open-ended leg that can consume the whole budget on unpaged journal archives. Also: the charge carries two distinct 40s (request budget vs 40-turn T1 cap) that the receipt must never conflate.
Replacement: `containing: Q1-Q5 answers with evidence, the recommended route for the full policy-timeline capture (endpoint + filter + text route + year coverage + estimated volume + estimated turns/cost for the full capture + the TIMELINE ANCHOR FIELD per A8), the host ledger, the chunk-log sha, a BUDGET TABLE — per-question fetch spend (Q1-Q5) with the running total against the ≤40-request fetch budget, the pre-2010 source-ladder leg carrying a named sub-budget ≤ 12 of the 40 so an open-ended leg cannot consume the whole budget, and each row labeled FETCH-REQUESTS (never turns; the 40-turn T1 meter is separate) — and `usage.costUsd`.`

---

## WHAT IS SOUND (no change needed)

- The probe-precedes-bulk boundary is genuine and mechanically enforceable by size/count alone; "no dataset capture, no timeline built" is airtight.
- The endpoint problem is already solved at disk — the manifest's `query_template` column carries the exact proven OData filters (130/367/1035), so the probe's fresh fetches concentrate on the genuinely open questions (date composition, pre-2010 ladder, PDF text layer, roster resolution). Reuse-first is not a nicety here; it is the reason the cap 40 has headroom.
- PINS-by-reference resolves to a real self-contained 7-pin block (l.80–106 verified); EMPTY-with-reason discipline present; defect items 1–4 are real failure classes.
- TA2's amendment set is disk-accurate at every load-bearing figure I re-measured (shas, row counts, year floors, host, sponsorId, close line, pins block, append-target paths). The pairwise verification reproduced all of them with zero mismatches — two precision notes only (CSV lacks the filingSponsorId column; manifest has 7 rows not 5), neither touching a conclusion.

## COST / METERING (close)

Session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/4933afd6-1686-4834-af77-a62b56b4950b.jsonl`: measured `usage.costUsd` records summed at verdict-writing time — **9 records, $0.0256334** (no estimates; the verdict-file write adds ≤1 record). Model on the cmd/GOAT lane per brief. T1 turns≈10/80 at authoring (assistant-role records counted from the same ledger), +1 for this write.

JUDGE-COMPLETE
