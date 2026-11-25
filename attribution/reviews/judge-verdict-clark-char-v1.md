JUDGE VERDICT — CHARGE-ATTR-CLARK-CHARACTERISTICS-v1 (light pass)
judge: independent seat (non-deepseek), per attribution/reviews/brief-judge-clark-char-v1.md
date: 2026-11-25
charge read: attribution/CHARGE-ATTR-CLARK-CHARACTERISTICS-v1.md (105 lines, self-contained)

SPOT-VERIFIES (3 of 3 spent, then trust)
- SV1 (disk, appeal record): dossier-2e/dossier-work/i-appeals/work/captures/slice-appeals-assessor-y282-6ig3.csv
  header L1 (25 cols incl. pin,year,class,case_no,mailed_bldg,certified_bldg,reason_code1);
  L841 pin 14201040060000 / 2023 / class 391 / case 23-73-922300 / mailed_bldg 102339379.0 /
  certified_bldg 175258.0 / reason 3A "factual change in your property records"; L893 pin
  14201040070000 / 2023 / case 23-73-922300 / mailed_bldg 141325809.0 / certified_bldg 242023.0 /
  reason 3A; L675+L821 2022 case 22-73-616673 class 391, mailed_tot 422294/434534 ->
  certified_tot 58629/80849, reason 5 "partial occupancy"; L1015+L1231 2024 case 24-73-1250947
  "no change", reason 22. All match brief bullet 1 and charge L29-36. Note: capture carries no
  pre-2022 rows for these two pins (grep of both full pins returned only L675-L1231 rows), so
  charge L31 "prior years 241/211/100 vacant" is a trust item per the brief, not a discrepancy.
- SV2 (uzyt-m557): live GET https://datacatalog.cookcountyil.gov/api/views/uzyt-m557.json
  measured 504 upstream timeout twice this window (measurement, judge fetch proxy). Verified from
  the retained on-host probe dossier-2e/dossier-work/h-histval/probe_uzyt_views.json: L2 id
  "uzyt-m557", L3 name "Assessor - Assessed Values", L62-71 field `pin` text with 14-char
  zero-padded values (L134 smallest "01011000020000", L71 largest "33324000010000"), L141-145
  display name "tax_year" / fieldName "year", stage columns mailed_bldg/land/tot/hie
  (L538/L620/L702/L784), certified_bldg/land/tot/hie (L866/L948/L1030/L1112), board_bldg/land/
  tot/hie (L1194/L1276/L1358/L1440); `year` cachedContents smallest 1999 (L213), largest 2026
  (L150), ~1.86M rows per year 2015-2026 (L152-193). Corroborated by
  dossier-2e/dossier-work/h-histval/source_manifest_histval.csv L2 (captured 1999-2021,
  "23 years, all present"). Matches brief bullet 2: plain 14-char pin, year field `year`.
- SV3 (3723-97qp): live GET measured 504 twice this window (same proxy). Verified on disk:
  attribution/scout/manifest-candidates-A.md L21-22 "HTTP 200 on
  https://datacatalog.cookcountyil.gov/api/views/3723-97qp.json; id `3723-97qp`, name
  `Assessor - Parcel Addresses`", L23-28 18-field list carrying `pin` and `pin10`; corroborated
  by dossier-2e/reviews/judge-slices-stderr.log L180-181 (FIELDS list incl. 'pin','pin10').
  Matches brief bullet 2.

## L1 EXECUTABILITY — PASS
- Budget arithmetic (measurement, from charge scope): Lane 1 = 1-2 catalog searches (cap 3,
  charge L45-47) + 1-2 metadata GETs batched in one command (cap 4, charge L48) + 1 row capture
  for two pins + A2 header byte-compare scripted into the same command (charge L49-53); Lane 2 =
  2 queries against one known id (charge L58-63); close = stub + appends + marker (charge
  L71-77, A6 L95-96). Total ~8-10 tool turns of the 12-turn cap (charge L15) — realistic with
  margin for one retry.
- Failure mode is bounded, not fatal: if both search queries return junk, the 3-search cap binds
  and the seat closes via DECLARED-GAP, which the charge pre-blesses as a valid close (charge
  L38-41, A4 L88-90). The caps convert the only realistic overrun scenario into an in-vocabulary
  close.
- Cap-killed contingency defined: A6 assigns orchestrator LABELED RESCUE (charge L95-96), the
  same pattern executed on the TARGETED-CLARK gate (commit d41ddea).

## L2 BOUNDARY — PASS
- Discovery surface is single-host and capped: Lane 1 search is DOMAIN-FILTERED to
  datacatalog.cookcountyil.gov only (charge L44), max 3 catalog searches and max 4 metadata
  GETs (charge L48), and only ids verified on-host via the metadata GET qualify for capture
  (charge L46-47) — no dataset enters the capture path on a search hit alone.
- Capture is row-bounded, not dataset-bounded: "ALL rows for the two pins" with whatever
  vintage columns exist (charge L49-51), field list verbatim from metadata BEFORE capture
  (charge L52-53); Lane 2 is 2 queries against one already-verified id (charge L58-60).
  3723-97qp is admitted only for pin linkage if a characteristics dataset lacks a pin key
  (charge L54-55) — purpose-bounded, not a third capture lane.
- Off-manifest rule closes the classic drift path: findings REPORTED in the close, never
  downloaded (charge L56) — a surprising dataset costs one paragraph, not disk.
- NON-GOALS foreclose the known drift direction of this thread's lineage: no FOIA, no image
  purchase, no appeal re-litigation, no Mangan entity-family analysis, no captures beyond the
  two pins (charge L98-101). The TARGETED-CLARK gate showed exactly where this trail tends to
  wander (entity tracing), and the charge walls it off by name.
- The pre-blessed DECLARED-GAP close (charge L38-41, L68) releases boundary pressure when
  discovery returns junk: with the caps binding, the in-vocabulary close is available, so
  overrun has no payoff. Writes are confined to the stage directory (charge L13; brief L16
  read-only probe, no writes beyond it).

## L3 ACCEPTANCE — PASS
- All six falsifiers are mechanically checkable from the stage directory + close file without
  re-querying any source: A1 claim<->retained-file (charge L80-81), A2 header byte-compare
  (charge L82-84), A3 year coverage (charge L85-87), A4 exact vocabulary (charge L88-90),
  A5 grep (charge L91-94), A6 marker (charge L95-96).
- A2's ordering is right: the field list is recorded from metadata BEFORE the row capture
  (charge L52-53), so the comparison target exists even when the capture itself fails — the
  falsifier ("missing/extra/reordered column unreported") never depends on a successful capture.
- A3 year-coverage is correctly specified for a snapshot-only source: the OR branch "or
  declares per-year ABSENT-FROM-SOURCE in the close" (charge L86) lets a one-snapshot dataset
  pass by explicit per-year declaration — never by fabrication, never silently — and charge
  L51-52 independently requires the one-snapshot case to be recorded as a measured limitation.
  The window is a lower bound (">=" 2018-2026), which the verified source span 1999-2026
  (SV2) over-satisfies; the 2018 floor matches the frozen neighbor-year series (charge L37).
- A4's four terms map 1:1 onto the charge's outcome space (captured / gap / diff-found /
  diff-none, charge L38-41 + L68), so the falsifier "any other or missing verdict" is a
  genuine either/or check with no ambiguous middle.
- A5's rescue carve-out (close-file quotation hit is rescue-fixable, charge L94) prevents a
  false fail when a source's own strings contain a listed term. A6's cap-kill fallback
  (LABELED RESCUE, charge L95-96) matches the executed precedent (commit d41ddea, verdict
  L46-47).
- No amendment needed; all six are workable as written.

## L4 DATA SAFETY — PASS
- The risk surface for a characteristics capture is not the rows (raw attribute columns) but
  the close's FINDING section, and the charge structures that section as three record-level
  questions with a bounded trail and named unblocks (charge L72-77), facts-only by
  instruction (charge L73).
- A5's facts-only grep (12 patterns, charge-inline, charge L91-94) runs across the
  deliverables — both captures and the close — and covers the interpretive-lens vocabulary
  that has historically leaked into this project's narrative files (gentrif, displac,
  speculat, patronage, scheme, ...).
- Frozen facts are cite-don't-re-derive (charge L20, L28-41), so the seat never re-derives or
  editorializes the $141M anomaly; it only reports which columns/rows exist. Off-manifest
  surprises stay in greppable close text (charge L56).
- Residual, non-gating: A5 is a blocklist, not an allowlist, so novel narrative drift outside
  the 12 patterns is not machine-caught — but the deliverable format (CSV + structured close)
  and the L1 turn budget (~8-10 of 12) leave no room for essay drift, and a judge reads the
  close at the next gate regardless.

## OVERALL VERDICT — DISPATCH-READY
- All four lenses pass with no amendments: L1 executability (~8-10 of 12 turns, pre-blessed
  gap close, cap-kill fallback defined), L2 boundary (single domain, two pins, non-goals that
  name the known drift), L3 acceptance (six workable falsifiers; A3's snapshot-only branch
  correctly specified), L4 data safety (facts-only structure + A5 blocklist adequate for an
  attribute capture).
- Frozen facts survived all three spot-verifies (SV1-SV3); the only trust item found (pre-2022
  class history for the two pins, SV1) is contextual in the charge (L31) and load-bearing for
  no acceptance criterion.
- Operational note, non-gating: datacatalog.cookcountyil.gov returned 504 to two live GETs
  during this judging window (SV2, SV3). The charge's caps plus the pre-blessed DECLARED-GAP
  close bound that failure mode either way, so dispatch-readiness does not depend on host
  uptime at dispatch.

JUDGE VERDICT COMPLETE
