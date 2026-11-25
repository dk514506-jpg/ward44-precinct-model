# CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1 — CRS deed/trust targeted lanes for top clusters (pure capture, cadence-limited)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Discovery basis (pinned)
- Scout: seat B manifest (`attribution/scout/manifest-candidates-B.md`), E8
  = PROBED: Cook County Clerk's Recordings System at
  `https://crs.cookcountyclerkil.gov` — server-rendered ASP.NET form
  (single `inputField` + anti-forgery token, NO bot wall). Summaries are
  FREE (only document images cost — never purchased). Search by PIN or
  grantor/grantee name. The full cookie-jar + token recipe is documented in
  the scout manifest (FullSearch/AddressSearch → ResultByPin; trust lane
  via collapse7; /Document/Detail exposes grantor/grantee, trust numbers,
  PIN free). Note the recorded 5-vs-7 doc-count ambiguity — treat doc
  counts as measured values, never reconciled.
- Targeting rule (MECHANICAL, printed): from the GATED
  `attribution/analysis/cluster-portfolio/cluster_portfolio.csv` (sha verify
  against its close file FIRST; mismatch = PRECONDITION-FAIL-STOP), take
  the clusters with `pin10_count >= 10`, ranked by pin10_count descending,
  capped at the TOP 10 CLUSTERS. For each selected cluster, enumerate member
  pins from `attribution/analysis/cluster-portfolio/pin10_cluster_map.csv`.
  Hard cap: 100 PINs total. If the >=10 rule selects fewer than 10 clusters,
  take what it selects and record the shortfall (a smaller universe is a
  measured result, never padded).
- One CRS query per PIN (latest-deed search). Trust follow-up: only where a
  deed summary reveals a trust number — then ONE additional query per trust
  number. Never bulk; 3s between requests, sequential.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Per PIN: query CRS by PIN; save the raw result page HTML verbatim to
   `attribution/captures/crs-topclusters/<pin10>.html`; parse NOTHING into
   conclusions — extract to a summary CSV only what the page literally
   carries: `pin10,query_url,doc_count,latest_doc_type,latest_doc_date,
   grantee_verbatim,trust_number_if_any,page_sha256` in
   `attribution/captures/crs-topclusters-summary.csv`.
2. Trust follow-ups (only where trust_number_if_any is non-empty): one
   query per trust number; save raw HTML
   `<pin10>-trust-<trustno>.html`; append summary rows with
   `row_kind=TRUST`.
3. Retry: one retry on 5xx/timeout @15s, one more @60s; third failure =
   PIN marked FAILED in the summary CSV (row_kind=FAILED) — never silently
   skipped, never re-derived. A FAILED PIN is NOT-DONE with the blocker
   named; the charge may still complete other PINs (per-lane verdicts).
4. NO document images purchased or downloaded. Summaries/pages only.
5. No ownership conclusions, no beneficial-owner inference, no
   characterization. Grantee strings verbatim.

## First action (A0 baseline)
Close file (`attribution/captures/crs-topclusters-close.md`): git HEAD +
full `git status --short` + cluster_portfolio sha verification AND
pin10_cluster_map.csv sha verification (RECOMMENDED-1: both inputs sha-
verified at A0 against the gated close) + the selected-cluster list (with
its derivation printed) FIRST. The summary CSV also records which CRS
view/sort each latest-doc field came from (RECOMMENDED-2).

## Checkpoint blocks (after every 10 PINs)
PINs done/total, FAILED count, T1 lines (`usage-turns:`, `usage-estimate:`),
burn-rate CAP-BREACH-STOP at the next PIN boundary.

## Census
- sha256 of the summary CSV + count of saved HTML pages.
- PINs queried / 100 cap; FAILED count with blockers; trust follow-up count.
- doc_count distribution (counts only); rows with trust numbers (count).
- Source manifest row appended to `attribution/captures/crs-source-manifest.csv`
  (schema as `dossier-2e/slices/source_manifest.csv`): row id E8-TOPCLUSTERS,
  scope CRS, dataset_id crs.cookcountyclerkil.gov, endpoint, query_template
  description, fields (summary CSV columns), chunk_count (PINs), captured_at,
  file, sha256, row_count.

## Acceptance (verdict vocabulary)
CRS-CAPTURE-CLEAN (all selected PINs queried or explicitly FAILED-with-
blocker; every summary row carries page_sha256; no image bytes fetched;
census complete) | PRECONDITION-FAIL-STOP | PIN-FAILED (per-lane, named) |
DECLARED-GAP | CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first cadence after every 10 PINs; batch shell per turn (but CRS
requests strictly sequential, 3s spacing); no exploration beyond the named
host and files; do not tidy anything outside attribution/captures/ (except
the source-manifest append); no git commits; no deletions; off-manifest
findings REPORTED, never acted on; checkpoints are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 40.

## AMENDMENT-2 (continuation, 2026-11-25)
- Turn cap raised 40 → 80. First seat cap-killed at 40 with 35/90 pins
  captured (0 FAILED); write-first cadence preserved everything.
- RESUME CONTRACT: resume surface = attribution/captures/crs-topclusters/
  (70 HTML pages) + crs-topclusters-summary.csv (40 rows). FIRST ACTION after
  A0: enumerate pins already present in the summary CSV and verify each by
  its page_sha256 — verified pins are DONE, never re-queried. Continue at
  pin 36 of the selected universe; trust follow-ups only for trust numbers
  not already resolved. All original terms (3s spacing, no images, verbatim
  grantee strings, per-lane FAILED semantics) verbatim.
- Note pinned for the gate: /usr/bin/pdftotext EXISTS on this host (a
  sibling seat's "absent" claim was wrong); irrelevant here (no PDFs on this
  lane) but recorded to stop the myth propagating.
