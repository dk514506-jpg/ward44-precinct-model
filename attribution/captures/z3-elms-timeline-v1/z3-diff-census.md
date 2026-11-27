# Z3 diff census — ELMS sponsor/date universe vs e6-details disk base

CAPTURE_TS: 2026-11-27T16:38:00Z (meta.count read at first-page fetch; census computed before any detail fetch; 0 detail fetches executed).
Inputs frozen and sha-verified: manifest a94264ee2d6, e7-persons f351b75fba4, e7-matters-filed b65c7cefd6f, e6-details 318 files, z2-probe-receipt beab63a2 (re-measured at gate).

## 1. List meta.counts (both filter routes)
| alderman | route | meta.count | pages fetched (top=500) | unique recordNumbers | FA-NULL | FA-NULL w/ 90-Final | disk overlap | net-new |
|---|---|---|---|---|---|---|---|---|
| Lawson, Bennett R. | SPONSOR-MEMBERSHIP | 367 | 1 | 367 | 97 | 11 | 0 | 367 |
| Tunney, Thomas | SPONSOR-MEMBERSHIP | 5467 | 11 | 5467 | 92 | 83 | 0 | 5467 |
| Lawson, Bennett R. | FILING-SPONSOR | 130 | 1 | 130 | 28 | 11 | 0 | 130 |
| Tunney, Thomas | FILING-SPONSOR | 4934 | 10 | 4934 | 26 | 17 | 0 | 4934 |

Name-string pin check (FROZEN INPUT 2): 'Tunney, Thomas' (no trailing space) returned meta.count 5467 — NOT a 0-count name-string defect. The e7-persons displayName 'Tunney, Thomas ' (trailing space) was not used.
FA-NULL measured 97/367 on Lawson sponsor-membership window (charge full-surface reference 98/367; 1-row delta is the introductionDate window 2023-05-23..2026-12-31, carried as measured). Detail-trigger keyed on FA-NULL, never status; 11 FA-null rows carry status 90-Final.

## 2. Disk diff and net-new
e6-details recordNumber set: 318 (all matterCategory 'AGREEMENTS | Redevelopment'). Overlap with each sponsor universe: 0/0/0/0. Net-new = unique recordNumbers − overlap = 367 + 5467 + 130 + 4934 route occurrences. Expected 100% net-new per EFFICIENCY 1's declared premise. No detail re-fetch of any e6-details recordNumber occurred.

## 3. Fetch budget arithmetic (cap 60 FIXED)
Pre-registered decomposition (EFFICIENCY 3), primary route: list pages = ceil(367/500) + ceil(5467/500) = 1 + 11 = 12. FA-NULL detail-trigger population = 97 (Lawson) + 92 (Tunney) = 189. Computed need = 12 + 189 = 201 > 60.
Both routes (as executed): list pages = 12 + ceil(130/500) + ceil(4934/500) = 12 + 1 + 10 = 23. Computed need with full FA-NULL trigger = 23 + (97+28+92+26) = 23 + 243 = 266 > 60.
DECLARATION: computed need EXCEEDS 60 — SPLIT/breach declared, never hidden. Narrowed scope is the DETAIL leg only: 0 detail fetches, because the index does not require per-action history or sponsors[] (both null on list rows; co-sponsorship structurally 0); FA-null rows lawfully carry EMPTY:FA-NULL-LIST-SIDE per EFFICIENCY 2. The LIST leg is carried in full (23 pages), never silently narrowed. Actual fetches = 23 <= 60.

## 4. Co-sponsorship (mechanical definition)
SPONSOR-MEMBERSHIP recordNumber sets: Lawson 367, Tunney 5467. Intersection = 0. Structural 0 (disjoint tenures: Tunney through 2023-05-15, Lawson from 2023-05-23); co-sponsorship BETWEEN the two pinned officeholders is unobservable from list rows (sponsors[] null on all fetched rows). Reported as structural 0 with reason, never a silent measurement.

## 5. filingSponsorId distribution (verbatim, zero-GUID never coerced)
| route | pinned-personId | foreign | zero-GUID |
|---|---|---|---|
| Lawson, Bennett R. / SPONSOR-MEMBERSHIP | 130 | 227 | 10 |
| Tunney, Thomas / SPONSOR-MEMBERSHIP | 4934 | 532 | 1 |
| Lawson, Bennett R. / FILING-SPONSOR | 130 | 0 | 0 |
| Tunney, Thomas / FILING-SPONSOR | 4934 | 0 | 0 |

Lawson sponsor-membership: filingSponsor 'Lawson, Bennett R.' occurs 137 times = 130 pinned-ID + 7 zero-GUID — exactly reconciles the 137-vs-130 name/id divergence. Surface zero-GUID total is 10: the 7 Lawson-named rows plus 3 co-sponsored rows filed by 'Johnson, Brandon' (R2023-764/765/767), all carried verbatim with NULL-FILING-ID.

## 6. ZONING-RELATED classification (DEFECT 4 precedence)
| route | structured '| Title 17' | title-limb only | FALSE/unclassified |
|---|---|---|---|
| Lawson, Bennett R. / SPONSOR-MEMBERSHIP | 2 | 21 | 344 |
| Tunney, Thomas / SPONSOR-MEMBERSHIP | 10 | 1 | 5456 |
| Lawson, Bennett R. / FILING-SPONSOR | 0 | 13 | 117 |
| Tunney, Thomas / FILING-SPONSOR | 7 | 0 | 4927 |

Total across route occurrences: structured 19, title-only 35, unclassified 10844. Structured count and title-only count reported separately; delta visible.

## 7. Re-filings / MATTER-KEY
MATTER-KEY = legacyRecordNumber when non-empty else recordNumber. Distinct MATTER-KEY across all route occurrences: 5827. Multi-record MATTER-KEY groups: 7 (e.g. O2023-0004776<-O2022-2138, O2023-0002569<-O2021-1003). Later recordNumber is SURVIVOR; superseded rows kept and marked REFIL-OF. Filing-sponsor rows are a full subset of sponsor-membership rows (Lawson 130/130, Tunney 4934/4934) and are retained as separate FILTER=FILING-SPONSOR occurrences for bidirectional reconciliation.
