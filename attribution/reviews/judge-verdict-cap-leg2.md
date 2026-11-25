# JUDGE VERDICT — CAPTURE LEG 2 (E2 LOBBYIST + E11 FEEDS, pre-dispatch, incremental)

Judge: independent pre-dispatch seat. This file is the ONLY artifact written.
Charges under review (both, verbatim):
- `attribution/captures/CHARGE-ATTR-CAP-E2-LOBBYIST-v1.md` — measured sha256 861b94a6c26e362ea456ea763a8f56d994e85c23a3094c1d151b6bbe136cff11 — MATCHES the mandate pin.
- `attribution/captures/CHARGE-ATTR-CAP-E11-FEEDS-v1.md` — measured sha256 02e49c26604a57c69766b22b0066da1ae29555081c11436e3fcedaf46ec14e5b — MATCHES the mandate pin.
Mandate: `attribution/reviews/judge-prompt-cap-leg2.md`.
Scope discipline: disk-only; NO seat launched; NO network probe; spot-check budget capped at 5 (5 used, declared below); no git write; no deletion; neither charge, nor any dispatch/manifest/capture/log artifact, was modified.
Verdict vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-DISPATCH-READY.
Repo state at review time: STAGED, git HEAD ca5c9474b60e66bdf1ec955edbf8e4a806432962. `attribution/captures/` holds only the four charge files + the completed E1 outputs; NONE of the E2/E11 output files exist yet, so A0 and every acceptance item are judged as SPECIFIED, not executed.
Precedent: `attribution/captures/e1-close.md` — CHARGE-ATTR-CAP-E1-MAILING-v2 (same SHARED RULES / T1 / checkpoint pattern) ran to CAPTURE-CLEAN; read in full as the working example.

## SPOT-CHECKS (disk only; 5 of 5 budget used)
- SC1 E2 charge sha256 = 861b94a6c26e362ea456ea763a8f56d994e85c23a3094c1d151b6bbe136cff11 — MATCH.
- SC2 E11 charge sha256 = 02e49c26604a57c69766b22b0066da1ae29555081c11436e3fcedaf46ec14e5b — MATCH.
- SC3 scout manifest A: sha256 = 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca — MATCH; E2 section reads "PROBED" with the pinned 10-field list, the "NO employer column" note, and count(*) = 9,315.
- SC4 scout manifest C: sha256 = 2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d — MATCH; E11 section reads "PROBED (composite)" with the three feed facts (blockclub RSS 2.0 / suntimes Atom 1.0 / connectcre RSS 2.0) and the Crain's SCOUT-BLOCKED 3×404 trail.
- SC5 first-byte measurement of both charge files (xxd): both begin `23 20 43 48` = `# CHA...` — i.e. the first byte is `#` (0x23), NOT `-`. The non-`---` launcher rule is satisfied for both.
Supporting structural reads (not counted against the budget): `git rev-parse HEAD`; `attribution/captures/` directory listing (disjointness); a repo-wide grep for `e2-lobbyist|e11-*|E2-CAP|E11-*` (only the two charges + this mandate matched — no pre-existing/colliding output); the pinned schema `dossier-2e/slices/source_manifest.csv`.

---

# LENS 1 — EXECUTABILITY

## E2 — CHARGE-ATTR-CAP-E2-LOBBYIST-v1

L1(E2) VERDICT: PASS. Executable as written; turn cap 20 is generous for the stated work; no blocking ambiguity.

- CAP SIZING — PLAUSIBLE (comfortably). The spec is a single-page capture (9,315 rows ≤ $limit=50000 → one request expected). E1-v2 cleared 11 multi-page chunks + census in 8 turns; 20 turns for one page + census + manifest append is ample. PASS.
- ENDPOINT + TEMPLATE — PINNED AND UNAMBIGUOUS. Endpoint `…/resource/p9p7-vfqc.csv`; full `$select` (10 named columns in fixed order), `$order=:id`, `$limit=50000`, `$offset={offset}` all stated inline in §2 (unlike E1-v1, the order clause is IN the execution step, not merely cited). PASS.
- PAGINATION — WELL-DEFINED: increment offset by 50000 until a short page; append streaming. At 9,315 rows a single page is expected; if the source grew, the loop still terminates on the short page. No ambiguity. PASS.
- RETRY — BOUNDED AND EXPLICIT: one retry on 5xx @15s, one more @60s, third failure = STOP-and-report (never a silent partial). PASS.
- BURN-RATE — computable: (usage/pages done) × remaining pages; for a one-page run the projection is trivially within cap. PASS.

## E11 — CHARGE-ATTR-CAP-E11-FEEDS-v1

L1(E11) VERDICT: PASS. Executable; cap 15 plausible; one benign wording tension, no blocking ambiguity.

- CAP SIZING — PLAUSIBLE. Three single-feed GETs + a per-entry CSV + census + manifest. Feed entry counts are small (byte-size of a news feed is modest); 15 turns is ample. PASS. (Residual, non-blocking: entry counts are unbounded by the spec — a pathologically large feed would inflate the CSV write, but the three named feeds are ordinary WordPress/Apollo feeds. Noted, not charged.)
- ENDPOINTS — PINNED: the three feed URLs and their redirect targets are given; raw XML filenames fixed; retry policy bounded (one retry @15s on 5xx; second failure = FEED-FAILED-STOP). PASS.
- "FETCH EACH FEED ONCE" vs RETRY — a wording tension only: §1 says fetch each feed ONCE; §3 authorizes one 5xx retry. The two are reconciled by reading "once" as "do not voluntarily re-fetch on success"; the retry clause governs error handling. No real ambiguity. PASS.
- CWD — bound in-charge ("Every action runs from `/home/greenknight/ward44-model`"). PASS.

---

# LENS 2 — ACCEPTANCE INTEGRITY

## E2 — CHARGE-ATTR-CAP-E2-LOBBYIST-v1

L2(E2) VERDICT: PASS. The 9,315 hard value is mechanically checkable and the stop tokens are well-defined; no internal contradiction.

- HARD VALUE 9,315 — CHECKABLE FROM THE DELIVERABLE ALONE. Row count = line count − 1 header (the census already specifies "chunk/page rows sum == total rows (arithmetic check printed)" and "Total rows; expected 9,315; measured delta verbatim if any"). One page, no chunking. PASS.
- HEADER BYTE-MATCH — checkable: compare the written header to the fixed 10-column `$select` list order. PASS.
- ROW-DELTA-STOP — WELL-DEFINED and two-sided: "any difference from 9,315 → stop, write the measured difference verbatim, deliver nothing else, end." Unambiguous. PASS.
- CHUNK-FAILED-STOP / DECLARED-GAP / CAP-BREACH-STOP — all present with clear triggers. PASS.
- INTERNAL CONSISTENCY — no contradiction: unlike the E1-v1 pin10 defect, E2 attaches no second, conflicting acceptance criterion. The census's distinct-recipient/distinct-lobbyist_id figures are "printed; no analysis," not pass/fail gates. Clean. PASS.

## E11 — CHARGE-ATTR-CAP-E11-FEEDS-v1

L2(E11) VERDICT: PASS ON CHECKABILITY (with the manifest-completeness point deferred to L3). The entry-count equality is a genuine arithmetic check; FEED-FAILED-STOP is well-defined.

- "ENTRY-INVENTORY ROWS == PARSED ENTRY COUNTS PER FEED" — MECHANICALLY CHECKABLE, no interpretation. Counting feed entries is element counting: RSS 2.0 → `<item>`, Atom 1.0 → `<entry>`. The charge already names each feed's format (§Discovery/CITED-SCOUT-FACTS), so the seat knows which element to count; the check is `(#<item>|#<entry>) == (#CSV rows for that source)` per feed. This is arithmetic on the saved XML vs the saved CSV — not a judgment call. PASS.
- CAPTURE-CLEAN — well-formed: all three HTTP 200; XML saved verbatim; per-feed row==entry equality; all four deliverable shas recorded (the census names exactly four deliverable files: 3 XML + 1 CSV); Crain's carried as DECLARED-GAP. Note the "four shas" is self-consistent with the census phrasing — no dangling file. PASS.
- FEED-FAILED-STOP — WELL-DEFINED: "any feed exhausted retries → stop and report with the feed name and error" (never skipped). Two-sided with the retry clause. PASS.
- DECLARED-GAP — reserved for "source-side unreachability not covered above"; Crain's is explicitly pre-assigned to DECLARED-GAP with its scout trail cited by reference (no re-probe) — consistent with the acceptance vocabulary. PASS.
- ONE RESIDUAL, NON-BLOCKING: the per-feed row==entry equality presumes the CSV is built as one row per entry with no drops; the spec says exactly that (§2 "one row per feed entry"). No contradiction. PASS.

---

# LENS 3 — ATTRIBUTION / DATA SAFETY

## E2 — CHARGE-ATTR-CAP-E2-LOBBYIST-v1

L3(E2) VERDICT: PASS. Provenance fully pinned; every citation traces to a verified on-disk artifact; no unpinned claim.

- PINS PRESENT AND VERIFIED: scout manifest A sha256 (SC3) matches the pin in §Discovery basis; the charge's own sha (SC1) matches. The CITED-SCOUT-FACTS (host 200, 10-field list, "NO employer column" measured-from-metadata, count(*) = 9,315, "no PIN/address/ward columns") are all verbatim from the manifest's E2 section — confirmed by read. PASS.
- NO UNPINNED CLAIM: the 10-field select equals the manifest's field list exactly; the "9,315 fits ONE page at $limit=50000" is arithmetic on the pinned count. The charge invents no column and no value. PASS.
- DELIVERABLE-SIDE PROVENANCE: the source-manifest row (`e2-source-manifest.csv`, schema = `dossier-2e/slices/source_manifest.csv`) is specified with ALL 11 schema columns mapped 1:1 — slice_id=E2-CAP, scope=DONOR, dataset_id=p9p7-vfqc, endpoint, query_template (with `$order=:id`), fields, chunk_count=page count, captured_at, file, sha256, row_count. Complete. PASS.
- ONE INHERENT LIMIT (priced, not a defect): 9,315 trusts the source is unchanged since the scout probe (rowsUpdatedAt 1795515620); ROW-DELTA-STOP is the guard. Acceptable.

## E11 — CHARGE-ATTR-CAP-E11-FEEDS-v1

L3(E11) VERDICT: PASS WITH ONE MINOR AMENDMENT (A-E11-MANIFEST-MAP). Feed provenance is pinned and matches disk; the source-manifest row spec leaves 3 of the 11 schema columns unmapped.

- PINS PRESENT AND VERIFIED: scout manifest C sha256 (SC4) matches the pin; the three feed facts (blockclub RSS 2.0, suntimes → rss/index.xml Atom 1.0, connectcre → www.connectcre.com/feed/ RSS 2.0) and the Crain's 3×404 SCOUT-BLOCKED trail are verbatim from the manifest — confirmed by read. PASS.
- CITED-FACTS / DELIVERABLE SHAS: the census requires sha256 of each of the four deliverables (3 XML + 1 CSV) and a per-feed census (HTTP status, final URL after redirect, entry count, CSV rows, channel title verbatim, lastBuildDate/updated verbatim) — all sourced from the saved artifacts, no external claim. PASS.
- REDIRECT FACTS: the "resolves to / redirects to" targets are pinned from the scout (SC4) and are reconcilable against the seat's own final-URL census. PASS.
- A-E11-MANIFEST-MAP (MINOR) — the e11-source-manifest row spec names "ids E11-BLOCKCLUB / E11-SUNTIMES / E11-CONNECTCRE, NEWS scope, endpoint = final URL, fields = entry inventory columns, captured_at, file, sha256, row_count." Against the pinned 11-column schema that leaves THREE columns unmapped — `dataset_id`, `query_template`, `chunk_count` (E2's analogue maps all 11, so this is an E11-only shortfall). A literal seat must guess what goes in those cells, and a downstream gate reading the manifest expects them populated. FIX: state the mapping — e.g. dataset_id = feed host or E11-* slug, query_template = the feed URL, chunk_count = 1 (single GET); or explicitly mark them N/A. Non-blocking but should be fixed before dispatch.

---

# LENS 4 — BOUNDARY

## E2 — CHARGE-ATTR-CAP-E2-LOBBYIST-v1

L4(E2) VERDICT: PASS. The no-interpretation wall is airtight; A0 baseline present.

- NO RECIPIENT ANALYSIS — enforced by construction: §5 "No joining, no filtering by recipient or date, no interpretation, no deduplication." The census asks only for a distinct-`recipient` COUNT and a distinct-`lobbyist_id` COUNT, each explicitly qualified "(printed; no analysis of their contents)," plus a `contribution_date` min/max and an empty-field count per column — all arithmetic, none semantic. There is no instruction anywhere to characterize, rank, or join recipients. PASS.
- FROZEN-RAW DELIVERABLE — §5: "The deliverable is the frozen raw capture + census." PASS.
- ROOM-CLEANUP WALL: SHARED RULES forbid touching anything outside `attribution/captures/` (bar the e2-source-manifest append, itself inside captures/); "Other seats may be live; their workspaces are snapshots, never tidied"; no git commits; no deletions. Airtight. PASS.
- A0 BASELINE PRESENT: §First action requires git HEAD (full sha) + full `git status --short` into `e2-close.md` as the FIRST file action. PASS.

## E11 — CHARGE-ATTR-CAP-E11-FEEDS-v1

L4(E11) VERDICT: PASS. No article bodies, no keyword filtering; A0 present.

- NO ARTICLE BODIES / NO LINK-FOLLOWING: §2 "metadata only — NEVER article bodies"; §4 "no following article links." PASS.
- NO KEYWORD FILTERING / NO CLASSIFICATION: §4 "No interpretation, no keyword filtering, no content classification." The inventory captures only structural feed fields (`source,entry_index,title,link,published,updated`) — titles are recorded as data, not interpreted. PASS.
- CRAIN'S HANDLING RESPECTS THE WALL: carried as DECLARED-GAP with the scout's 3-attempt trail cited by reference; "DO NOT re-probe Crain's." No fabrication, no silent skip. PASS.
- ROOM-CLEANUP WALL: SHARED RULES mirror E2 (only `attribution/captures/` writable, bar the e11-source-manifest append; no git; no deletions; other seats' snapshots never tidied). PASS.
- A0 BASELINE PRESENT: §First action — git HEAD (full sha) + full `git status --short` into `e11-close.md` as the FIRST file action. PASS.

---

# LENS 5 — COORDINATION

L5 VERDICT (both): PASS. The two seats are cleanly disjoint, both bill the GOAT cmd lane with a persisted session, both bind the cwd, and both launch safely (non-`---` first byte).

- TWO SEATS — CONFIRMED: two distinct charge files, each self-declared "the seat prompt body."
- DISJOINT OUTPUT FILES — CONFIRMED, no collision: E2 writes `e2-lobbyist-contributions.csv` / `e2-close.md` / `e2-source-manifest.csv`; E11 writes `e11-blockclub-feed.xml` / `e11-suntimes-feed.xml` / `e11-connectcre-feed.xml` / `e11-feed-entries.csv` / `e11-close.md` / `e11-source-manifest.csv`. Zero shared paths; a repo-wide grep for both families matched only the charges (no pre-existing outputs). Neither touches the completed E1 artifacts. PASS.
- GOAT CMD LANE — both §Cost gate: "GOAT-billed cmd lane." PASS.
- SESSION PERSISTED — both: "session persisted (--no-session prohibited)." PASS.
- CWD BOUND IN-CHARGE — both §Working directory: "Every action runs from `/home/greenknight/ward44-model`" (E1-v2's A-CWD fix folded in; the E1-v1 defect is absent). PASS.
- NON-`---` FIRST BYTE — MEASURED (SC5): both files begin `#` (0x23). The launcher rule (avoid a leading `---` frontmatter block that the arg parser eats → dead $0 launch) is satisfied. Note: both STATUS lines say "begins with a non-`---` text character" — the accurate wording (the E1-v1 A-PREFIX-WORDING fix is carried). PASS.
- BACKGROUND LAUNCH — not stated in either charge; as with E1-v2 this is an orchestrator/convention concern (`cmd -p … > <log>` per seat), not a charge-text defect. Flagged for the launcher, not charged. Acceptable.

---

# OVERALL VERDICT

Both charges are executable, mechanically checkable, provenance-pinned, boundary-clean, and cleanly coordinated; the E1-v2 fixes (in-line `$order=:id`, CWD binding, non-`---` wording) are all carried forward. The ONLY concrete defect found is one MINOR, non-blocking completeness gap in E11's source-manifest row spec (3 of 11 schema columns unmapped). E2 is dispatch-clean as written.

## Amendments

| id | class | charge | location | defect (with evidence) | required edit |
|---|---|---|---|---|---|
| A-E11-MANIFEST-MAP | MINOR (non-blocking) | E11 | §Census, "Source manifest rows appended to e11-source-manifest.csv" | Row spec names slice_id (E11-BLOCKCLUB/SUNTIMES/CONNECTCRE), scope (NEWS), endpoint, fields, captured_at, file, sha256, row_count — but leaves `dataset_id`, `query_template`, `chunk_count` of the pinned 11-column schema (`dossier-2e/slices/source_manifest.csv`) unspecified. E2's analogous row maps all 11, so this is an E11-only shortfall; a literal seat must guess, and the downstream manifest gate expects those cells populated. | Map the three columns explicitly (e.g. dataset_id = feed host/slug, query_template = feed URL, chunk_count = 1) or mark them N/A. |

## Per-charge disposition
- CHARGE-ATTR-CAP-E2-LOBBYIST-v1 — DISPATCH-READY. No amendments. All five lenses PASS.
- CHARGE-ATTR-CAP-E11-FEEDS-v1 — DISPATCH-READY-WITH-AMENDMENTS. One minor amendment (A-E11-MANIFEST-MAP); the other four lenses PASS.

## Review discipline
Only `attribution/reviews/judge-verdict-cap-leg2.md` was written. No seat launched; no network probe; no git write; no deletion; no charge, dispatch, manifest, capture or log artifact modified. All verification used local reads, sha256sum and xxd against on-disk files; the spot-check budget (5 of 5) is declared in the header. No cost figures appear in this verdict.

## What passed without amendment (both charges)
- Both charge sha256 pins reproduced exactly from disk (SC1, SC2).
- Both scout-manifest pins verified (SC3, SC4) and the cited facts read back verbatim.
- E2 hard value 9,315 mechanically checkable; ROW-DELTA-STOP / CHUNK-FAILED-STOP well-defined; select list == manifest field list; manifest row maps all 11 schema columns.
- E11 entry-count equality mechanically checkable (`<item>`/`<entry>` count == CSV rows per source); FEED-FAILED-STOP well-defined; Crain's correctly pre-assigned to DECLARED-GAP with no re-probe.
- Boundaries airtight (E2: no recipient analysis; E11: no article bodies, no keyword filtering); both A0 baselines present.
- Two seats disjoint, GOAT cmd lane, session persisted, cwd bound in-charge, non-`---` first byte measured (SC5).

DISPATCH-READY-WITH-AMENDMENTS


