# VERDICT — Seat TA2 (architect, primary angle: design soundness of the probe)

S1 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md`
S1 charge sha256 (verified FIRST ACTION): `90ba6ddabaaea33fb7d9bd30e88501ff2a69a08868bb2ac64bc30a2891cee45d` — FULL sha MATCH to the brief, review proceeds.
Blindness honored: no verdict-TA/TE/TJ (prior panel) read; no sibling file read; charge NOT edited.

## HEADER VERDICT

**SOUND-WITH-AMENDMENTS** — the probe is executable, its fetch discipline is genuine, and reuse-first is correctly invoked (though only partially applied). But the question set is **mis-weighted against the actual 36-year objective**: it is scoped to "the ward-44 alderman" (singular, present tense) and to a machine-readable record whose real floor I measured at **2010**, leaving over half the 1990–2026 window (the 2010–2026 API leg's *complement*) under-specified. As written, a GO built on Q1–Q5 could authorize a capture that silently narrows 1990→2010 and measures one alderman's tenure as "the ward's policy history." Amendments A1–A5 are BLOCKING; the probe is not dispatchable until they land.

## LANE / BILLING (verbatim per brief)

This seat runs on the **cmd lane → api.commandcode.ai → GOAT plan**. Not OpenRouter, not Nous, not Xiaomi.

## METERING

T1 turns≈8/80 at verdict authoring (read-only disk census + sha re-measurement, batched). Session persisted. Measured `usage.costUsd` from this seat's persisted cmd session ledger (`.commandcode/projects/home-greenknight-ward44-model/ef2243e5-85b6-4197-b94b-ef1a8cb0477d.jsonl`, `"costUsd"` records summed, no estimates): **6 records, $0.0179742** measured at last read before verdict write (verdict-file write adds ≤1 further record).

## METHOD

Judged the charge TEXT, re-measured every on-disk artifact it leans on, and walked the exact disk the probe would touch — because the probe's central premise (what the ELMS record can and cannot do) is **already largely measured at disk** by the CLEAN e6e7 capture (`attribution/captures/e6e7-close.md`). Disk census (all re-measured this pass unless noted):

- **e6e7-source-manifest.csv** sha `a94264ee…faa4e2d6` MATCH (5 rows cited below). **e6-attachment-links.csv** sha `23244f67…705dba26` MATCH (1006 links; schema `recordNumber,fileName,attachmentType,path`; `path` = `occprodstoragev1.blob.core.usgovcloudapi.net/lsmatterattachmentspublic/*.pdf` — a SEPARATE Azure blob host, not `api.chicityclerkelms.chicago.gov`).
- **e7-matters-filed.csv** sha `b65c7cef…34eecfba` MATCH — 130 rows, yearrange **2023–2026**, single filingSponsor = `Lawson, Bennett R.`.
- **e7-matters-sponsored.csv** sha `f9eb2e51…cc39018` MATCH — 367 rows, yearrange **2023–2026**.
- **e7-zoning-docket.csv** sha `ef9e9788…50a759af0` MATCH — 1035 rows, yearrange **2010–2026**, **pre-2010 count = 0** (measured exactly).
- **e6-details/*.json** (318 files) — top-level keys include `introductionDate, finalActionDate, actions, sponsors, attachments, timeline, matterCategory, type, committeReferral`. Recursive scan for any `ward`-substring key across the sample detail: **0 hits**. No ward field exists in the matter schema (list header shows none either).
- PINS-by-reference resolves: `CHARGE-ATTR-T13R-PINPLACEMENT-v1.md` exists on disk and carries **7 numbered, self-contained pins** (METERING/READ-ORDERING/BATCHING/WRITE-FIRST/TIERING/COST-ACCOUNTING/CONTINUATION, l.80–106). This is NOT the NQ N1-A1 failure mode (there the by-reference sha resolved to nothing); here the reference is sound.
- Stage dir `attribution/captures/z2-policy-probe/` does **not** yet exist (seat creates it — normal for a probe).

No charge edited; no network fetches made (local reads + python only).

---

## AXIS A — EXECUTABILITY — CONDITIONAL PASS (needs A2, A3, A9)

- Each of the five questions is individually answerable inside 40 bounded fetches with the endpoint/filter U+already proven by e6e7 (see Axis E). Pins-by-reference resolves (above). Deliverable skeleton/marker discipline is clear.
- **Gap (A2): Q1 pre-supposes a "ward" filter that the schema does not carry.** I measured **0 ward keys** across list header + 318 detail JSONs. Ward-scoped filtering is therefore *impossible*; the only ward proxies are sponsor and committee. Q1 as written ("does it support filtering by ward/sponsor") invites the seat to re-probe a question already answered NO at disk, and its sponsor branch is singular/present-tense ("the ward-44 alderman"). This is the A-axis hole.
- **Gap (A3): Q2's premise is also already measured.** The working record's floor is 2010 (zoning docket pre-2010 = 0; earliest E6 record O2010-6657). The charge says "If the API floor is above 1990, probe whether pre-floor years exist…" — good instinct, but it is one sub-clause for a 20-year (56%) leg, and the probe is not told the on-disk floor so it will re-fetch to rediscover 2010.
- **Minor (A9): append targets unpinned.** "Append a ledger.md row; wave-manifest rows" names no path; the wave-manifest is `attribution/analysis/wave-manifest.csv` (schema `slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count`) and ledger.md is a prose section-append at repo root, not a "row." Seat could look in the wrong place.

## AXIS B — SPEC COMPLETENESS — FAIL AS WRITTEN (A1 BLOCKING; A2, A8)

- **A1 (BLOCKING): "feasibility" is never operationally defined.** The charge returns "a feasibility receipt … the receipt that lets the principal decide" — it names NO verdict vocabulary and NO threshold separating GO from NO-GO. A gate that cannot fail is decorative: without a pre-registered decision rule, the receipt cannot itself adjudicate feasibility; every judgment is deferred to the principal unmeasured. This is the single most important completeness defect and it is squarely in the architect's lane.
- **A2: Q4's volume method is weaker than the source allows and mis-scoped.** "estimate … from probe-sample rates" forces a sampling error the sponsor route does **not** require — the source yields EXACT counts per sponsor (e6e7 got exactly 130 filed and 367 sponsored for one alderman). And "the ward-44 alderman" is singular across a 36-year window that spans a **roster** of aldermen (each with its own filingSponsorId). Q4's volume is off by however many aldermen the probe omits — likely an order of magnitude.
- **A8: timeline granularity (which date) is unpinned.** "date range / earliest dateable row" never says introductionDate vs passage (finalActionDate/actions) vs effectiveDate. The detail carries all three; a policy timeline must anchor on the enactment action, not introduction. A capture that anchors silently on introductionDate would date every event at filing, not at policy change.

## AXIS C — ACCEPTANCE FALSIFIABILITY — PASS IN INTENT, HARDEN (A4 BLOCKING, A3)

- **A4 (BLOCKING): the citation falsifier contradicts reuse-first.** Acceptance: "Every Q1-Q5 answer carries fetch-row citations (or a declared EMPTY: reason). FALSIFIER: a conclusion without a cited fetch." A *correct* reuse-first answer for Q1/Q2/Q4 (citing the on-disk e6e7 manifest, per the standing reuse-first law) would **fail** this falsifier because it cites a disk artifact, not a fetch. The charge demands reuse for Q3 and punishes it elsewhere. This is a genuine internal contradiction and it is two-sided (a good answer is rejected).
- Other falsifiers are mechanical and two-sided in intent (budget breach, >5MB artifact, address-projected ward claim, chunk-log sha drift). Pass in substance.
- **A3 adds the missing two-sided coverage gate:** the recommended route must RECONCILE its measured year coverage to the 1990–2026 objective OR declare the unreachable sub-window as EMPTY — else "route is executable as written" passes while covering only 2010–2026.

## AXIS D — RISK & DEFECT COVERAGE — GOOD BONES, TWO MATERIAL GAPS (A6, A7)

- Ledger items 1–4 are real: API/portal change with probe-date stamp (1); sponsor recall risk (2); paper/microfilm pre-digital (3); pagination/timeout quirks (4). Item 3 half-covers the pre-2010 leg.
- **Gap (A6): the largest capture-cost unknown is unnamed — attachment text extractability.** The e6e7 capture fetched **0 attachment bytes** (measured, close l.133). Nobody has ever confirmed the ordinance PDFs carry a *text layer*. A scanned-image PDF (very common for 2010s-era City records) requires OCR/human reading — a material cost driver entirely absent from both the ledger and Q3, and it sits on the only route that yields the from/to zone pair. Also unnamed: the attachment blob host (`occprodstoragev1.blob.core.usgovcloudapi.net`) is a distinct Azure endpoint whose auth/rate behavior is unprobed.
- **Gap (A7): instrument boundary undeclared.** "rezoning … zoning ordinances" is never bounded against other policy instruments (TIF designations, landmark districts/L1, PD). TIF assets already exist on disk (`tif-pdfs/`, `tif-pdfs-pins.csv`, `dossier-2e/slices/context/slice-i-tif-projects.csv`); L1 is a staged charge. A GO on a "policy timeline" must not be read as "complete policy history" when TIF/landmark instruments are excluded silently.

## AXIS E — COST/TOKEN DISCIPLINE — PASS (no cap change; budget note)

- Cap 40 for 5 questions × bounded fetches is plausible **with headroom**: rough expected spend — Q1 filter probes 3–6, Q2 earliest-date + pre-floor source probes 5–8, Q3 detail 3–5 + PDF byte-fetch 3–5, Q4 sponsor counts 2–4 (+1/alderman if A2 roster enumeration lands, ~5 more), Q5 name scan 0 (detail read). ≈20–30 typical, ~30–35 with roster enumeration. Still inside 40. No cap change; **the receipt should record per-question fetch spend against the 40** so the cap is a live gate, not a post-hoc number, and A2's roster expansion is budgeted, not improvised.

## AXIS F — SCOPE DISCIPLINE — PASS WITH A5 (BLOCKING); probe-vs-capture airtight

- The probe-vs-capture boundary is tight: ≤40 requests, >5MB abort, no dataset capture, no timeline built. Bulk is a declared gate FAIL. Good.
- **A5 (BLOCKING): the no-citywide bar is NOT enforceable as written.** FETCH LAW says "e7 REUSE (metadata only): counting rows by filingSponsor is permitted as a factual attribute count." As phrased this permits a **group-by over the full citywide zoning docket** (e7-zoning-docket, 1035 citywide rows) = a citywide aggregate, and it names no artifact or sponsorId. The principal bar (2026-11-27, "nothing citywide") and the Z1 ruling ("e7 docket is citywide and ward-projection from it is barred") require the reuse surface be pinned to the **already-sponsor-scoped** artifacts (E7-FILED 130 / E7-SPONSORED 367) or to NAMED sponsorId filters — with any group-by over the citywide docket a gate FAIL. Server-side-filtered queries against the citywide index are permitted (that is exactly the CLEAN e6e7 method); the bar is on citywide **aggregation** and address-projection, not on filtered queries. As written, the seat could manufacture a "ward-relevant volume" from the citywide docket and pass.
- **A9: reuse-first inputs undeclared.** Reuse-first is the standing law and applies to Q1/Q2/Q4 as much as Q3, but only Q3 gets a REUSE FIRST check. The on-disk e6/e7 captures (shas below) should be declared reuse INPUTS — the answer-of-record for Q1 endpoint/filter discovery and Q2 floor — so the probe reserves fresh fetches for the genuinely open questions (date-range combination, pre-2010 leg, PDF text layer, multi-alderman roster).

---

## AMENDMENTS (patch-ready against the real file's line wrapping)

**A1 (BLOCKING — operational feasibility definition + GO/NO-GO threshold; §PRIMARY OBJECTIVE + §DELIVERABLE + §ACCEPTANCE).**
Exact text to change: `Determine WHETHER and HOW a ward-44 rezoning timeline (1990-2026, ward-scoped, no citywide projection) can be captured at evidence grade: probe the candidate routes with bounded fetches, measure their filterability and depth, and return a feasibility receipt with a recommended route + a cost/volume estimate for the full capture.`
Why: "feasibility" is used but never defined — no verdict vocabulary, no threshold; the receipt cannot adjudicate, so the GO/NO-GO is deferred unmeasured and the gate is decorative.
Replacement: `Determine WHETHER and HOW a ward-44 rezoning timeline (1990-2026, ward-scoped, no citywide projection) can be captured at evidence grade. The receipt MUST assign exactly one FEASIBILITY VERDICT from a pre-registered vocabulary, with the measured condition that assigns it: (i) FEASIBLE — a ward-scoped route (sponsor/committee filter, NO ward field assumed) covers the full 1990-2026 window, ordinance text is text-extractable (text layer confirmed on sample PDFs), and volume is known as exact sponsor-filtered counts; (ii) FEASIBLE-WINDOWED — the machine-readable route covers only a sub-window (e.g. 2010-2026) and the pre-window leg (1990-2009) requires a NAMED alternative source (Council-journal/archive) with a declared access cost, OR is declared EMPTY: unreachable-digitally; (iii) INFEASIBLE — no ward-scoped route exists and the only remaining path is citywide projection, which is barred. The receipt states which verdict and cites the measured evidence per clause; a receipt that assigns no verdict FAILS.`

**A2 (BLOCKING — multi-alderman roster scoping; §PROBE QUESTIONS Q1 + Q4).**
Exact text to change (Q1): `Q1. WARD-SCOPED QUERY: does the City of Chicago legislation record (Legistar-style API or portal) support filtering by ward/sponsor (e.g., the ward-44 alderman as filing sponsor) AND date range AND committee (Zoning)? Probe the actual filter parameters; record the endpoint, the exact query that worked, and the row count returned.`
Why: measured — the matter schema carries NO ward field (0 ward keys across list header + 318 detail JSONs), so "filter by ward" is answered NO at disk; and "the ward-44 alderman" is singular/present-tense across a 36-year window that spans a ROSTER (on-disk E7-FILED covers only Lawson 2023-2026 = 130 rows; the window 1990-2026 spans multiple aldermen). A single-id probe under-counts by an order of magnitude.
Replacement: `Q1. WARD-SCOPED QUERY (ward field is ABSENT — measured: no ward key in list or 318 detail records; ward-scope = SPONSOR-scope + COMMITTEE): (a) STOP re-probing the ward filter — the on-disk e6e7 manifest is the answer-of-record for the endpoint/filter (E7-FILED filingSponsorId '1628D550-6CF3-ED11-A7C6-001DD804FC2B' = 130; E7-SPONSORED sponsorName 'Lawson, Bennett R.' = 367; E7-ZONING controllingBody 'Committee on Zoning, Landmarks and Building Standards' = 1035 citywide). (b) ENUMERATE the ward-44 alderman ROSTER across 1990-2026 and resolve each alderman's filingSponsorId (reuse the manifest to seed; any historic alderman whose sponsorId cannot be resolved = EMPTY with reason). (c) For EACH resolved alderman, probe the sponsor filter combined with a DATE RANGE (introductionDate ge/le) and record the exact query + row count; report whether sponsor+date+committee compose in one query or require post-filtering.`
Exact text to change (Q4): `Q4. VOLUME: estimate the ward-44 zoning-event count 1990-2026 the full capture would pull (from probe-sample rates; no citywide projection into the receipt's conclusions — a sponsor-attributed count is a factual attribute count, never an address-projected ward claim).`
Why: the source yields EXACT per-sponsor counts; "probe-sample rates" injects error the source does not force; and the volume must SUM across the A2 roster, not one alderman.
Replacement: `Q4. VOLUME: the ward-44 zoning-event count 1990-2026 = the SUM of exact sponsor-filtered counts per resolved roster alderman (each a factual attribute count of that sponsor's filings — PERMITTED; NO rate-projection, NO citywide aggregate, NO address-projected ward claim). Report the per-alderman count table; any alderman with an unresolved sponsorId contributes EMPTY, never a guess. The summed count is labeled SPONSOR-ATTRIBUTED (recall-bounded per A2/defect 2), never "all ward zoning events."`

**A3 (BLOCKING — pre-2010 leg first-class + coverage reconciliation; §PROBE QUESTIONS Q2 + §ACCEPTANCE).**
Exact text to change (Q2): `Q2. DEPTH: how far back does the machine-readable record reach? Probe the earliest dateable row obtainable via the working filter. If the API floor is above 1990, probe whether pre-floor years exist in any machine-readable form (Council journal PDFs, archived legislation lists) and at what access cost (page-level browsing vs bulk).`
Why: the floor is already measured at 2010 (e7-zoning-docket pre-2010 count = 0; earliest E6 record O2010-6657) — 1990-2009 is 20 of 36 years (56%) with zero ELMS coverage. One sub-clause under-weights the hardest, largest leg; a GO could narrow 1990→2010 silently.
Replacement: `Q2. DEPTH (the measured floor is 2010 — e7-zoning-docket min year 2010, pre-2010 count 0; do not re-fetch to rediscover it): (a) confirm the earliest dateable ELMS row via the working filter and record it; (b) treat the 1990-2009 leg as a FIRST-CLASS question with its own source ladder — probe at least ONE machine-readable pre-2010 route (e.g. Council-journal archive index, Legistar legacyRecordNumber bridge) and record its access shape (bulk vs page-level), volume, and whether ordinance text is reachable; (c) if no digital pre-2010 route exists, declare the unreachable sub-window EMPTY: reason and name the physical archive path. THE RECEIPT MUST RECONCILE its measured year coverage to the 1990-2026 objective: either full-span or FEASIBLE-WINDOWED with the exact covered window and the excluded years stated.`
AND append to §ACCEPTANCE: `- [ ] Coverage reconciliation: the recommended route's measured year coverage is stated against the 1990-2026 objective; any excluded sub-window is declared EMPTY with the alternative source named. FALSIFIER: a route whose stated coverage silently omits 1990-2009 (or any sub-window) without an EMPTY declaration.`

**A4 (BLOCKING — acceptance citation contradiction; §ACCEPTANCE first line).**
Exact text to change: `- [ ] Every Q1-Q5 answer carries fetch-row citations (or a declared EMPTY: reason). FALSIFIER: a conclusion without a cited fetch.`
Why: a correct reuse-first answer cites the on-disk e6e7 manifest (disk artifact), not a fetch row — as written that correct answer fails the falsifier, while an unnecessary fetch passes. Contradicts the standing reuse-first law.
Replacement: `- [ ] Every Q1-Q5 answer carries a citation to its evidence of record — EITHER a chunk-log fetch row OR an on-disk artifact (path + sha256), and reuse-first answers cite the disk artifact (e6e7-source-manifest.csv sha a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6 etc.), never a manufactured fetch. FALSIFIER: a conclusion with no citation, or a redundant fetch whose subject the disk already answers.`

**A5 (BLOCKING — no-citywide enforceability; §FETCH LAW e7 reuse clause).**
Exact text to change: `- e7 REUSE (metadata only): counting rows by filingSponsor is permitted as a factual attribute count; ADDRESS-PROJECTING citywide rows to the ward is BARRED (principal directive 2026-11-27) — any ward-membership claim from e7 titles is a gate FAIL.`
Why: as written it permits a group-by over the citywide zoning docket (1035 rows) = a citywide aggregate, names no artifact/sponsorId, and so cannot enforce the principal's "nothing citywide" bar.
Replacement: `- e7 REUSE (metadata only) — PINNED SURFACE: reuse is limited to the already-SPONSOR-SCOPED artifacts E7-FILED (130 rows, sha b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba) and E7-SPONSORED (367 rows, sha f9eb2e513bfcf27a24919468b7fcb7f5256a6849bc3661bf7fe418214cc39018), and to NAMED sponsorId/sponsorName filters. Counting a NAMED sponsor's rows is a factual attribute count (PERMITTED); any group-by/aggregate over the CITYWIDE E7-ZONING docket (1035 rows) or the full matter index is a citywide aggregate = gate FAIL. ADDRESS-PROJECTING citywide rows to the ward is BARRED (principal directive 2026-11-27); any ward-membership claim from e7 titles is a gate FAIL. Server-side-filtered queries against the citywide index (sponsor/committee filter) are PERMITTED — the e6e7 CLEAN capture is the method precedent; the bar is on citywide AGGREGATION and address-projection, not on filtered queries.`

**A6 (defect ledger — attachment text-extractability + blob host; §DEFECT LEDGER append).**
Exact text to change: `4. Legistar pagination/timeout quirks are recorded as probe facts so the capture charge inherits them, not rediscover them.`
Why: the largest capture-cost unknown (PDF text layer) and a second host (Azure blob) are unnamed; e6e7 fetched 0 attachment bytes — text-extractability has never been confirmed, and the from/to zone pair rides entirely on it.
Replacement: same item 4 unchanged, then append: `5. ATTACHMENT TEXT-LAYER UNKNOWN (largest capture-cost risk): the e6e7 capture fetched 0 attachment bytes; no one has confirmed the ordinance PDFs are text-extractable. Q3 MUST byte-fetch 1-2 sample PDFs and record whether a text layer exists; a scanned-image PDF (common for 2010s-era City records) requires OCR/human reading — a material cost the route estimate must carry, EMPTY: not-a-text-layer if scanned. 6. ATTACHMENT HOST: the attachment `path` is a SEPARATE Azure blob host (occprodstoragev1.blob.core.usgovcloudapi.net), distinct from the API host; its auth/rate/persistence behavior is unprobed — append it to the host ledger before the first byte-fetch and record the HTTP status.`

**A7 (defect ledger / NON-GOALS — instrument boundary; §NON-GOALS + §DEFECT LEDGER).**
Exact text to change: `No dataset capture (the full timeline capture is a later charge built on this receipt); no narrative; no ward-membership claims from citywide text; R-B3 binds.`
Why: "policy timeline" is never bounded against non-rezoning policy instruments; TIF/landmark/PD assets already exist on disk, so a GO must not be read as "complete policy history."
Replacement: `No dataset capture (the full timeline capture is a later charge built on this receipt); no narrative; no ward-membership claims from citywide text; R-B3 binds. INSTRUMENT BOUNDARY: this timeline is ZONING-MAP AMENDMENTS + PLANNED-DEVELOPMENT ordinances ONLY; TIF designations, landmark districts (L1), and capital/infrastructure instruments are SEPARATE instrument families (TIF assets already on disk: attribution/captures/tif-pdfs/, tif-pdfs-pins.csv, dossier-2e/slices/context/slice-i-tif-projects.csv; L1 is a staged charge) and are explicitly OUT OF SCOPE for this timeline — the receipt states this boundary so a GO is never read as complete policy history.`

**A8 (SPEC — timeline granularity / anchor date; §PROBE QUESTIONS Q2 answer + §DELIVERABLE).**
Exact text to change: `the recommended route for the full policy-timeline capture (endpoint + filter + text route + year coverage + estimated volume + estimated turns/cost for the full capture)`
Why: which date anchors each event is unpinned; the detail carries introductionDate, finalActionDate, and actions[]/timeline — a timeline anchored silently on introductionDate dates every event at filing, not at policy change.
Replacement: `the recommended route for the full policy-timeline capture (endpoint + filter + text route + year coverage + estimated volume + estimated turns/cost for the full capture + the TIMELINE ANCHOR FIELD). TIMELINE ANCHOR: the event date is the enactment/passage action from the matter detail's actions[]/finalActionDate (NOT introductionDate); the probe records which field the detail exposes and whether it is populated across the sample — a route that can only anchor on introductionDate must declare that limitation.`

**A9 (minor executability — append-target paths + reuse inputs; §DELIVERABLE + new §REUSE INPUTS).**
Exact text to change: `Plus the raw probe artifacts (sample JSON/PDF pages saved under the stage dir, each sha-recorded). Append a ledger.md row; wave-manifest rows.`
Why: append targets unpinned (seat may look in the wrong place); and reuse-first is invoked only for Q3 though it is standing law for Q1/Q2/Q4.
Replacement: `Plus the raw probe artifacts (sample JSON/PDF pages saved under the stage dir, each sha-recorded). Append a section to ledger.md (repo root, prose section-append — not a tabular row) and a row to attribution/analysis/wave-manifest.csv (schema slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count). REUSE INPUTS (read-only, cite by sha; do NOT re-fetch what these already answer): attribution/captures/e6e7-source-manifest.csv (sha a94264ee…faa4e2d6 — endpoint/filter/row-count for Q1) and e6-attachment-links.csv (sha 23244f67…705dba26 — attachment link/shape for Q3); e6-details/*.json (318; schema probe for Q5 + detail fields) and e7-zoning-docket.csv (sha ef9e9788…50a759af0 — the measured 2010 floor for Q2).`

---

## WHAT IS SOUND (no change needed)

- The probe-precedes-bulk discipline is genuine: ≤40 budget, >5MB abort, chunk-log per fetch, no dataset capture, no timeline built — the probe-vs-capture boundary is airtight and enforceable by size/count alone.
- Defect items 1–4 name four real failure classes (API change with date-stamp; sponsor recall risk; paper/microfilm; pagination quirks) — the right bones.
- Reuse-first is correctly invoked for Q3 and the e6 attachment-link pattern is the right reuse target; the charge's instinct to check disk before fetching is exactly right — my amendments extend it, they do not reverse it.
- EMPTY-with-reason discipline and per-answer citation are present; the recommended-route-requires-no-unprobed-step falsifier is the right shape.
- Cap 40 is plausible with headroom (Axis E); PINS-by-reference resolves to a real, self-contained 7-pin block.

## ARCHITECT CLOSING NOTE (design soundness → the GO decision)

The question set is directionally correct but **does not yet de-risk the full capture** in two decisive ways: (1) it treats "the ward-44 alderman" as one entity when the 36-year window spans a roster (A2), and (2) it under-weights the 1990–2009 leg — 56% of the window — which I measured as having **zero** machine-readable ELMS coverage (A3). Fix A1–A5 and a GO will rest on: a defined feasibility verdict, exact summed per-alderman volume, a declared reachable window with the pre-2010 leg resolved-or-EMPTY, disk-backed citations, and a citywide bar that actually bars. Leave them and the probe can return "feasible" from the easy 2010–2026 slice while the principal's actual 1990–2026 ask is half-measured. TIF/landmark (A7) and the PDF text layer (A6) are named so the later narrative and capture-cost estimate cannot launder an incomplete policy history as complete.

JUDGE-COMPLETE
