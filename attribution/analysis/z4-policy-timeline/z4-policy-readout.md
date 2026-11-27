# Z4 policy readout — ward 44 zoning timeline (2010–2026 ELMS layer)
Status: COMPLETE — skeleton written first; sections appended; closing state carried by close-Z4-policy-timeline.md.
Basis: gated Z3 index (10,898 route occurrences; 5,827 distinct MATTER-KEY), classified per the Z3 declared precedence. Facts only; R-B3 binds. Corridor cross-reference FORBIDDEN here (the axis join is a later charge).

## Basis and standing caveats
- Frozen inputs re-measured at gate; all four sha256 values recorded in the close. The index is the sole analysis corpus; 0 network fetches.
- ZONING-RELATED is Z3's declared-pattern proxy: structured matterCategory '| Title 17' first, title patterns second (TE3-3). It is not a committee-scoped or ordinance-text measure; underclassification is reported, not hidden.
- SPONSOR-ATTRIBUTED: the series counts the two officeholders' filings, not all rezonings in the ward. Third-party-filed zoning matters outside the roster are invisible (DEFECT 1) — carried, never rounded up.
- Capture-date snapshot: PENDING matters may enact later. Determinism is over FIXED inputs only (DEFECT 4).
- Anchor discipline: ENACTED year = finalActionDate year (TIMELINE-ANCHOR); introductionDate is carried alongside, never substituted. 650 rows have finalActionDate == introductionDate as published in the source — verbatim, not a silent default (Z3 close).
- No causal zoning→demolition claim; the T13M bands are context rows only. No upzone/downzone direction mining (needs ordinance text, journal leg). No narrative memo.

## ZONING-RELATED classifier reproduction
Z3 declared precedence re-applied to the frozen index; structured and title-only counts reported separately, delta visible.

| ZONING-BASIS | route occurrences | distinct MATTER-KEY (any row) | distinct MATTER-KEY at survivor |
|---|---|---|---|
| STRUCTURED-MATTERCATEGORY-TITLE-17 | 19 | 12 | 11 |
| TITLE-LIMB-TITLE-17 | 35 | 22 | 22 |
| TRUE total | 54 | 34 | 33 |

- Reproduced exactly against Z3 close §6: structured 19 / title-only 35 / 54 route occurrences; 34 distinct MATTER-KEY with a ZONING-TRUE row. Delta 19 vs 35 is visible, not blended.
- The 12th structured MK, O2023-2075, is a SUPERSEDED row marked REFIL-OF = SO2024-0008918; its survivor SO2024-0008918 is ZONING FALSE / UNCLASSIFIED. It is reported in the refil-of column, not dropped and not counted as a survivor zoning event. Survivor-grain zoning TRUE = 11 + 22 = 33.
- Unclassified: 10,844 route occurrences (Z3 close); at survivor grain 5,794 of 5,827 MATTER-KEY are UNCLASSIFIED, 5,793 have no ZONING-TRUE row on any occurrence. Underclassification is visible (DEFECT 3).

## Classification census (2 x 3, MATTER-KEY grain)
Source: z4-classification-census.csv; per-matter assignment: z4-matter-key-assignment.csv.

| zoning_related | timeline_status | matter_key_n | sponsor_membership_n | filing_sponsor_n | refil_of_n |
|---|---|---|---|---|---|
| TRUE | ENACTED | 23 | 23 | 15 | 0 |
| TRUE | PENDING | 8 | 8 | 4 | 0 |
| TRUE | OTHER | 2 | 2 | 1 | 0 |
| FALSE | ENACTED | 5,621 | 5,621 | 4,995 | 5 |
| FALSE | PENDING | 80 | 80 | 20 | 4 |
| FALSE | OTHER | 93 | 93 | 27 | 0 |
| TOTAL | | 5,827 | 5,827 | 5,062 | 9 |

- All 2 x 3 cells populated; every one of the 5,827 Z3 index MATTER-KEY appears exactly once (5,827 distinct assignments, 0 silent matter, 0 matter in two cells). Census sum = series sum = 5,827.
- Filter delta carried per cell: SPONSOR-MEMBERSHIP 5,827 vs FILING-SPONSOR 5,062 (delta 765). The filing-sponsor route is a subset of sponsor-membership; 5,064 filing route occurrences dedupe to 5,062 MATTER-KEY because two re-filing groups hold two filing rows each.
- Re-filed matters counted once at the survivor; the 9 superseded REFIL-OF rows are reported separately in refil_of_n (5 land in FALSE/ENACTED, 4 in FALSE/PENDING at the survivor cell), never silently dropped.

## Zoning timeline — ENACTED events per year per tenure
ENACTED = FA present; year = finalActionDate year. ZONING TRUE, MATTER-KEY grain. Source: z4-zoning-series.csv.

| FA year | TUNNEY-2003-2023 | LAWSON-2023-2026 | total |
|---|---|---|---|
| 2011 | 2 | 0 | 2 |
| 2012 | 2 | 0 | 2 |
| 2013 | 1 | 0 | 1 |
| 2016 | 2 | 0 | 2 |
| 2021 | 1 | 0 | 1 |
| 2023 | 1 | 2 | 3 |
| 2024 | 0 | 2 | 2 |
| 2025 | 0 | 3 | 3 |
| 2026 | 0 | 7 | 7 |
| TOTAL | 9 | 14 | 23 |

- Anchor shift: 6 of the 23 zoning ENACTED matters carry a finalActionDate year later than their filing year (2011→2012, 2015→2016, 2021→2023, 2023→2024, 2024→2025, 2025→2026; one each). The series uses the FA year in every case, never the filing year and never introductionDate.
- Source anomaly carried, not corrected: CL2011-2359 (1 MATTER-KEY / 2 route occurrences) publishes finalActionDate 2005-04-15 ahead of introductionDate 2011-07-28. It is anchored on the published FA year 2005; no substitution or repair performed.

## PENDING / OTHER split and the 11+1 status/FA drift rows
- PENDING = FA null (EMPTY:FA-NULL-LIST-SIDE) with non-final status: 88 MATTER-KEY overall (80 FALSE + 8 TRUE). Excluded from the enacted series and counted separately. Zoning PENDING (8): LAWSON 2023=2, 2025=1, 2026=5; these years are filing years (no FA exists).
- OTHER = status/FA disagreement: 95 MATTER-KEY overall (93 FALSE + 2 TRUE), decomposed as measured:
  - 94 MATTER-KEY with FA null but status 90-Final = 122 route occurrences: Lawson sponsor-membership 11, Tunney sponsor-membership 83, Lawson filing 11, Tunney filing 17. Three are ZONING TRUE. The "11" named in Z3 close is the Lawson sponsor-membership subset; the full measured census is carried here, not rounded to 11.
  - 1 MATTER-KEY with FA present but non-final status = R2023-773, status 5-Council Consideration, FA 2023-05-24, ZONING FALSE — the "+1" drift row.
  - Zoning OTHER (2): TUNNEY 2016=1, 2018=1 (filing years).
- No pending row appears in the enacted series; no silent introductionDate substitution; 0 ENACTED rows with FA null; 0 PENDING rows with FA present.

## Demolition-band context rows (T13M; counts only, no causal claim)
| band | placed wrecking | share | uniform expectation | source |
|---|---|---|---|---|
| 2006–2008 | 130 / 512 | 25.4% | 14.3% (3 of 21 years) | MEMO-T13M claim C8 |
| 2012–2015 | 148 / 512 | 28.9% | 19.0% | MEMO-T13M claim C8 |

- Context rows only. Counts as published in T13M; [SS] situs-snapshot caveat attaches. No causal zoning→demolition language, no corridor join, no direction mining. The bands are not joined to the zoning series.

## Pre-ELMS gap declarations (never interpolated, never absence-of-activity)
| tenure | years | declaration | named capture (journal leg) |
|---|---|---|---|
| HANSEN | 1990–2002 | EMPTY:PRE-ELMS-GAP | Council-journal PDFs (chicityclerk.com paginated index → S3 PDFs); text-layer untested; early-90s PDF 15,463,960 bytes measured; OCR risk declared |
| TUNNEY | 2003–2010 | EMPTY:PRE-2011-ELMS-TUNNEY | same Council-journal route |

- 1990–2009 is the pre-ELMS window overall; the ELMS sponsor-scoped route begins 2010-12-08 (Z2 probe). No ELMS-enacted zoning event falls in 1990–2010 in this index — declared as a coverage boundary, never narrated as absence of activity. The journal leg is the only route and is NOT this charge (DEFECT 2).

## OPEN items and named captures
- All rezonings in ward 44: OPEN — sponsor-attributed series only; third-party filings outside the roster invisible (DEFECT 1).
- Pre-2010 policy layer: OPEN — Council-journal leg capture named above, out of scope here (DEFECT 2).
- ZONING-RELATED underclassification: visible (10,844 route occurrences / 5,793 MATTER-KEY with no zoning-TRUE row) (DEFECT 3).
- PENDING→ENACTED migration: OPEN — capture-date snapshot; re-run later may move rows (DEFECT 4); determinism is over fixed inputs only.
- Corridor cross-reference, ordinance-text direction, narrative memo: NON-GOALS / later charges.

## End of readout
All figures trace to z4-*.csv row keys and the four frozen inputs. 0 fetch events; R-B3 facts only.
