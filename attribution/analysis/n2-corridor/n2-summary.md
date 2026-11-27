# N2 corridor readout — axis and re-cut of gated pin-level artifacts

status: COMPLETE
charge: attribution/CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md
charge_sha256: 6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a
basis: facts only (R-B3); no inference beyond the four declared corridor classes.
[SS] caveat: corridor classes derive from the 2026 stage-8 situs snapshot (parcel-addresses-stage8.csv); year-of-address is not asserted, so a class reflects today's address, not necessarily the address at deed/permit/onset year.

## 1. Corridor axis

Pin-grain: one row per distinct pin10; full 18,187-row address universe classified.

| class | pins | share of 5,133 |
|---|---:|---:|
| CORRIDOR-COMMERCIAL | 745 | 0.145139 |
| RESIDENTIAL-STREET | 2170 | 0.422755 |
| OTHER | 2196 | 0.427820 |
| UNCLASSIFIABLE-ADDRESS | 22 | 0.004286 |
| TOTAL | 5133 | 1.000000 |

Row-grain cross-check (all 18,187 address rows, bidirectional):

| row class | rows |
|---|---:|
| CORRIDOR-COMMERCIAL | 2022 |
| RESIDENTIAL-STREET | 7358 |
| OTHER | 8741 |
| UNCLASSIFIABLE-ADDRESS | 66 |
| TOTAL | 18187 |

Strip-rule distribution (tokens after the final street suffix):

| post-suffix token count | address rows |
|---|---:|
| POST-0 | 4777 |
| POST-1 | 13209 |
| POST-2 | 135 |
| POST-3 | 0 (EMPTY) |
| NO-SUFFIX | 66 |
| POST-4+ (4 or more) | 0 (EMPTY) |
| post-suffix rows total | 13344 |
| blank property_address rows | 1 |

- multi-row pins (>1 address row): 1051 (measured; matches charge 1,051).
- commercial-precedence wins on multi-row pins: 106; winning-street census across all commercial pins: BELMONT AVE 161, HALSTED ST 146, CLARK ST 248, SOUTHPORT AVE 190.
- commercial won despite a residential segment present: 4 pins; despite an OTHER segment present: 5 pins.
- row-grain UNCLASSIFIABLE-ADDRESS: 66; pin-grain UNCLASSIFIABLE-ADDRESS: 22.
- OTHER = extracted segment valid but matching neither the 4 commercial nor the 16 residential canonical strings.

## 2. Deeds by corridor (841 wave-1 rows; 0 blank recorded_dates)

Cell counts and consideration-presence rate (presence = non-blank consideration cell, never imputed):

| corridor | 1985-1989 | 1990-1999 | 2000-2009 | 2010-2019 | 2020-2026 |
|---|---:|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 11 | 12 | 21 | 22 | 2 |
| RESIDENTIAL-STREET | 28 | 56 | 40 | 84 | 44 |
| OTHER | 45 | 112 | 123 | 146 | 95 |
| UNCLASSIFIABLE-ADDRESS | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) |

Consideration-presence rate per cell (present / rows; EMPTY when the cell has no rows):

| corridor | 1985-1989 | 1990-1999 | 2000-2009 | 2010-2019 | 2020-2026 |
|---|---:|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 11/11 = 1.000000 | 12/12 = 1.000000 | 18/21 = 0.857143 | 17/22 = 0.772727 | 2/2 = 1.000000 |
| RESIDENTIAL-STREET | 28/28 = 1.000000 | 56/56 = 1.000000 | 32/40 = 0.800000 | 65/84 = 0.773810 | 33/44 = 0.750000 |
| OTHER | 45/45 = 1.000000 | 112/112 = 1.000000 | 94/123 = 0.764228 | 102/146 = 0.698630 | 78/95 = 0.821053 |
| UNCLASSIFIABLE-ADDRESS | EMPTY | EMPTY | EMPTY | EMPTY | EMPTY |

Consideration presence by corridor (present / rows; rate):

- CORRIDOR-COMMERCIAL: 60/68 = 0.882353
- RESIDENTIAL-STREET: 214/252 = 0.849206
- OTHER: 431/521 = 0.827255
- UNCLASSIFIABLE-ADDRESS: EMPTY (null denominator)

Row identity: row_id 1..841 in wave-1 source order; (pin10, doc_number, key_ordinal) unique; the (pin10, doc_number) multiset is conserved exactly (650 distinct pairs, 191 repeats).

## 3. Wrecking by corridor (509 BRIDGE-BASIS)

| corridor | 509-basis rows | 2006-2008 band | 2012-2015 band | outside both bands |
|---|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 61 | 10 | 12 | 39 |
| RESIDENTIAL-STREET | 234 | 66 | 64 | 104 |
| OTHER | 212 | 53 | 72 | 87 |
| UNCLASSIFIABLE-ADDRESS | 2 | 1 | 0 (EMPTY) | 1 |
| TOTAL | 509 | 130 | 148 | 231 |

- Facts from the cell table: 2006-2008 band rows by corridor = CORRIDOR-COMMERCIAL 10, RESIDENTIAL-STREET 66, OTHER 53, UNCLASSIFIABLE-ADDRESS 1; 2012-2015 band rows = CORRIDOR-COMMERCIAL 12, RESIDENTIAL-STREET 64, OTHER 72, UNCLASSIFIABLE-ADDRESS 0.

- The two T13M time bands re-read on this basis: 2006-2008 = 130/512 in T13M memo → 130/509 bridge rows; 2012-2015 = 148/512 → 148/509 bridge rows (computed from bridge issue_year, unretuned).
- ORCHESTRATOR RULING (NQ verdict N2-A9): the 3 T13B token placements (44016=1, 44019=2) are excluded; their pin10s are not enumerable from any named input. Every figure here is 509-BRIDGE-BASIS. 512-vs-509 delta = 3 token permits, minuted here, basis contradiction closed pre-dispatch.

## 4. Renovation onsets by corridor (600 FIRST-YES-PIN rows)

| corridor | 1999 FIRST-SNAPSHOT-ARTIFACT | 2000-2026 OBSERVED | total |
|---|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 12 | 18 | 30 |
| RESIDENTIAL-STREET | 186 | 83 | 269 |
| OTHER | 205 | 96 | 301 |
| UNCLASSIFIABLE-ADDRESS | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) |
| TOTAL | 403 | 197 | 600 |

- Observed-band (2000-2026) onsets by corridor: CORRIDOR-COMMERCIAL 18, RESIDENTIAL-STREET 83, OTHER 96, UNCLASSIFIABLE-ADDRESS 0; first-snapshot band by corridor: CORRIDOR-COMMERCIAL 12, RESIDENTIAL-STREET 186, OTHER 205, UNCLASSIFIABLE-ADDRESS 0.

- 1999 band = condition-censoring marker (series blind pre-1999), NOT a wave peak; never narrated as one.
- The file's 30 ONSET-YEAR rows are its own year roll-up and checksum; they are cited, never re-cut.

## 5. Wrecking to renovation lag by corridor (97 T13L pin10)

Primary = earliest-wrecking convention (`lag_first_yes`); latest-wrecking columns carried alongside, never substituted.

| corridor | LE0 | 1-3 | 4-7 | GT7 | NO-INTERSECTION | rows | sensitivity NONEMPTY |
|---|---:|---:|---:|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 1 | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 4 | 5 | 1 |
| RESIDENTIAL-STREET | 24 | 0 (EMPTY) | 0 (EMPTY) | 1 | 22 | 47 | 25 |
| OTHER | 26 | 0 (EMPTY) | 0 (EMPTY) | 2 | 17 | 45 | 28 |
| UNCLASSIFIABLE-ADDRESS | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) |
| TOTAL | 51 | 0 (EMPTY) | 0 (EMPTY) | 3 | 43 | 97 | 54 |

- Primary distribution reconciles to T13L: LE0=51, 1-3=0, 4-7=0, GT7=3, NO-INTERSECTION=43 (total 97).

## 6. Flip pairs by corridor (192 pairs)

| corridor | pairs | distinct parcels | COMPLETE | other completeness labels |
|---|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 11 | 6 | 1 | 10 |
| RESIDENTIAL-STREET | 59 | 30 | 15 | 44 |
| OTHER | 122 | 51 | 20 | 102 |
| UNCLASSIFIABLE-ADDRESS | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) | 0 (EMPTY) |
| TOTAL | 192 | 87 | 36 | 156 |

- Key = (pin10, d1_doc_number, d2_doc_number); key sets identical to both frozen flip tables (192/192 bidirectional). Flip pairs are tagged by the PARCEL's class only; buyer/seller residence geography is unknown (defect ledger 4).

## 7. Reconciliation and determinism

- Axis: 5,133 pin-grain rows sum across 4 classes = 5,133; row-grain cross-check = 18,187; both bidirectional.
- Deeds: 841/841 rows conserved as (pin10, doc_number) multiset; 0 blank recorded_dates.
- Wrecking: 509/509 bridge permit_id identities conserved; 3-token delta minuted above.
- Onsets: 600/600 = 403 first-snapshot band + 197 observed band; 30 roll-up rows checksum only.
- Lag: 97/97 pin10 conserved; primary buckets sum to 97.
- Flips: 192/192 (pin10,d1,d2) conserved against both frozen sources.
- Determinism: byte-identical re-runs asserted by sha256; see close-N2-corridor.md for measured shas.
- Zero network fetches: all inputs read from disk; no web_fetch, web_search or HTTP tool call.

## 8. EMPTY declarations

Every zero-count corridor cell is marked `0 (EMPTY)` in the tables above; a null result is a result, never dropped. No corridor class was inferred outside the declared four, and no empty cell was back-filled.

Outputs: n2-corridor-axis.csv, n2-deeds-by-corridor.csv, n2-wrecking-by-corridor.csv, n2-onsets-by-corridor.csv, n2-lag-by-corridor.csv, n2-flips-by-corridor.csv.
