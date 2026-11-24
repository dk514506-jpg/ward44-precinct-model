# STANDBY ADJUDICATOR VERDICT — micro-seat D8 dispute on sale_ratios.csv summary-row alignment

Seat: standby adjudicator for micro-seat D8, CHARGE-2E-SEATD-OWNERSHIP-v1.
Scope: the D8 DISCREPANT routing only (sale_ratios.csv summary-row alignment).
Inputs read: CHARGE-2E-SEATD-OWNERSHIP-v1.md; close-D5.md §3; verification-mechanic.md (D7);
verification-reproduction.md §5/§5.5 (D8); sale_ratios.csv bytes at disk.

## FINDING: D8 UPHELD

(1) The D8 measurement is correct. The summary payload is offset one column
right of the header names on all 15,293 summary rows. The D7 "no data shifted"
declaration and the orchestrator's RESOLVED-DECLARED adjudication in
close-D5.md §3 (mandating header-keyed parsing) are ERRONEOUS and are STRUCK
on this point. The underlying summary statistics are correct; the defect is
serialization against the header, not computation.

(2) REMEDY: (A). Re-emit the 15,293 summary rows with the payload moved one
column LEFT so all rows align to the single 39-column header, the constant
provenance tag staying as the declared unheadered trailing field.

(3) No intended-design reading exists under which slot 27 is deliberately
blank on summary rows. Header slot 27 names summary_sale_events; the summary
rows are the row class that carries that quantity, and the quantity is present
in the payload one column right. A permanently-empty named count column is
not coherent design, and the evidence (type rotation under header-keyed
parsing, §BASIS) rules it out.

## REMEDY (exact, mechanical, executable by a micro-seat)

For each of the 15,293 rows with record_type in (OWNER_SUMMARY,
CLUSTER_SUMMARY), currently 40 fields (indices 0..39):

new_row = old[0:27] + old[28:39] + [''] + [old[39]]

i.e.: copy indices 0..26 unchanged; place old indices 28..38 (event count,
9 cells/mean/median values, note text — 11 fields) into new indices 27..37;
set new index 38 (header slot source_file) to empty string (summary rows
aggregate multiple source rows and carry no single source file); carry old
index 39 (constant 'derived:sale_ratios.csv') into new index 39 as the
unheadered trailing tag. Result: 40 fields = 39 header-aligned + 1 trailing
tag. SALE rows (4,830, 39 fields) are untouched. Re-verify after re-emit:
header 39 fields; every summary row index 27 non-empty; header-keyed parse
yields integer event/cell counts in count slots and the note text in the
nonadditive_note slot on all 15,293 rows. Alternative (B) — renaming header
slots to match the shifted payload — is REJECTED: it would break the
correctly-aligned SALE rows sharing the same header.

## BASIS (evidence verified by this adjudicator at disk, stdlib csv reader)

- Header: 39 fields (indices 0..38); slot 27 = 'summary_sale_events',
  slots 28..36 = cells/mean/median per stage, 37 = 'nonadditive_note',
  38 = 'source_file'.
- Row census: SALE 4,830 at 39 fields; OWNER_SUMMARY 11,635 at 40 fields;
  CLUSTER_SUMMARY 3,658 at 40 fields. Matches the disputed counts.
- Full summary census (15,293 rows): index 27 empty on 15,293/15,293;
  indices 28, 29, 32, 35 integer on 15,293/15,293; index 39 =
  'derived:sale_ratios.csv' on 15,293/15,293. Zero rows satisfy the D7
  reading (populated slot 27 with trailing-only extra field).
- Byte-level row dump: first OWNER_SUMMARY row reads
  idx27='' idx28='1' idx29='1' idx30='4.699462' idx31='4.699462'
  idx32='1' idx33='4.699462' idx34='4.699462' idx35='1' idx36='4.717842'
  idx37='4.717842' idx38='FULL_EVENT_COUNT_PER_OWNER_NONADDITIVE'
  idx39='derived:sale_ratios.csv' — the 12-value payload against header
  slots 27..38, with the note text sitting in the source_file slot.
  SALE-row control: slots 27..37 empty, slot 38 = slice path — aligned.
- Named-owner recompute check: the two owner keys named in the dispute read
  at indices 28..37 exactly '5,5,0.408231,0.372120,5,0.408231,0.372120,4,
  0.401092,0.366804' and '1,1,8.786207,8.786207,1,8.786207,8.786207,0,'',''
  — the +1 reading. Under header-keyed parsing the same bytes present a
  cell count as a mean and leave the event-count slot empty.
- Consequence verified: under mandated header-keyed parsing, summary slot 27
  (event count) is empty on 15,293/15,293 rows and count/mean/median/note
  values rotate one slot left of their names.

## DEFECT-LEDGER entry text

- D6: sale_ratios.csv summary-row serialization offset. All 15,293 summary
  rows (11,635 OWNER_SUMMARY + 3,658 CLUSTER_SUMMARY) carry their 12-value
  payload one column right of the header (index 27 empty; values at 28..39).
  Any consumer parsing summary fields by header name misreads event count,
  per-stage cells/means/medians, note, and source_file. SALE detail rows
  (4,830) are correctly aligned and unaffected. Computed statistics are
  correct; serialization only. Remedy: REMEDY (A) above; struck declarations:
  close-D5.md §3 'no data shifted' sentence and verification-mechanic.md
  RESOLVED-DECLARED 2 on this file. Blast radius: 15,293 summary rows and
  every downstream consumer reading summary fields by header name; no other
  artifact affected.
