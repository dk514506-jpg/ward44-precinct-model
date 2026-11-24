# close-a.md — SEAT A (CENSUS & ROSTER)

Seat: A. Charge: CHARGE-2E-DONOR-DOSSIER-v2 (the contract; sha 8295b498...).
Dispatch: DISPATCH-2E-DONOR-DOSSIER-v1. Date: 2026-11-24.
Workspace: dossier-2e/dossier-work/a-census/ (all writes confined here).
No cost figures are written by this seat (orchestrator reads the session ledger).

## 1. Per-goal status

- **G0 SOURCE MANIFEST LOCK — DONE.** source_manifest_a.csv written before the substantive
  retrievals (planned rows first, sha filled as artifacts landed). 37 rows: 6 PRE-LOCK-PROBE
  rows (marked, no bulk), 1 committee report-grid artifact, 17 D-2 PDF artifacts, 1 Socrata
  p9p7 artifact, 2 chicagopolitics fallback artifacts, 10 A-1 2026Q4 artifacts. 31 rows carry
  sha256; the 6 PROBE rows carry none by design. Every data artifact on disk appears in it.
- **G1 DONOR CENSUS — DONE.** tables/donor_census.csv, 1,032 rows:
  856 D-2 Part 1 individual + 77 D-2 Part 2 transfers-in + 14 A-1 2026Q4 + 85 Socrata lobbyist.
  Every D-2 period reconciles to its filing-reported itemized total with $0.00 difference
  (table in section 2). Mechanical real-estate flag applied row-by-row (section 4).
- **G2 ENTITY ROSTER — DONE, with one declared gap.** tables/donor_entity_roster.csv, 95 rows
  covering 71 distinct donors; 100% of the 69 distinct flagged donor strings have at
  least one entity row (0 uncovered). Peak = CONFIRMED; JBJ Properties = ABSENT-DECLARED with a
  5-source / 8-variant trail. DECLARED GAP: the Illinois SOS registry was unreachable, so
  exact-legal-name/SOS-variant lookups were not performed (see section 5, work/sos-attempts.md).

## 2. Per-period itemized reconciliation (acceptance A1)

Each D-2 period's parsed itemized rows are summed and compared to that filing's own
"TOTAL FOR THIS PART" line. The primary route succeeded (no fallback used); census_basis=PRIMARY throughout.

| Reporting period | P1 rows | P1 parsed sum | P1 reported | P1 diff | P2 rows | P2 parsed sum | P2 reported | P2 diff |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8/26/2022 to 9/30/2022 | 94 | 74,250.00 | 74,250.00 | 0.00 | 5 | 19,500.00 | 19,500.00 | 0.00 |
| 10/1/2022 to 12/31/2022 | 174 | 130,500.00 | 130,500.00 | 0.00 | 8 | 14,700.00 | 14,700.00 | 0.00 |
| 1/1/2023 to 3/31/2023 | 30 | 39,916.67 | 39,916.67 | 0.00 | 9 | 11,500.00 | 11,500.00 | 0.00 |
| 4/1/2023 to 6/30/2023 | 19 | 12,600.00 | 12,600.00 | 0.00 | 0 | 0.00 | n/a | n/a |
| 7/1/2023 to 9/30/2023 | 49 | 39,500.00 | 39,500.00 | 0.00 | 5 | 3,000.00 | 3,000.00 | 0.00 |
| 10/1/2023 to 12/31/2023 | 2 | 3,000.00 | 3,000.00 | 0.00 | 2 | 2,000.00 | 2,000.00 | 0.00 |
| 1/1/2024 to 3/31/2024 | 36 | 33,450.00 | 33,450.00 | 0.00 | 2 | 1,250.00 | 1,250.00 | 0.00 |
| 4/1/2024 to 6/30/2024 | 58 | 64,200.00 | 64,200.00 | 0.00 | 5 | 4,000.00 | 4,000.00 | 0.00 |
| 7/1/2024 to 9/30/2024 | 52 | 38,350.00 | 38,350.00 | 0.00 | 9 | 8,200.00 | 8,200.00 | 0.00 |
| 10/1/2024 to 12/31/2024 | 8 | 5,300.00 | 5,300.00 | 0.00 | 3 | 2,500.00 | 2,500.00 | 0.00 |
| 1/1/2025 to 3/31/2025 | 27 | 15,900.00 | 15,900.00 | 0.00 | 2 | 1,500.00 | 1,500.00 | 0.00 |
| 4/1/2025 to 6/30/2025 | 48 | 50,250.00 | 50,250.00 | 0.00 | 4 | 4,000.00 | 4,000.00 | 0.00 |
| 7/1/2025 to 9/30/2025 | 60 | 41,200.00 | 41,200.00 | 0.00 | 10 | 10,500.00 | 10,500.00 | 0.00 |
| 10/1/2025 to 12/31/2025 | 11 | 10,300.00 | 10,300.00 | 0.00 | 2 | 1,750.00 | 1,750.00 | 0.00 |
| 1/1/2026 to 3/31/2026 | 1 | 750.00 | 750.00 | 0.00 | 2 | 2,250.00 | 2,250.00 | 0.00 |
| 4/1/2026 to 6/30/2026 | 98 | 91,100.00 | 91,100.00 | 0.00 | 6 | 5,250.00 | 5,250.00 | 0.00 |
| 7/1/2026 to 9/30/2026 | 89 | 57,500.00 | 57,500.00 | 0.00 | 3 | 2,200.00 | 2,200.00 | 0.00 |
| **TOTAL** | **856** | **708,066.67** | | **0.00** | **77** | **94,100.00** | | **0.00** |

All 34 part-level comparisons show difference = $0.00 (17 periods x Parts 1 and 2; the one
period with no transfers-in has 0 P2 rows and no P2 total). No period is smoothed.

### Global cross-check against the named fallback's published totals

| quantity | this seat (ISBE primary) | chicagopolitics published |
|---|---:|---:|
| itemized donations since committee creation | 947 | 947 |
| itemized dollars | 819,866.67 | 819,867 (displayed, rounded) |
| lobbyist contributions | 85 | 85 |
| lobbyist dollars | 58,450.00 | 58,450 |

Reconciliation of the fallback's aggregate: D-2 itemized (P1+P2) $802,166.67 plus the 2026Q4 A-1 early reports $17,700.00 = $819,866.67,
which is the fallback display value $819,867 rounded to the dollar. Counts: 856+77+14 = 947 = the fallback's 947. The Socrata set
(85 rows, $58,450.00) equals the fallback's 85 / $58,450 exactly.

## 3. Real-estate flag rule (G1)

Token list (verbatim from the charge): developer, real estate, property management, landlord,
REIT, holdings, construction, builder, apartments, properties (case-insensitive substring).

Flagged rows: 155 of 1032. By rule: P1-INDIV-EMP-OCC-TOKEN=50, P1-ORG-NAME-TOKEN=20, P3-LOBBYIST-GIFT=85.

- P1-INDIV-EMP-OCC-TOKEN: individual donor; token found in the employer/occupation string
  (the literal rule-i application).
- P1-ORG-NAME-TOKEN: organization donor with no employer/occupation field; token found in the
  organization's own name string (the declared inclusive reading; see AMBIGUITY 1).
- P3-LOBBYIST-GIFT: every Socrata p9p7 row, flagged by rule (ii) regardless of text.
The flag_rule and flag_token columns make the literal-only subset recoverable by filtering.

## 4. Entity roster and named resolutions (G2)

- 95 roster rows; entity_type: EMPLOYER=24, LOBBYIST=31, ORGANIZATION=15, PERSON=25. Each row's evidence_ref
  resolves to a census filing line (source ID + part + row) or to a named trail file.
- **Peak — CONFIRMED.** Resolves to donor string "Peak Properties", $500.00, received
  12/15/2022, period 10/1/2022..12/31/2022, census C0218, evidence M-A-D2-02:P1:row119.
  Detail: work/peak-resolution-trail.md.
- **JBJ Properties — ABSENT-DECLARED.** No exact JBJ string in 5 sources; 8 exact variants
  tried; query date 2026-11-24. Detail: work/jbj-resolution-trail.md.
- Near-misses recorded but NOT attributed: "BJB Properties, Inc." (donor, $2,000,
  7/17/2024, census C0507) and employer strings "JAB Real Estate" / "JAB Real Estate, Inc.".
  These are different exact strings; no name-similarity join is applied.

## 5. Declared gaps (with named blockers)

1. **Illinois SOS entity registry unreachable.** apps.ilsos.gov returned 403 / HTTP2 stream
   reset / connection timeouts across curl and Python (record: work/sos-attempts.md).
   Consequence: exact-legal-name and SOS-variant confirmation for roster entities is not
   performed; every roster row's evidence is the ISBE filing line (permitted basis).
2. **2026Q4 has no D-2 yet.** The period is in progress; only A-1 early reports exist. The 14
   A-1 contributions ($17,700.00) are included as labeled ISBE-A1-Q4-2026 rows. Full D-2
   itemization for that quarter is pending the filer.
3. **No D-2 before 2022-08-26.** The committee was created 2022-08-26; "since 2019" therefore
   begins at the committee's first reporting period. No 2019-2022 filing exists to retrieve.
4. **Non-itemized receipts are not donor-level.** Each filing reports not-itemized receipts in
   Section A; these carry no donor strings and are outside the itemized census by design.
5. **Downstream goals are other seats.** Property cross-match (G3), news tie-in (G4), and the
   dossier (G5) are seats B and C; this close does not attempt them.

## 6. AMBIGUITIES (both readings recorded; reading taken stated)

1. **Flag scope for organization donors.** Literal reading of rule (i): the token test applies
   only to the employer/occupation string, so a corporate donor with a blank employer/occupation
   (e.g. Peak Properties, BJB Properties, Surf Development) would not be flagged. Inclusive
   reading: for an organization the donor name IS the entity signature, so the same token list
   is applied to the name. Evidence: A3 requires Peak (a corporation) to be resolved; G5 requires
   all real-estate-signature donors. Reading taken: INCLUSIVE for organizations, LITERAL for
   individuals. flag_rule distinguishes them (P1-ORG-NAME-TOKEN vs P1-INDIV-EMP-OCC-TOKEN).
2. **JBJ vs BJB vs JAB.** The principal named "JBJ Properties". The filings contain "BJB
   Properties, Inc." (a transposition) and employer "JAB Real Estate". Reading taken: no
   similarity matching; JBJ is ABSENT-DECLARED, BJB and JAB are separate exact strings, not
   attributed to JBJ.
3. **Transfers-in as donors.** D-2 Part 2 itemizes transfers from other committees. Reading
   taken: included as donor rows (source_kind ISBE-D2-P2-TRANSFER) so the itemized census is
   complete and the fallback's 947/819,867 figure reconciles exactly.
4. **A-1 2026Q4 inclusion.** The current quarter has no D-2. Reading taken: include the 14 A-1
   contributions, labeled ISBE-A1-Q4-2026, to reach the present; they reconcile the fallback
   total exactly. A judge applying a strict D-2-only reading can filter them out by source_kind,
   yielding 933 rows / $802,166.67 (which still reconciles to the per-period D-2 totals).
5. **Socrata duplicates and the ambiguous recipient.** p9p7 returns 85 rows over 78 distinct
   contribution_id values (the same gift reported by more than one lobbyist). Reading taken:
   keep all 85 rows as reported (each is a lobbyist report row), do not sum them as unique money,
   and record the duplicate-id fact here. One row has recipient "FRIENDS OF LAWSON" (no BENNETT);
   it is retained with its recipient string in notes and flagged AMBIGUOUS-RECIPIENT in spirit;
   including it is what makes the Socrata total equal the fallback's $58,450/85.
6. **p9p7 donor identity.** The donor is recorded as the lobbyist (first + last name); the
   recipient string sometimes carries a conduit parenthetical ("...MADE BY COMMITTEE ... AIRBNB").
   The recipient string is preserved verbatim in the row notes; no client-relationship inference
   is made (charge rule).
7. **Address and aggregate fields.** Schedule A addresses are joined from multi-line PDF layout;
   amount = each receipt; aggregate_amount = the filing's running aggregate for the period.
8. **Peak legal form.** "Peak Properties, LLC" appears in public web listings; this is not an SOS
   record and is not used as entity-decision evidence. The roster evidence is the filing line.

## 7. Measured baseline re-derivation (charge front matter; read-only)

Re-derived at disk 2026-11-24; all match the charge:
- tables/w44_precinct_master.csv: 22 lines incl. header (21 data rows) — matches.
- tables/w44_parcels_stage8.csv: 5,231 lines incl. header (5,230 data rows); 5,137 distinct
  pin10 (column pin10); 49 pin10 values duplicated — matches the corrected baseline.
- verified/stage-5/R3-permits.csv: 1,311 lines incl. header (1,310 data rows) — matches.
These files were read only; this seat made no changes to them.

## 8. HANDOFF (for Seats B and C; orchestrator gates shas before B launches)

Artifact | sha256 | rows
---|---|---
| source_manifest_a.csv | 71011fc5ac79c27ceec4c21f69e6e87c5519bdeb1d589017a7955fa270c2a056 | 37 |
| tables/donor_census.csv | e205c25d25b6378ffd0444ee7f40f7b960159f8c2de00f7a76db1effd2e4a5bd | 1032 |
| tables/donor_entity_roster.csv | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | 95 |
| work/peak-resolution-trail.md | 734a1182cc3657eafa6292a8d91d8047d6bdf280669f0b9a00474e71ac71bc20 | n/a |
| work/jbj-resolution-trail.md | d6be4d261ab338529d9027bebc56301e8c06c56734efdcc274979310ec037159 | n/a |
| work/sos-attempts.md | 7d04acd58d20f92f2f78507c63aea41299e00680d02349d040253191a3213618 | n/a |

One-line goal status: G0 DONE; G1 DONE; G2 DONE with one declared gap (SOS registry unreachable).
Seat B inputs: tables/donor_entity_roster.csv is the canonical variant table (exact strings only).
Seat C inputs: tables/donor_census.csv + resolution trails (Peak CONFIRMED, JBJ ABSENT-DECLARED).

Retrieval artifacts (sha-pinned in source_manifest_a.csv):
- raw/isbe_d2/committee-38699-report-grid.html (filing index, 147 report rows)
- raw/isbe_d2/d2_01..d2_17_*.pdf (17 D-2 quarterly reports, 2022-08-26..2026-09-30)
- raw/isbe_a1q4/a1_01..a1_10_*.html (2026Q4 A-1 early reports)
- raw/socrata/p9p7_lawson.csv (85 lobbyist-contribution rows)
- raw/chicagopolitics/cp_lawson_topdonors.csv + cp_lawson_page.html (fallback aggregate)

