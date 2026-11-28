# Verdict TJ4 — Judge review of CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md

HEADER VERDICT: SOUND-WITH-AMENDMENTS — NOT DISPATCHABLE as written (all items are text repairs before dispatch; A1–A9 are BLOCKING).

Subject: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
Subject sha256 (verified FIRST ACTION, full): ca4dfae5e8822894f258be4e7494a4e7efaa6bb1f05dd19d6291894b2fa4dfaf — MATCH, review proceeds.

## LANE / BILLING

Brief-mandated lane line (recorded verbatim): cmd lane -> api.commandcode.ai -> GOAT plan. Not OpenRouter, not Nous, not Xiaomi.

Observed lane / metering reality (recorded separately per "record the ACTUAL lane you observe"): this seat runs in opencode with model tencent/hy4-flash, providerID openrouter (opencode session DB `/home/greenknight/.local/share/opencode/opencode.db`, session `ses_de03c86cdffeZHYZFTRmG824IZ`, title "Judge review of CHARGE-ATTR-VP1 capture spec"). The live transcript mirror is `charges/_dispatch/log-TJ4.md` (header "build · tencent/hy4-flash"). No cmd jsonl exists for this session (newest cmd jsonl `0aa2b117-...` last modified 16:25, predating this run) — so cmd-lane `costUsd` is `EMPTY: no cmd session transcript was written for this session`. Bounded ambiguity, both readings with evidence, recorded here and not silently resolved: (a) brief/cmd-GOAT reading — mandated lane line and the cmd-jsonl metering surface in NQ/FOLD precedent; (b) observed reading — OpenRouter session DB with the figures below. Neither reading is discarded.

## PINS READ / DECLARED ABSENCES

Pins re-derived at disk this pass (full sha256sum, never tuned):
- Subject charge `ca4dfae5...4dfaf` MATCH.
- Frozen input 1 `attribution/analysis/n2-corridor/n2-corridor-axis.csv` = `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79` MATCH. Census: 5,133 distinct pin10 data rows (classes CORRIDOR-COMMERCIAL 745, RESIDENTIAL-STREET 2,170, OTHER 2,196, UNCLASSIFIABLE-ADDRESS 22); a leading `# [SS]` comment line precedes the header.
- Frozen input 2 `attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv` = `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697` MATCH. Census: 841 data rows, 122 distinct pin10 and 122 distinct pin14 (the charge's "122 deed-corpus parcels" is an EXACT anchor), consideration non-blank 705 / blank 136; non-arms-length deed classes present (QUIT CLAIM DEED 148, TRUSTEES DEED 139, DEED IN TRUST 93, etc.).
- Extended surface `attribution/captures/e14-commval-ward-universe.csv`: 1,553 data rows, 775 distinct keypin, 803 distinct `pins`; keypin is hyphenated 18-char (e.g. `14-20-104-023-0000`), NOT 8/10/14-digit; 84 rows share a (keypin, year) pair with another row (max 4 per pair); only years 2021 and 2024.
- Extended surface `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`: block-group grain (`geoid`,`tract`,`block_group`) carrying both `mean_market_value` and `mean_certified_value` plus `mean_mailed_certified_ratio`/`mean_effective_rate` — confirms the assessed-vs-market confusion risk is live on both surfaces.
- Charge fixed figures: "reachable window back to at least 2000" (target, declared), "Cap 150", "122 deed-corpus parcels" (verified EXACT).

Declared absences (not read, by protocol): verdict-TA4.md and verdict-TE4.md (forbidden), every verdict-TA/TE/TJ prior panel, every sibling body file. No charge was edited. No network fetches were made. No prior-panel verdict was consulted. `git status` containment: the only file authored by this seat is `attribution/reviews/verdict-TJ4.md`; unrelated pre-existing untracked files (including sibling `verdict-TA4.md`) were left untouched.

## METERING

- Meter turns (T1): turns≈23/60 at close (measured: 23 assistant messages in session `ses_de03c86cdffeZHYZFTRmG824IZ` at last read; was ≈20 at pre-write analysis; 1 user message).
- Measured cost (observed OpenRouter session DB): `cost = 0.006836689` USD at close (session-level sum, session `ses_de03c86cdffeZHYZFTRmG824IZ`; tokens_in 57,530 / tokens_out 11,582); pre-write read was `0.004550529` (tokens_in 54,769 / tokens_out 3,833) — the delta is the verdict-file write. cmd-lane costUsd: EMPTY (reason above). No estimates.

---

## Axis A — Executability — CONDITIONAL FAIL (A1 BLOCKING)

- What resolves: both frozen inputs pin path + full sha and both re-measure MATCH (5,133-pin axis; 122-pin/841-row deed corpus). PIN grain is declared ("PIN grain") and the aspiration "1990-2026 where the source offers it" with a 2000-year target is declared. The fallback's license-line discipline is present.
- FAIL-1 (BLOCKING, A1): the SOURCE LADDER names datasets but no host, URL, dataset identifier, format, or size ceiling — the FOLD-T-panel F2 genre defect ("named datasets without host/URL/dataset-id resolution paths", BLOCKING per charge). The probe is told to "declare the year window" but is NOT required to pin host + resolvable dataset id + size before bulk, so bulk can lawfully proceed against an unresolved source. "Principal-visible in the probe" has no mechanism. A1 adds a resolution row per source and a STOP-until-resolved gate.
- FAIL-2 (folds into A1): no per-file byte ceiling and no named fetch instrument for a "download-heavy" multi-year capture; one large assessed-values file can exhaust the turn/context budget before the probe completes. FOLD-Z2P F8 (HEAD/curl --max-filesize enforcement) is not ported.
- No fetch was needed for this review; all figures re-derived from on-disk CSVs with the pinned interpreter.

## Axis B — Spec completeness — FAIL AS WRITTEN (A2, A3, A4 BLOCKING)

- Reachable-window declaration (A2): "declares the reachable year window" never defines the window as a pinned numeric pair, nor whether it is per-source or pooled. The falsifier "window changed post-hoc without dated amendment" is one-sided — it cannot fire on a window declared but not honored, or honored but never declared, and names no field to compare. A2 pins (first_year,last_year) per source in the probe header and makes the close's panel year set equal it exactly, both directions.
- Assessed-vs-market basis (A3): DEFECT LEDGER 1 correctly names "Assessed value ≠ market value; reassessment-cycle sawtooth," but the discipline lives only in the ledger, not in the artifact. "township-year basis noted" is prose. Both extended surfaces carry market and certified columns side-by-side (e14 `finalmarketvalue` vs certified fields; e22 `mean_market_value` vs `mean_certified_value`) — the RV-fold F6 class ("labels in upstream artifacts are not definitions") is live. A3 binds a `value_basis = ASSESSED-CERTIFIED-NOT-MARKET` column, township-year, reassessment flag, and sawtooth header to every value row.
- Arms-length flag discipline (A4): "arms-length flag as published" pins no column. At disk the frozen wave-1 file has NO arms-length or multisale field; the only non-arms-length evidence is `doc_type_result`/`doc_type_normalized` (QUIT CLAIM 148, TRUSTEES 139, DEED IN TRUST 93) and `doc_class`. The seat must invent the mapping, which then cannot be audited as "verbatim, never reclassified." A4 requires the probe to enumerate the published flag columns and their vocabularies and the panel to carry a `*_flag_source` column naming them.
- These three are operational as written only in intent; as text they are not executable without seat invention.

## Axis C — Acceptance falsifiability — FAIL AS WRITTEN (A5, A6, A9 BLOCKING)

- Panel conservation (A5): "every axis PIN present for every year ... OR an unmatched reason; FALSIFIER: any silent PIN-year" catches only missing cells. It does not catch an orphan panel PIN outside the 5,133 axis set, does not pin the anchor count, and states no row-count equation. A5 adds row_count = 5,133 × n_years − Σ(empty cells), the `EMPTY: <reason>` form for every missing cell, and a bidirectional key-set check.
- Wave-1 consideration cross-check (A6): "matched/unmatched/delta census, bidirectional; FALSIFIER: absorbed delta" leaves the match key, the delta tolerance, and "absorbed" undefined. Measured at disk: 136 of 841 wave-1 rows have blank consideration and MUST be enumerated (not dropped), and 122 pin10 anchors the universe. A6 pins the key, the three-set census (MATCHED / CAPTURED-ONLY / WAVE1-ONLY) summing to the union, the 136-row blank bucket, a cents tolerance, and a FAIL for any unexplained nonzero delta or count gap either way.
- Determinism ("byte-identical re-runs ... FALSIFIER: sha drift") is mechanical in intent but never requires the baseline sha to be recorded in the close — harden inside A2 (probe byte-stability) and A5 (baseline recorded).
- Chunk-log / no-foreign-host (A9): "chunk-log sha recorded and unchanged at gate; no foreign host" defines neither the chunk-log schema/origin nor the allowed-host allowlist. This is a FETCH charge, so the NO-FETCH precedent form does not apply, but the allowed hosts (Assessor host, Clerk host, licensed third-party) must be named or "foreign" is undecidable. A9 supplies the allowlist and chunk-log columns.
- Probe-precedes-bulk falsifier is sentence-level; made mechanical by A2.

## Axis D — Risk & defect coverage — GOOD BONES, TWO GAPS (A3, A4, A7 BLOCKING)

- Ledger 1 (sawtooth), 2 (non-arms-length), 3 (pre-digital depth/1990s partial), and 4 (PIN-format drift) are exactly the right four risk classes — genuine, not decorative.
- Gap 1 (A7): PIN normalization is deferred to the seat ("rule recorded in the close") — the N2-A1 defect class (rule described, never given, seat invents the most error-prone step). Worse, the declared drift set "8/10/14-digit" is wrong at disk: e14 keypin is hyphenated 18-char (1,553 rows), the frozen axis is 10-digit, the deed corpus is 10- and 14-digit. And the PIN×year panel ignores that e14 has 84 duplicated (keypin,year) pairs (max 4) — no within-year consolidation rule exists (RV-fold F2 class). A7 pins the normalization rule verbatim, the format census, and the duplicate-consolidation rule.
- Gap 2 (A3/A4): ledger items 1 and 2 name the risk but bind nothing to the artifact (see Axis B). Ledger 3's "partial" depth has no `EMPTY: <reason>` reporting rule; folded into A2/A5.
- No new computation (appreciation) is attempted — non-goal is correctly owned elsewhere.

## Axis E — Cost/token discipline — CAP PLAUSIBLE, NOT ENFORCEABLE (A10 BLOCKING)

- Cap 150 for a multi-year, multi-file download-heavy capture is plausible in turn count (probe + two derived panels + 122-parcel cross-check + close; downloads are few tool calls, flash tier). The measured judge pass over two charges, four precedents, and four CSV censuses cost $0.0046 in 20 turns — well inside the hypothetical seat budget. No UNSOUND cost finding.
- But the cap is decorative as written: no planned-vs-actual table, no per-leg sub-budget, no SPLIT-leg stop rule when a leg exceeds its share (FOLD-Z3 F2 class), and — because A1 leaves file size unbounded — no ceiling that can actually stop a huge download. "PINS 1-7 identical in force to T13R" is the by-reference pin defect class (RV-fold F4 / N1-A1, third instance). A10 inlines PINS 1–7 and adds a FIXED-cap planned-vs-actual table with a stop rule; the per-file byte ceiling comes from A1.

## Axis F — Scope discipline — FAIL AS WRITTEN (A8, A10 BLOCKING)

- Paths AND shas: both frozen inputs are pinned by full path + sha and both re-measure MATCH (good); "122 deed-corpus parcels" and the 5,133-pin axis are consistent with disk. No false anchor found — this is why the verdict is SOUND-WITH-AMENDMENTS, not UNSOUND.
- By-reference pins (A10): "PINS 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1" is the repeated by-reference class — every load-bearing rule a seat must follow must be frozen inline by path+sha or verbatim text in the charge.
- No-citywide bar (A8): "ward-44 universe only" appears once (analysis item 2) as intent only. Assessor/Clerk files are citywide by nature; the bar binds neither the fetch route nor the written artifacts, and there is no gate FAIL on a citywide group-by or an out-of-universe row (FOLD-Z2P F4 / FOLD-Z3 F10 require the bar to bind the RECOMMENDED ROUTE and the artifacts, not just claims). A8 adds an enforceable no-citywide acceptance line.
- R1-adjacent classes checked: wrong-grain/basis-naming (F1/F6 → A3), keypin→pin10 derivation and within-year consolidation (F2 → A7), by-reference shas (F4 → A10), operational fetch/determinism form (F5 → A9). All four land.

---

## Amendments (exact text, why, replacement — patch-ready)

**A1 (BLOCKING — source-ladder resolution; §SOURCE LADDER).** Exact text to change:
```
- PRIMARY: Cook County Assessor open-data assessed-value archive
  (multi-year PIN-level files); Cook County recorded sales file
  1990-2026.
- FALLBACK: Clerk recorded-documents sales extract; any third-party
  archive ONLY with license line recorded and principal-visible in
  the probe.
```
Why: no host, URL, dataset id, format, or byte ceiling; FOLD-T F2 (BLOCKING) — bulk is not STOP-gated on resolution, so it can proceed against an unresolved source; "principal-visible" has no mechanism; no fetch instrument or size enforcement for a download-heavy cap. Replacement:
```
- PRIMARY (resolution rows, all required before bulk): (a) Assessor
  open-data assessed-values archive — host FQDN, dataset id/slug, file
  format, per-year byte ceiling, earliest/latest published year; (b)
  Cook County recorded sales file 1990-2026 — host FQDN, dataset id/slug,
  format, byte ceiling. FALLBACK: Clerk recorded-documents sales extract
  — host FQDN, dataset id/slug, format, byte ceiling; any third-party
  archive ONLY with the exact license string and attribution recorded in
  the probe receipt header (principal-visible = the probe file is a named
  deliverable and that header is part of it). BULK IS STOPPED until every
  resolution row is filled in vp1-source-probe.md and the chunk-log has a
  row per source recording host + dataset id + bytes + sha256. Fetch only
  via a named instrument with a HEAD pre-check and a --max-filesize byte
  ceiling equal to the declared per-file ceiling; an oversize file is an
  OPEN with EMPTY: <reason>, never a silent truncation.
```

**A2 (BLOCKING — reachable-window operational form; §SOURCE LADDER grain-check bullet + §ACCEPTANCE probe/panel lines).** Exact text to change:
```
- GRAIN CHECK IN PROBE: PIN grain with YEAR coverage back to at least
  2000; if the deepest open series starts later, the probe declares
  the reachable window and bulk proceeds on that declared window
  (shallower depth remains a named OPEN, never silently narrowed).
```
Why: "reachable window" is not a pinned numeric pair, its scope (per source vs pooled) is unnamed, and the falsifier is one-sided. Replacement:
```
- GRAIN CHECK IN PROBE: canonical key = pin10 (see PIN normalization,
  defect ledger 4). For each source the probe prints a pinned integer
  pair REACHABLE_WINDOW = (first_year, last_year) in its header; the
  target is YEAR coverage back to at least 2000, and if the deepest open
  series starts later the pair records the actual first_year with a
  dated reason and a named OPEN (shallower depth is never silently
  narrowed). The close's panel year set must EQUAL each declared window
  exactly: a year outside the declared window, or a declared year absent
  without an EMPTY: <reason> cell, is a FAIL; a post-hoc window change
  requires a dated amendment recording old -> new in the close. The probe
  is byte-stable: its sha256 is recorded in the close and a re-run must
  reproduce it exactly (sha drift = FAIL).
```

**A3 (BLOCKING — assessed-vs-market basis carry; §ANALYSIS item 2 + §DEFECT LEDGER item 1).** Exact text to change:
```
2. vp1-assessed-panel.csv: PIN × year → certified/assessed value (as
   published, township-year basis noted), ward-44 universe only.
```
Why: the sawtooth/assessed-not-market fact lives only in the ledger; both extended surfaces carry market and certified columns adjacently, so an unlabeled value row launders an assessed figure into a market figure (RV-fold F6 class). Replacement:
```
2. vp1-assessed-panel.csv: PIN(pin10) × year -> certified/assessed value
   (as published), ward-44 universe only. Every value row carries
   value_basis = ASSESSED-CERTIFIED-NOT-MARKET, township_year, and a
   reassessment_cycle flag as published; the file header restates that
   assessed value is not market value and that reassessment-cycle
   sawtooth is a basis fact, and carries the [SS] situs caveat from the
   frozen axis. Any value row lacking the basis label or township-year
   basis = FAIL.
```

**A4 (BLOCKING — arms-length flag field mapping; §ANALYSIS item 3 + §DEFECT LEDGER item 2).** Exact text to change:
```
3. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type,
   arms-length flag as published (multisale/quit-claim flags carried
   verbatim, never reclassified).
```
Why: no column is pinned; at disk the frozen wave-1 file has no arms-length/multisale field — the non-arms-length evidence is in doc_type_result / doc_type_normalized (QUIT CLAIM DEED 148, TRUSTEES DEED 139, DEED IN TRUST 93 measured) and doc_class. A "flag as published" the seat invents cannot be audited as verbatim. Replacement:
```
3. vp1-sales-panel.csv: PIN(pin10) × transfer date -> sale price, deed
   type, and the published non-arms-length evidence carried VERBATIM,
   never reclassified. The probe enumerates the exact published columns
   present in the captured source (on the frozen wave-1 corpus:
   doc_type_result, doc_type_normalized, doc_class, plus any
   arms-length/multisale flag column the captured source actually
   publishes) with each column's value vocabulary; the panel reproduces
   those values unchanged and adds arms_length_flag_source naming the
   column each value came from. A synthesized or reclassified flag, or
   a source column not enumerated in the probe = FAIL.
```

**A5 (BLOCKING — panel conservation census; §ACCEPTANCE panel-conservation line).** Exact text to change:
```
- [ ] Panel conservation: every axis PIN present for every year in the
      reachable window OR an unmatched reason; FALSIFIER: any silent
      PIN-year.
```
Why: checks only missing cells; no anchor count, no orphan-PIN check, no row-count equation. Replacement:
```
- [ ] Panel conservation: the assessed panel's PIN key set = the 5,133
      distinct pin10 of the frozen n2-corridor-axis.csv (measured) and
      its year set = the declared REACHABLE_WINDOW; row_count must equal
      5,133 × n_years − (number of EMPTY cells). Every cell is either a
      published value or EMPTY: <reason> (no silent PIN-year); no panel
      PIN lies outside the axis set. FALSIFIER: any count gap, any orphan
      PIN, or any missing cell without an EMPTY reason, in either
      direction; baseline row_count and sha256 recorded in the close and
      reproduced on re-run.
```

**A6 (BLOCKING — wave-1 consideration cross-check; §ANALYSIS item 4 + §ACCEPTANCE cross-check line).** Exact text to change:
```
4. Cross-check: captured sales vs wave-1 consideration on the 122
   deed-corpus parcels (matched/unmatched/delta census, bidirectional).
```
and
```
- [ ] Sales cross-check vs wave-1 consideration enumerated
      bidirectionally. FALSIFIER: absorbed delta.
```
Why: key, tolerance and "absorbed" undefined; 136/841 frozen deed rows have blank consideration and must be enumerated, not silently dropped; 122 pin10 is the exact anchor. Replacement for item 4:
```
4. Cross-check: for each of the 122 deed-corpus pin10 (measured), match
   captured sales to wave-1 consideration on key (pin10, recorded_date
   parsed to ISO date, doc_number where published). Emit three sets —
   MATCHED (both sides), CAPTURED-ONLY, WAVE1-ONLY — whose counts sum to
   the union, plus a DELTA table for matched pairs whose parsed
   consideration differs after stripping $ and commas (exact to cents).
   The 136 wave-1 rows with blank consideration (705 non-blank of 841)
   go to an UNMATCHED-BLANK-CONSIDERATION bucket, never dropped.
```
and for the acceptance line:
```
- [ ] Sales cross-check enumerated bidirectionally: MATCHED +
      CAPTURED-ONLY + WAVE1-ONLY = union, and the 122-pin anchor and
      136 blank-consideration bucket reconcile exactly. FALSIFIER: any
      nonzero delta without a recorded reason (an absorbed delta), or
      any count gap in either direction.
```

**A7 (BLOCKING — PIN normalization + within-year consolidation; §DEFECT LEDGER item 4).** Exact text to change:
```
4. PIN format drift across source years (8/10/14-digit) handled by an
   explicit normalization rule recorded in the close.
```
Why: the rule is deferred to the seat (N2-A1 class) and the declared drift set is wrong at disk — e14 keypin is hyphenated 18-char (1,553 rows), frozen axis is 10-digit, deed corpus is 10/14-digit; e14 also has 84 duplicated (keypin,year) pairs (max 4), which a PIN×year panel must consolidate by a named rule (RV-fold F2 class). Replacement:
```
4. PIN normalization (pinned here, not deferred): canonical key = pin10
   (10 digits). From a hyphenated keypin strip '-' and take the first 10
   digits (e.g. 14-20-104-023-0000 -> 1420104002); from pin14 take the
   first 10 digits; an 8-digit PIN is left-zero-padded to 10. The probe
   records a per-source PIN-format count census and the close reproduces
   it; the frozen axis has a leading '#' comment line that the reader
   must skip (5,133 data rows, not 5,134). Where multiple source rows
   share a (pin10, year) — measured 84 such keypin-year pairs on e14,
   max 4 rows — the panel keeps ONE row per (pin10, year): component
   fields (units/area) are summed and the certified value is the
   published township-year matched row, with all source rows and their
   basis flags listed in a duplication census (RV-fold F2 paired-pool
   rule). Any un-consolidated duplicate or un-normalized key = FAIL.
   Pre-digital depth may be partial (ledger 3): every unavailable slot
   is EMPTY: <reason>, never papered.
```

**A8 (BLOCKING — enforceable no-citywide bar; append to §ACCEPTANCE).** Exact text to change (append after the chunk-log acceptance line):
```
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.
```
Why: "ward-44 universe only" is stated once as intent; the assessor/clerk sources are citywide, and no gate FAIL binds the bar to the fetch route or the saved artifacts (FOLD-Z2P F4 / FOLD-Z3 F10). Replacement: same line unchanged, then append:
```
- [ ] No-citywide bar: every derived CSV is filtered to the ward-44 PIN
      universe (the 5,133 pin10 of the frozen axis, with an explicit
      ward-44 membership rule for captured sales); any citywide
      group-by, any aggregate computed before the ward-44 filter, and
      any row outside the ward-44 set in a deliverable = gate FAIL. The
      bar binds the recommended fetch route and the artifacts on disk,
      not only claims; server-side-filtered queries are permitted when
      the filter predicate is named in the chunk-log. FALSIFIER: any
      out-of-universe row or citywide aggregate at disk.
```

**A9 (BLOCKING — chunk-log / allowed-host operational form; §ACCEPTANCE chunk-log line).** Exact text to change:
```
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.
```
Why: chunk-log origin and schema undefined and "foreign" undecidable — this is a FETCH charge where the allowed hosts must be named (the NO-FETCH precedent form is not applicable). Replacement:
```
- [ ] Chunk-log and allowed hosts: allowed hosts = the Assessor host,
      the Clerk host, and any licensed third-party host whose license
      line is recorded in the probe receipt — all others are foreign.
      The chunk-log is an append-only CSV with columns (timestamp, host,
      URL, dataset_id, bytes, sha256, status, reason); every fetch
      attempt, including retries and failures, is a row. Its sha256 is
      recorded at gate and at close and must be identical. FALSIFIER:
      any host outside the allowlist, any fetch without a chunk-log row,
      or any chunk-log sha change.
```

**A10 (BLOCKING — inline PINS + cap operational form; §PINS).** Exact text to change:
```
PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 150 (download-heavy).
```
Why: by-reference pins are the repeated RV-fold F4 / N1-A1 defect class; cap 150 is a single fixed number with no planned-vs-actual table, no per-leg sub-budget, no SPLIT-leg stop rule (FOLD-Z3 F2), and no byte ceiling that can stop a download (A1). Replacement:
```
PINS (inlined verbatim, no by-reference): session persisted; costUsd
measured at gate and recorded in the close; absolute paths only — never
trust a CLI default model id or path; verify every frozen sha first and
STOP on any mismatch; write only the named deliverables under
captures/value-panel-v1/; never rm/delete and never commit; seat
self-reports carry zero weight (gate re-measures at disk). Tiering:
flash tier. FIXED cap 150 turns (download-heavy) with a planned-vs-
actual table per leg — probe / assessed bulk / sales bulk / wave-1
cross-check / close — and a stop rule: a leg that exceeds its planned
share halts and reports EMPTY: <reason> for unfinished slots rather
than borrowing from another leg; total turns and costUsd are both
recorded at gate and close; per-file byte ceilings from the source
ladder (A1) are part of the budget.
```

## WHAT IS SOUND (no change needed)

- Correct frozen-input discipline: both shas pinned by full path + full sha and both re-measure MATCH; the 122-deed-parcel and 5,133-pin anchors are true at disk — no false anchor, which is why this is SOUND-WITH-AMENDMENTS rather than UNSOUND.
- Correct intent and single-homing: probe before bulk, reuse of the frozen wave-1 consideration as the cross-check (no new fetch for it), non-goals (no appreciation, no tax bills, no narrative) airtight, four risk classes correctly identified.
- Determinism and bidirectional-census intent are present (hardened by A2/A5/A6), and the license-line discipline on third-party archives is correctly stated.
- Cap 150 is plausible in magnitude; only its enforceability is defective.

## Closing

Judge verdict: SOUND-WITH-AMENDMENTS. NOT DISPATCHABLE as written; dispatch only after A1–A9 (BLOCKING) and A10 are applied and the charge is re-pinned. All items are text repairs before dispatch — no activation-side conditions, no gate-script legs, no route change. This seat did not edit the subject, did not read any forbidden verdict, and made no fetches. Write-first observed: all sections were written to disk before this closing and the marker is appended last.

JUDGE-COMPLETE
