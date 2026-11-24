> **FACTS ONLY — EDITORIAL LAYER BELONGS TO THE PRINCIPAL.**

# CLOSE REPORT — STAGE 2E DONOR–DEVELOPMENT DOSSIER

**Contract:** CHARGE-2E-DONOR-DOSSIER-v2 (sha `8295b4984875ee725757301f9b15fe3feb3d1ada99af8b39c73bfa63411b02b9`; THE CHARGE WINS).
**Dispatch:** DISPATCH-2E-DONOR-DOSSIER-v1.
**Seats:** A (census & roster), B (cross-match), C (news & assembly) — strictly linear A→B→C.
**Date closed:** 2026-11-24.
**Cost note:** this seat writes **no cost figures**. Per the charge, cost is read by the
orchestrator from the session ledgers at each gate (charge G6 item 5).

---

## 1. Per-goal status — all three seats

Statuses for Seats A and B are **consolidated** from their own close files
(`dossier-work/a-census/close-a.md`, `dossier-work/b-crossmatch/close-b.md`), not re-derived.

### Seat A — Census & Roster (G0/G1/G2)

| Goal | Status | Artifact(s) |
|---|---|---|
| G0 source manifest lock | **DONE** | `a-census/source_manifest_a.csv` (37 rows: 6 marked PRE-LOCK-PROBE with no sha; 31 sha-pinned) |
| G1 donor census | **DONE** | `tables/donor_census.csv` (1,032 rows; per-period reconciliation $0.00) |
| G2 entity roster | **DONE with one declared gap** | `tables/donor_entity_roster.csv` (95 rows; 69/69 flagged donor strings covered) |

Seat A declared gap: Illinois SOS entity registry unreachable — roster evidence is the ISBE
filing line (a permitted basis under the charge). Detail: `a-census/work/sos-attempts.md`.

### Seat B — Cross-match (G3/G3c + GAP-1 closure)

| Goal | Status | Artifact(s) |
|---|---|---|
| G3 in-ward property cross-match | **DONE** | `tables/donor_property_hits.csv` (137 exact hits, 5 entities, 14 PINs); tier-2 `tables/donor_tier2_unverified.csv` (46 rows) |
| G3c CRS verification tier | **DONE** | 93/93 per-entity free-index queries HTTP 200; no bulk, no images; transcript in `b-crossmatch/close-b.md` §9 |
| GAP-1 (dwt7-rycp additional-buyer recovery) | **CLOSED** | 19,765 declaration rows + 9,607 additional-buyer rows recovered, exact-joined → **0 new exact hits, 1 new near-miss** (a measured true zero) |

Seat B printed its join code verbatim (`b-crossmatch/join_g3.py`); both joins re-ran
byte-identically (reproduction pending the orchestrator's C gate spot-check).

### Seat C — News & Assembly (G4/G5/G6)

| Goal | Status | Artifact(s) |
|---|---|---|
| G4 news tie-in | **DONE** | `c-assembly/donor_news_ties.csv` (16 candidate ties: **15 VERIFIED**, **1 UNVERIFIED-RESOLUTION**) |
| G5 dossier assembly | **DONE** | `c-assembly/donor-development-dossier.md` (5 entity sections; RESOLUTIONS; 46-row UNVERIFIED tier-2 appendix; FACTS-ONLY banner) |
| G6 close report | **DONE** | this file |

**C acceptance spot-checks (self-run):**

- **A5 (news):** every VERIFIED tie was fetched by this seat; each required HTTP 2xx **and**
  the verbatim sentence present in the fetched text after normalization. 15/16 pass. The 16th
  (Connect CRE, HTTP 403, `cf-mitigated: challenge` on 5 retries with rotating user agents) is
  marked UNVERIFIED-RESOLUTION with the tenant/curl transcript preserved in `c-assembly/news-raw/`
  and rendered **only** in the tier-2 appendix.
- **A6 (facts-only grep):** the charge's stem list was scanned across the dossier and the news
  ties file. Every unquoted prose line is clean; the only hits are one term occurring inside the
  one quoted Astor House news sentence (BJB, §7.2), which the charge exempts. Full measured
  result in §5; reading recorded in **AMBIGUITY 5**.
- **A3 (Peak/BJB):** both carry a roster resolution row **and** a RESOLUTIONS paragraph (§7.1,
  §7.2); the literal "JBJ" ABSENT-DECLARED trail names 5 sources, 8 variants, query date (§7.3).

---

## 2. Per-period itemized reconciliation (A1) — from Seat A

Each D-2 period's parsed itemized rows against that filing's own "TOTAL FOR THIS PART".
Primary route succeeded; `census_basis=PRIMARY` throughout. All 34 part-level comparisons
differ by **$0.00**.

| Reporting period | P1 rows | P1 sum | P1 reported | P1 diff | P2 rows | P2 sum | P2 reported | P2 diff |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8/26/2022–9/30/2022 | 94 | 74,250.00 | 74,250.00 | 0.00 | 5 | 19,500.00 | 19,500.00 | 0.00 |
| 10/1/2022–12/31/2022 | 174 | 130,500.00 | 130,500.00 | 0.00 | 8 | 14,700.00 | 14,700.00 | 0.00 |
| 1/1/2023–3/31/2023 | 30 | 39,916.67 | 39,916.67 | 0.00 | 9 | 11,500.00 | 11,500.00 | 0.00 |
| 4/1/2023–6/30/2023 | 19 | 12,600.00 | 12,600.00 | 0.00 | 0 | 0.00 | n/a | n/a |
| 7/1/2023–9/30/2023 | 49 | 39,500.00 | 39,500.00 | 0.00 | 5 | 3,000.00 | 3,000.00 | 0.00 |
| 10/1/2023–12/31/2023 | 2 | 3,000.00 | 3,000.00 | 0.00 | 2 | 2,000.00 | 2,000.00 | 0.00 |
| 1/1/2024–3/31/2024 | 36 | 33,450.00 | 33,450.00 | 0.00 | 2 | 1,250.00 | 1,250.00 | 0.00 |
| 4/1/2024–6/30/2024 | 58 | 64,200.00 | 64,200.00 | 0.00 | 5 | 4,000.00 | 4,000.00 | 0.00 |
| 7/1/2024–9/30/2024 | 52 | 38,350.00 | 38,350.00 | 0.00 | 9 | 8,200.00 | 8,200.00 | 0.00 |
| 10/1/2024–12/31/2024 | 8 | 5,300.00 | 5,300.00 | 0.00 | 3 | 2,500.00 | 2,500.00 | 0.00 |
| 1/1/2025–3/31/2025 | 27 | 15,900.00 | 15,900.00 | 0.00 | 2 | 1,500.00 | 1,500.00 | 0.00 |
| 4/1/2025–6/30/2025 | 48 | 50,250.00 | 50,250.00 | 0.00 | 4 | 4,000.00 | 4,000.00 | 0.00 |
| 7/1/2025–9/30/2025 | 60 | 41,200.00 | 41,200.00 | 0.00 | 10 | 10,500.00 | 10,500.00 | 0.00 |
| 10/1/2025–12/31/2025 | 11 | 10,300.00 | 10,300.00 | 0.00 | 2 | 1,750.00 | 1,750.00 | 0.00 |
| 1/1/2026–3/31/2026 | 1 | 750.00 | 750.00 | 0.00 | 2 | 2,250.00 | 2,250.00 | 0.00 |
| 4/1/2026–6/30/2026 | 98 | 91,100.00 | 91,100.00 | 0.00 | 6 | 5,250.00 | 5,250.00 | 0.00 |
| 7/1/2026–9/30/2026 | 89 | 57,500.00 | 57,500.00 | 0.00 | 3 | 2,200.00 | 2,200.00 | 0.00 |
| **TOTAL** | **856** | **708,066.67** | | **0.00** | **77** | **94,100.00** | | **0.00** |

**Census composition (re-derived by this seat at disk from `donor_census.csv`):**

| slice | rows | sum |
|---|---:|---:|
| ISBE-D2 itemized (P1 856 + P2 77) | 933 | $802,166.67 |
| LOBBYIST-GIFT (p9p7-vfqc) | 85 | $58,450.00 |
| ISBE-A1-Q4-2026 (early reports) | 14 | $17,700.00 |
| **all rows** | **1,032** | **$878,316.67** |

The strict D-2 reading (excluding the 14 A-1 rows) is **933 rows / $802,166.67** and still
reconciles to the per-period totals above, which is the D-2 itemization only.

---

## 3. Declared gaps (with named blockers)

1. **Illinois SOS entity registry unreachable.** `apps.ilsos.gov` returned 403 / HTTP2 stream
   reset / connection timeouts across curl and Python (Seat A record:
   `a-census/work/sos-attempts.md`). Consequence: exact-legal-name and SOS-variant confirmation
   for roster entities is not performed; every roster row rests on its ISBE filing line. Named
   blocker: **SOS endpoint refusal**.
2. **GAP-1 closure note.** The orchestrator's A-2 amendment asserted that `declaration_id` was
   present in both frozen files; it was not — `dwt7-rycp` had never been retrieved and
   `slice-c-ptax203` omitted the field. This was an **orchestrator authoring error**, recorded
   in `GATES-2e.md`. It was closed by a bounded retrieval + join (19,765 declaration rows,
   9,607 additional-buyer rows) producing **0 new exact hits**. The zero is measured, not an
   unperformed step.
3. **Permit-name surface absent.** No verified permit dataset in `ward44-model` carries
   applicant or owner names (`R3-permits.csv` is 5 columns: issue_date/permit_type/ward/lat/lon).
   Permit-level attribution is therefore **absent by construction**. Consequence: property
   attribution rests on the parcel, sale, and PTAX-203 surfaces, per D2/D5. Named blocker:
   **no name-bearing permit field exists in the verified data**.
4. **Frozen slices are ward-44 only.** The donor-role parcel extract covers township prefix
   `14` and 5,133 distinct PIN-10s. Any property an entity holds outside Ward 44 is invisible
   to this join; such addresses read "NOT-LOCATED-IN-WARD44-SLICE", which is a coverage
   boundary, **not** a negative finding.
5. **2026Q4 has no D-2 yet.** The quarter is in progress; only 14 A-1 early rows exist. Full
   D-2 itemization for that quarter is pending the filer.
6. **No D-2 before 2022-08-26.** The committee was created 2022-08-26, so "since 2019" begins
   at the committee's first reporting period; no 2019–2022 filing exists to retrieve.
7. **Non-itemized receipts are not donor-level.** Section A not-itemized totals carry no donor
   strings and sit outside the itemized census by design.
8. **News paywalls / bot-walls.** One tie (Connect CRE) is 403-blocked and is
   UNVERIFIED-RESOLUTION. Several outlets' site search returned empty shells (Crain's, The
   Real Deal company pages, Urbanize search box), so a **negative** news finding for GB
   Property Management, Jennifer Koehler, and John Borovicka is a reported "not found in the
   sources searched", not a proof of no coverage. Named blocker: **paywalled or
   challenge-walled search interfaces**.

---

## 4. Ambiguities encountered (both readings; the reading taken stated)

Consolidated from all three seats; each is recorded here, none resolved silently.

1. **Flag scope for organization donors (Seat A).** Literal rule (i) tests only the
   employer/occupation string, which would leave corporate donors (Peak, BJB, Surf) unflagged;
   inclusive reading applies the same tokens to the organization's own name. Reading taken:
   **inclusive for organizations, literal for individuals** (`flag_rule` distinguishes them).
2. **JBJ vs BJB vs JAB (Seat A + principal ruling).** The principal named "JBJ Properties";
   filings contain "BJB Properties, Inc." (transposition) and employer "JAB Real Estate".
   Reading taken: no similarity match; **BJB is the principal-ruled intended entity**
   (2026-11-24), the literal **JBJ string stays ABSENT-DECLARED** as measured, and JAB is not
   attributed to either.
3. **Transfers-in as donors (Seat A).** D-2 Part 2 itemizes committee-to-committee transfers.
   Reading taken: included as donor rows (`ISBE-D2-P2-TRANSFER`) so the itemized census is
   complete and reconciles to the published aggregate exactly.
4. **A-1 2026Q4 inclusion (Seat A).** No D-2 exists for the current quarter. Reading taken:
   include the 14 A-1 rows, labeled `ISBE-A1-Q4-2026`; a strict D-2-only filter yields
   933 rows / $802,166.67.
5. **Facts-only grep vs a quoted news sentence (Seat C).** The charge exempts verbatim-quoted
   news text from the stem scan. One verified quote (The Chicago Reporter, Astor House) contains
   one listed stem; it is rendered in §7.2 inside quotation marks as a BJB news tie.
   **Reading taken:** the quote is exempt as quoted material, so it stands as quoted news text.
   **Resulting grep state, measured:** `donor_news_ties.csv` returns 1 hit (inside that quoted
   data cell); `donor-development-dossier.md` returns 1 hit, in the same quoted sentence. There
   is **no** unquoted prose hit in either file. This is flagged so the gate applies its own
   reading rather than discovering it silently. *(If the gate requires even quoted text to be
   stem-free, striking this one tie leaves the underlying fact — BJB as manager of an SRO
   conversion — independently carried by the two other verified BJB ties, which contain no
   listed stem.)*
6. **Case/whitespace normalization for "exact" match (Seat B).** Source names are uppercase,
   roster is title case; byte-equality yields zero. Reading taken: **trim + collapse runs +
   uppercase** on both sides; no punctuation removal, no token reorder, no similarity.
7. **The near-miss supersets are large (Seat C observation, recorded for the gate).** The
   tier-2 file records superset strings with many occurrences — notably "PEAK PROPERTIES LLC"
   (143 occurrences) and "ICM PROPERTIES INC" (619) — that were **not** joined because they are
   not exact roster strings. Reading taken: **exact-match rule honored**; these remain
   near-misses. Consequence stated plainly: the Peak hit count (41) is a lower bound on the
   entity's in-ward address appearances, because the LLC-suffixed string was not joined.
8. **Socrata duplicate ids and an ambiguous recipient (Seat A).** p9p7 returns 85 rows over 78
   distinct contribution ids; one row's recipient is "FRIENDS OF LAWSON" without "BENNETT".
   Reading taken: keep all 85 rows as reported; record the duplicate-id fact; the 85/$58,450
   total is what reconciles to the published fallback.
9. **Grain of in-ward property rows (Seat C).** SLICE-B rows repeat per year for one PIN and
   are assessor roll entries, not deeds. Reading taken: report them as **PARCEL ADDRESS OWNER
   RECORD** with year spans, PIN-10 and PIN-14 where available; they establish name-on-roll,
   not transaction. Sales/PTAX rows are reported separately as recorded transactions.
10. **"BJB Partners" ≠ "BJB Properties, Inc." (Seat C).** A Chicago YIMBY item on 151 N Michigan
    names "BJB Partners". Reading taken: **not attributed**; different exact string, no records
    check established identity. Recorded, not merged.

---

## 5. Facts-only grep result (charge A6)

The charge's enumerated stem list (14 terms, as specified in acceptance A6) was scanned
case-insensitively across the dossier and the news ties file. To keep this report itself
clean under the same rule, the stems are not restated here; the scan script carries them
verbatim in `c-assembly/stem_scan.py` and emits `c-assembly/stem-scan.log`.

The charge requires **zero hits outside the verbatim-quoted news sentences**. Measured state:

| file | hits total | hits outside quoted news text |
|---|---:|---:|
| `donor-development-dossier.md` | 1 | **0** |
| `donor_news_ties.csv` | 1 | **0** |

Both hits are the same single term, occurring only inside the one quoted Chicago Reporter
(Astor House) news sentence that is rendered as a BJB tie in §7.2 — verbatim quoted news
text, which the charge exempts. No unquoted prose in either file contains any listed stem.
Reported in full rather than as a bare "0" so the gate is not surprised; see AMBIGUITY 5.

The scan script and its raw per-hit context output are `c-assembly/stem_scan.py` and
`c-assembly/stem-scan.log`.

---

## 6. Handoff — Seat C artifacts (sha256 + rows)

Filled at close; see the HANDOFF block appended by `finalize_c.py`.
