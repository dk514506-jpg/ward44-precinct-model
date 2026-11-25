---
charge_id: CHARGE-ATTR-CLARK-CHARACTERISTICS-v1
subject: Micro-probe — what property-record characteristics explain the 2023
  mailed-value spike ($141.3M / $102.3M) on pins 1420104006/007
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal), chat 2026-11-25 "Stage the micro probe to be
  run via cmd on goat"
addressee: one probe seat via cmd -p --yolo --tools-all (GOAT billing lane;
  --plan mode prohibited in cmd -p per standing lane rule)
status: STAGED — dispatch awaits the principal's explicit order naming this
  launch.
stage: /home/greenknight/ward44-model/attribution/analysis/clark-characteristics/
model: deepseek/deepseek-v4.1-flash
cap: 12 turns
scope: ATTR-CLARK-CHAR
discovery_basis: CHARGE-ATTR-TARGETED-CLARK-v1 gate findings (appeal cases
  22-73-616673, 23-73-922300, 24-73-1250947; reason codes 5 and 3A);
  electoral-ward-modeling skill reference chicago-assessment-ownership-data.md
  (verified ids uzyt-m557, 3723-97qp). CITE, do not re-verify the recipes.

## PRIMARY OBJECTIVE
Determine, from Cook County Assessor public data, what property-record
characteristics (if any) are published that explain or contextualize the
2023 mailed assessment spike on the two Clark Street parcels — or declare,
with a bounded trail, that the public record does not carry the cause.

## FROZEN FACTS (author-measured 2026-11-25; cite, don't re-derive)
- Pins 1420104006 / 1420104007 (full 14201040060000 / 14201040070000),
  3841 / 3839 N Clark St (pin-address mapping per judge-corrected record).
- Assessor appeal record (captured, i-appeals): 2022 class 391 (commercial;
  prior years 241/211/100 vacant), case 23-73-922300: mailed_bldg
  102,339,379 (006) / 141,325,809 (007); certified_bldg 175,258 / 242,023;
  change reason 3A "factual change in your property records". 2022 case
  22-73-616673: mailed 422,294 / 434,534 -> certified 58,629 / 80,849,
  reason 5 "partial occupancy". 2024: no change, reason 22.
- Neighboring-year certified values are $19K-$151K (2018-2025 series).
- The question: WHAT characteristic(s) differ between the 2022 and 2023
  record vintages, or what does the Assessor publish that explains the
  2023 mailed improvement value? The public record may simply not carry
  the cause — a declared gap with a bounded trail is a VALID close.

## LANE 1 — CHARACTERISTICS DATA (bounded discovery + capture)
- Catalog search, DOMAIN-FILTERED to datacatalog.cookcountyil.gov only:
  q='characteristics' (and q='assessor characteristics' if needed); take
  only dataset ids verified on-host via GET
  https://datacatalog.cookcountyil.gov/api/views/<id>.json (name + row
  count + field list). Max 3 catalog searches, max 4 metadata GETs.
- If a serving characteristics dataset exists: capture ALL rows for the
  two pins (any year/vintage columns present — capture them all, never
  only the current vintage; if the source carries one snapshot only,
  record that as a measured limitation). Field list recorded verbatim
  from metadata BEFORE the row capture.
- Known-good reference id 3723-97qp (Parcel Addresses) may be used for
  pin linkage only if a characteristics dataset lacks a pin key.
- OFF-MANIFEST findings are REPORTED in the close, never downloaded.

## LANE 2 — VALUE-VINTAGE CONTEXT (from the already-verified id)
- One aggregate + one row-capture query against uzyt-m557 (Assessed Values
  1999-2026, pin plain 14-char, year field `year`): all rows for the two
  pins, all years, all stage columns the source carries (mailed/certified/
  board if present). Purpose: pin down whether the $141M appears in the
  Assessor's own published values table or only in the appeal record.
- Note the source's known caveat: some year columns may be absent from
  sample rows; field presence from metadata only (standing rule).

## DELIVERABLES (stage directory)
1. characteristics-capture.csv (+ any vintage columns) or a DECLARED-GAP
   record per Lane 1.
2. values-capture-clark.csv (Lane 2).
3. close-clark-characteristics.md — checkpoint cadence (stub first, append
   per lane): every query URL verbatim, field lists, row counts, shas, and
   a FINDING section answering, facts-only: (a) does the public record
   carry pre-correction property characteristics for 2023? (b) what
   differs (if measurable) between the 2022 and 2023 records? (c) if the
   cause is not derivable, the bounded trail + named unblock (e.g., Assessor
   FOIA/records request, or the appeal file itself which is offline paper).

## ACCEPTANCE (each with falsifier)
- A1: every claim cites a retained raw file at disk (query URL recorded in
  the close or query_census.txt); falsifier — claim without a retained file.
- A2: any characteristics capture has its header byte-compared to the
  /api/views metadata field list; falsifier — a missing/extra/reordered
  column unreported.
- A3: Lane 2 output contains rows for BOTH pins across >= the 2018-2026
  window or declares per-year ABSENT-FROM-SOURCE in the close (year-
  coverage rule; none silent); falsifier — a missing year unexplained.
- A4: verdict vocabulary used exactly: CHARACTERISTICS-CAPTURED /
  DECLARED-GAP / VINTAGE-DIFF-FOUND / VINTAGE-DIFF-NONE; falsifier — any
  other or missing verdict.
- A5: facts-only grep (charge-inline list: gentrif, corrupt, pay-to-play,
  kickback, upscale, displac, speculat, patronage, shady, scheme, "tied
  to", "linked to", "bought the") = zero hits across deliverables;
  falsifier — any hit (close-file quotation hit is rescue-fixable).
- A6: close marker "CLARK-CHARACTERISTICS COMPLETE" last line; falsifier —
  absent (cap-killed seat: orchestrator completes as LABELED RESCUE).

## NON-GOALS
- No FOIA filing, no document-image purchase, no re-litigating the appeal
  outcomes, no analysis of the Mangan entity family, no captures beyond the
  two pins.

## RULING CONTEXT (do not reopen)
- Staging law: authored, not launched; dispatch via cmd GOAT lane per the
  principal's lane instruction, --plan mode prohibited.
