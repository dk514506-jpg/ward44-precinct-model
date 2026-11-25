# JUDGE-VERDICT-AUGMENT-SUITE-v1 — pre-dispatch review of five staged capture charges

Judge: independent pre-dispatch judge. Date: 2026-11-25. Mode: disk-only, no
network probes, no launches. Spot-check budget: 5 (author pre-computed facts
trusted otherwise).

Under review (all five sha256 verified byte-exact against the dispatch
order — spot-check 1 of 5):
- CHARGE-ATTR-CAP-LOB-CLIENTS-v1.md (0bdca2d0…) — lobbyist-clients full-universe capture, turn cap 20
- CHARGE-ATTR-CAP-GEOCACHE-v1.md (524ebd4b…) — census geocoder cache over cluster addresses, turn cap 15
- CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1.md (2f0d27f3…) — CRS deed/trust top-cluster lanes, turn cap 40
- CHARGE-ATTR-CAP-TIF-PDFS-v1.md (8ed60907…) — TIF attachment PDF capture + text, turn cap 35
- CHARGE-ATTR-CAP-ISBE-FINANCE-v1.md (31b67e7c…) — ISBE campaign disclosure discovery+capture, turn cap 40

Lenses L1–L5 appended incrementally below; per-charge dispositions and the
overall verdict token at the end.

## L1 — EXECUTABILITY

Turn caps verified against each charge's Cost gate: LOB-CLIENTS 20, GEOCACHE 15,
E8-CRS 40, TIF-PDFS 35, ISBE 40 — matches the dispatch order (20/15/40/35/40).

- LOB-CLIENTS: plausible. Count-then-capture (1 count query), 50k-row pages,
  SIZE-GATE-STOP at a 500k projection; a registry of this class is 1–3 pages.
- GEOCACHE: plausible. Expected 1 POST (4,041 lines ≤ the 10k batch limit),
  counted skips, bounded fallback lane (one single-line retry per No_Match),
  then census.
- E8-CRS: plausible. ≤100 PINs at 3 s sequential (honors the manifest-measured
  ≤1 req/s policy), checkpoint every 10 PINs; batch shell per turn supports
  ≥2.5 PINs/turn. Trust follow-ups bounded by what summaries actually reveal.
- TIF-PDFS: plausible. ≤100 PDFs, sequential 1 s spacing, checkpoint every 20;
  extraction + PIN census batchable.
- ISBE: tight-but-plausible. Phase A = 4 query families × ≤3 result pages;
  Phase B = ≤10 committees × (1 detail page + ≤3 PDFs, ≤30 total). Requires
  the browser lane to batch per-committee cycles ("batch shell per turn where
  the browser lane allows"); checkpoint-per-committee with CAP-BREACH-STOP at
  the committee boundary is the protection. Acceptable.

Phase structures bounded: ISBE discovery→capture with a mechanical selection
rule and overflow counting; TIF-PDFS precondition→selection→download→extract→
census with hard caps at every stage; E8 shortfall recorded, never padded.

Cosmetic nits (non-blocking):
1. TIF-PDFS writes one text file per recordNumber; append-vs-overwrite for a
   recordNumber carrying multiple attachments is unspecified (the pins CSV
   keeps per-file traceability, so impact is contained).
2. E8 "latest-doc" fields depend on result-page ordering; the manifest recipe
   (AJAX SortResultByPin with exact column tokens incl. the source-misspelled
   `DateRecorfded`) covers paging/sorting — the summary should record which
   view/sort the latest-doc fields came from.
3. Host tooling (spot-check): pdftotext 24.02.0 present at /usr/bin/pdftotext;
   pypdf absent — the TIF-PDFS fallback branch names `python` (host has
   python3 only), but the primary tool exists so the branch is moot today.

## L2 — ACCEPTANCE INTEGRITY

- LOB-CLIENTS count-then-capture: WELL-DEFINED and stricter than E5 precedent —
  EXPECTED-COUNT recorded with its query URL; magnitude guard 0 < count ≤
  1,000,000; pagination must reproduce the count exactly (ROW-DELTA-STOP, both
  figures verbatim); page sum == total; header byte-match; the gate re-runs
  the count independently (two-source). STOP vocabulary cross-checked against
  CHARGE-ATTR-CAP-E5-PERMITS-v1 — tokens and semantics match verbatim.
- E8 per-lane FAILED semantics: WELL-DEFINED — row_kind=FAILED with named
  blocker, PIN-FAILED per-lane verdicts, other PINs may still complete, never
  silently skipped or re-derived.
- TIF-PDFS per-lane semantics: WELL-DEFINED — kind=BADRESPONSE (non-PDF body
  recorded, never kept as a PDF) and kind=FAILED-with-blocker; acceptance
  explicitly admits "downloaded or explicitly BADRESPONSE/FAILED with
  blockers".
- ISBE YEAR-COVERAGE table: SPECIFIED (every period CAPTURED / NOT-SAVED /
  NOT-OFFERED), but with a vocabulary gap: Phase B bounds downloads to the
  current + 2 prior periods, while index-enumerated periods beyond that window
  ARE offered yet not targeted — no printed state covers them (NOT-OFFERED
  reads as site-side absence). AMENDMENT: add a fourth state (e.g.
  NOT-TARGETED — outside bounded window) or scope the table to the targeted
  window. Census-level, not acceptance-gating; non-blocking.
- GEOCACHE: submitted == derived input count with INPUT-COUNT-DELTA-STOP;
  NO-ADDRESS group skipped-and-counted; expected submissions = 4,041 minus
  rows with empty address_key (counted, not guessed — consistent with the
  close file's 165 all-empty pins collapsed into the single NO-ADDRESS group);
  duplicate cluster_id check == 0; every submitted address lands in the cache
  or the unmatched register. WELL-DEFINED.
- E8 shortfall rule ("fewer than 10 clusters → take what it selects, record
  the shortfall, never padded") — measured-result posture, consistent with
  house style.

## L3 — ATTRIBUTION / DATA SAFETY (pins)

- LOB-CLIENTS: dataset pinned to the skill record AND commit 96ca3d4 (g8p5-y4m5
  10-row targeted slice, sha 4ab44bf5dc676de8 — verified in git history); the
  count-then-capture method is independent of the probe. Portal conventions
  pinned via today's gated E2/E3/E5 passes. PINS SUFFICIENT.
- GEOCACHE: request params (addressFile, benchmark=Public_AR_Current,
  vintage=Census2020_Current, returntype; 10k limit) cited to the skill record;
  response field names are NOT pinned to an on-disk artifact — handled by "map
  them verbatim" + the unmatched register + the off-manifest REPORTED rule.
  Acceptable; RECOMMENDED one-line amendment: print the raw first batch
  response (header line) verbatim in the close file so field-name drift is
  visible at the gate.
- E8: recipe fully pinned to manifest-candidates-B.md §E8 (verified at line
  216: PROBED, measured session-flow table, submitButton trap, 92-char
  anti-forgery tokens, collapse7 trust lane, /Document/Detail free metadata
  carrying grantor/grantee/trust numbers/PIN, the 5-vs-7 doc-count ambiguity,
  images-cost-money). Cadence 3 s sequential complies with the manifest's
  measured ≤1 req/s guidance; the robots/Content-Signal posture
  (ai-train=no, use=reference) is honored by behavior though not restated in
  the charge — cosmetic.
- TIF-PDFS: E6 basis pinned and verified on disk (e6-attachment-links.csv =
  header + exactly 1,006 links, columns recordNumber/fileName/attachmentType/
  path; E6 gate 9d43338 confirms ZERO prior PDF bytes fetched). The "per
  LAWSON-RECORD R2 normalization map" forward pin exists only after the
  LAWSON-RECORD gate — correctly precondition-gated, so no unpinned claim is
  exercised before its artifact exists. PINS SUFFICIENT.
- ISBE: URL shapes (CommitteeDetail.aspx?CommitteeID=<id> "(verified 200)",
  CDPDFViewer session links) are cited to the skill record, not to an on-disk
  artifact — the weakest pin in the suite. Mitigated by design: the browser
  lane verifies at retrieval time, DISCOVERY-EMPTY is a measured outcome, and
  roster rows carry source_url verbatim. ACCEPTABLE-WITH-NOTE: treat
  "(verified 200)" as at-retrieval-time verification, not a pinned constant.
- Staged LAWSON-RECORD charge located: attribution/analysis/
  CHARGE-ATTR-LAWSON-RECORD-v1.md, sha256 93bc33ec88ef… — matches the
  author-supplied prefix exactly.

## L4 — BOUNDARY

- E8: "No ownership conclusions, no beneficial-owner inference, no
  characterization. Grantee strings verbatim." The manifest proves the chain
  is readable; the charge refuses the inference step. AIRTIGHT.
- TIF-PDFS: PIN matches are CANDIDATE PINs (mechanical extraction), never
  asserted assignments; matches ship as columns; no interpretation or
  characterization. AIRTIGHT.
- ISBE: "No donor analysis, no name normalization, no interpretation — capture
  and index only"; off-roster findings REPORTED, never acted on beyond the
  printed rule; the LUCIANO capture is printed as record-symmetry, not
  analysis. AIRTIGHT.
- GEOCACHE: "No join, no precinct assignment, no interpretation" — precinct
  render explicitly deferred to a later map-pipeline consumer. AIRTIGHT.
- Fail-closed preconditions, all mechanical and printed: GEOCACHE
  (cluster_portfolio sha vs close file → PRECONDITION-FAIL-STOP; on-disk sha
  b76b51ee… == close-file record, verified); TIF-PDFS (dealings_map.csv
  existence AND sha vs close-lawson-record.md → PRECONDITION-FAIL-STOP; the
  output dir is absent today, so a premature dispatch fail-closes correctly);
  E8 (same portfolio sha check as its first action). PASS.

## L5 — COORDINATION

- Output trees DISJOINT (verified by filename enumeration): lob-clients-* |
  geocache-* | crs-topclusters/ + crs-* | tif-pdfs/ + tif-pdfs-text/ +
  tif-pdfs-pins.csv + tifpdfs-* | isbe-*. Five distinct source-manifest CSVs.
  No collisions, no shared mutable files.
- Concurrency: FOUR can run concurrently now — LOB-CLIENTS and ISBE (no file
  preconditions), GEOCACHE and E8 (precondition = gated cluster-portfolio,
  already satisfied on disk). TIF-PDFS is PRECONDITION-ORDERED: its input
  (attribution/analysis/lawson-record/dealings_map.csv) does not exist today —
  dispatch strictly after the LAWSON-RECORD run + gate.
- Uniform mechanics verified in all five: GOAT-billed lane, session persisted
  (--no-session prohibited), cd bound to /home/greenknight/ward44-model, seat
  prompt declared to begin with a non-`---` text character, write-first
  cadence, no tidy outside attribution/captures/ except the manifest append,
  no git commits, no deletions, off-manifest findings REPORTED, checkpoints as
  the resume surface.
- AMENDMENT (ISBE): its Cost gate says "GOAT-billed cmd lane" while the
  Discovery basis mandates a REAL-BROWSER seat lane ("no API-pattern seat may
  touch it"). The body is unambiguous, but the cost-gate line is a template
  leftover that could mislead lane assignment — reword to "GOAT-billed
  REAL-BROWSER seat lane, session persisted".
- Dispatch should assign distinct GOAT lanes to the concurrent seats per the
  fan-out rule (referenced in the ISBE charge).

## SPOT-CHECK LEDGER (5/5 used; disk-only; no network probes)

1. sha256 of all five charge files — byte-exact match to the dispatch order.
2. Gated cluster-portfolio: 4,043 lines = header + 4,042 data rows (4,041
   clusters + NO-ADDRESS group); header carries address_key in the
   'MAILSTREET|CITY|ZIP' shape; on-disk sha b76b51ee… == close-cluster-
   portfolio.md record; the close file also pins pin10_cluster_map.csv
   (e0186d2c…). Gate commit 13974e2 verified in history.
3. Tool availability: pdftotext 24.02.0 present at /usr/bin/pdftotext; pypdf
   absent (fallback-only branch; primary tool present).
4. E8 recipe pin: manifest-candidates-B.md §E8 (line 216) = PROBED with the
   full measured session recipe, trust lane, free-metadata proof, the 5-vs-7
   doc-count ambiguity, and images-cost-money — all as the charge cites.
5. E6/LAWSON-RECORD: e6-attachment-links.csv = header + 1,006 links with the
   exact four charged columns; attribution/analysis/lawson-record/ is ABSENT
   (staged-not-run → TIF-PDFS fail-closes today, as designed); staged
   CHARGE-ATTR-LAWSON-RECORD-v1.md sha 93bc33ec88ef… matches; commits 9d43338
   (E6 gate, ZERO PDF bytes fetched to date) and 96ca3d4 (g8p5-y4m5 10-row
   probe, sha 4ab44bf5dc676de8) verified in history.

## PER-CHARGE DISPOSITIONS

- CHARGE-ATTR-CAP-LOB-CLIENTS-v1: DISPATCH-READY. Strongest of the five;
  count-then-capture, two-source gate, magnitude band, and STOP semantics all
  printed and precedented (E5 cross-reference verified verbatim).
- CHARGE-ATTR-CAP-GEOCACHE-v1: DISPATCH-READY. Minor (recommended, one line):
  print the raw first batch response header in the close file (L3 note).
- CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1: DISPATCH-READY. Minor (recommended):
  A0 should also sha-verify pin10_cluster_map.csv (the charge consumes it; the
  sha is already pinned in the close file); summary records which view/sort
  the latest-doc fields came from.
- CHARGE-ATTR-CAP-TIF-PDFS-v1: DISPATCH-READY, PRECONDITION-ORDERED after the
  LAWSON-RECORD dispatch + gate (fail-closed behavior verified today). Minor:
  specify append semantics for multi-attachment recordNumber text files.
- CHARGE-ATTR-CAP-ISBE-FINANCE-v1: DISPATCH-READY-WITH-AMENDMENTS — (a)
  YEAR-COVERAGE vocabulary needs a state for offered-but-outside-window
  periods (or scope the table to the targeted window); (b) reword the cost
  gate to "GOAT-billed REAL-BROWSER seat lane, session persisted".

## OVERALL VERDICT

All five charges are executable, bounded, pinned, boundary-airtight, and
coordination-clean. The suite carries two required print-level amendments
(both ISBE: YEAR-COVERAGE vocabulary; cost-gate lane wording) plus three
recommended minor pins (GEOCACHE raw first response; E8 map-sha at A0 +
latest-doc provenance; TIF-PDFS multi-attachment append semantics). None
require re-staging of method, caps, or targeting rules. Amendment-free charges
may dispatch as staged; ISBE dispatches after its two one-line amendments.

DISPATCH-READY-WITH-AMENDMENTS
