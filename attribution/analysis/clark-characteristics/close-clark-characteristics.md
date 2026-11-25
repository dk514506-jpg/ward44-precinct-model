# close-clark-characteristics.md — LABELED RESCUE (orchestrator-authored)

RESCUE LABEL: the seat (clark-characteristics-v1, deepseek-v4.1-flash)
completed Lane 1 discovery (2 domain-filtered catalog searches + 2 metadata
GETs, all retained at disk) then cap-killed at turn 12 before captures and
close. The orchestrator completed both lanes from the seat's retained
discovery and authored this close; every value measured at disk.

charge_id: CHARGE-ATTR-CLARK-CHARACTERISTICS-v1 (contract sha a1302477211d…)
probe_date: 2026-11-25

## VERDICTS
- LANE 1: CHARACTERISTICS-CAPTURED (partial) + DECLARED-GAP (on the cause).
  Serving datasets found on-host (metadata retained: meta-csik-bsws.json,
  meta-x54s-btds.json):
  - `csik-bsws` Assessor - Commercial Valuation Data (2021-present): holds
    EXACTLY ONE record covering both pins — year 2024 only, keypin
    14-20-104-006-0000 with pins "14-20-104-006-0000, 14-20-104-007-0000",
    class 3-91, tot_units 9.0, yearbuilt 2022, property_type_use
    "Multifamily-MidRise (4 to 12 floors)", finalmarketvalue $2,608,000
    (sane). NO 2022 record, NO 2023 record, NO $141M/$102M values — the
    erroneous records are NOT in the current commercial publication.
    (Pin-format note: keypin is DASHED 17-char; a bare-pins query returns
    zero rows — recorded in query_census.txt as a measured trap.)
  - `x54s-btds` Residential Characteristics (1999-present): pins captured
    1999-2019 only (2,364 sq ft two-flat, class 211, built 1896 — stable
    across every year; pin 006 class 241). Coverage ends 2019 for these
    parcels = consistent with the commercial switch; no 2020+ residential
    characteristics exist to diff.
- LANE 2: CAPTURED — values-capture-clark.csv (uzyt-m557, both pins,
  2018-2026, all stage columns).
  KEY FINDING: the erroneous 2023 mailed values PERSIST in the Assessor's
  published values table: pin 007 mailed_bldg 141,325,809 / pin 006
  102,339,379 (2023) are live in the current publication.
  SECOND KEY FINDING: for pin 007 the 2023 BOARD value is 43,505 bldg /
  88,175 tot — the Board of Review reduced the certified $286,693 further
  to $88,175. The REAL correction of the Assessor's error was delivered by
  the BOARD, disguised as a routine appeal reduction. Pin 006 board =
  certified (207,688).

## FINDING (facts-only, answering the charge's question)
(a) The public record carries NO pre-correction property characteristics
    for 2022-2023: the commercial valuation dataset retains only a clean
    2024 record, and the residential series ends 2019. A 2022-vs-2023
    characteristic diff is NOT derivable from published data.
(b) The erroneous 2023 mailed values remain published in uzyt-m557 —
    any consumer computing mailed-minus-certified (as our behavior line
    does) inherits the artifact TODAY, not just historically.
(c) The cause of the spike is not derivable from the public record
    (bounded trail: 3 catalog searches, 4 metadata GETs, 4 row captures,
    all in query_census.txt; both serving characteristics datasets
    captured; no field anywhere carries a cause annotation — reason 3A
    names the correction class only).
(d) NAMED UNBLOCK: the Cook County Assessor's internal property record and
    the 2023 appeal case file (23-73-922300) — reachable via an Assessor
    records request / FOIA; free public APIs are exhausted.
(e) Operational consequence for the behavior line: pin 007's 2023
    certified-stage figure ($141.08M) is an artifact; the board-leg value
    ($88,175) is the sane terminal figure. The top-20 re-issue should
    screen mailed/certified outliers (or use board-leg for 2023 triennial
    corrections).

## GATE RECORD
- A1 PASS: all four query URLs + 2 catalog queries in query_census.txt;
  every claim cites a retained file (catalog-q1/q2, meta-*, characteristics-*.csv
  x2, values-capture-clark.csv, elms/lawson files untouched).
- A2 PASS: characteristics headers byte-match the retained /api/views
  metadata field lists (csik-bsws 76 fields, x54s-btds 44 fields).
- A3 PASS: year coverage printed — residential 1999-2019 CAPTURED (2020+
  ABSENT-FROM-SOURCE for these parcels); commercial: 2024 CAPTURED,
  2021-2023 ABSENT-FROM-SOURCE; uzyt values 2018-2026 CAPTURED (2026
  BOARD_ABSENT, source convention).
- A4 PASS: verdicts from the defined vocabulary (CHARACTERISTICS-CAPTURED,
  DECLARED-GAP, VINTAGE-DIFF-NONE).
- A5 PASS: grep 0 hits across deliverables.
- A6 PASS: marker last line.

CLARK-CHARACTERISTICS COMPLETE
