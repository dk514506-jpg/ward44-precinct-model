# S7b CENSUS — Layer C strawman

Manifest: `manifests/stage-7b-manifest.md` (locked 2026-11-23, principal-authorized).
Run date: 2026-11-23. Network: one page fetch (`https://www.kalenfor44.com/`) for the
plank intake; no other network. This census is append-only; the close marker `S7B-OK` is
the last line.

## Status board

| item | file | status |
|---|---|---|
| plank intake | `deliverables/S7b-plank-intake.md` | **DONE** — 154 lines; sha256 `3fda1cd749b8f0b80928c2497fc9651be17b0cd99555d5aea54500cf2561e96f` |
| strawman | `deliverables/layer-C-strawman.md` | **DONE** — 501 lines; sha256 `d0419ba2451f3cf65af50ad56777bcbf173b7896a468bff231dcb307a6f5aef2` |
| census | `deliverables/S7b-census.md` | **THIS FILE** — close marker `S7B-OK` |

## Inputs consumed (pinned)

| input | path | sha256 / status |
|---|---|---|
| F1 master | `tables/w44_precinct_master.csv` | `56bf77016501732aba70ebbc5c921cc43713d8d575724baceb6827ff101e5778` |
| F2 ACS | `tables/w44_acs_precincts.csv` | `2b0836ce72ab3c9ac8f4dbbd70502e571b4020ae30506de6eb9b7e26527cf3fb` |
| F3 signals | `tables/w44_signals_precincts.csv` | `6e5f133fcb25e213a9cbcb915b7f18afa8ba89d66d17d1db03d69a38ea32c180` |
| F4 institutions | `tables/w44_institutions.csv` | `a89ca175cfee844c9101cbaa0028f52e563c4e664540672f069bf41a7055b37c` |
| swing | `tables/swing_bch_to_surcharge.csv` | `c2734142ca1e738907950cc4a2355c8a4a3885a2081418f451ddd41ca79b92cf` |
| plank text | `deliverables/S7b-plank-intake.md` | `3fda1cd749b8f0b80928c2497fc9651be17b0cd99555d5aea54500cf2561e96f` |
| fold census | `deliverables/S7-fold-census.md` | source of the F1–F4 hashes and limitations |
| swing census | `deliverables/S-swing-census.md` | source of the swing hash and §3/§4/§5 figures |

No prior plank-intake record was present in `deliverables/`. The manifest's fallback was
therefore used: the five plank sections were re-extracted verbatim from
`https://www.kalenfor44.com/` on 2026-11-23 and hashed.

## Method

1. **Plank intake.** Single-page HTML fetch (`curl -sSL`, UA `Mozilla/5.0`), parsed with
   BeautifulSoup. The five published plank headings, their intro paragraphs, and their
   "WHAT I'LL DO WHEN ELECTED" bullets are reproduced in
   `deliverables/S7b-plank-intake.md` in source order. Link-embedded phrases in the Safe
   Streets paragraph are joined at their anchor boundaries; no words were added or
   changed. The candidate-bio sentence recording the **Lakeview Urbanists (DISCLOSED ASSET)** co-founder relationship is included with a source note that carries that tag.
   The principal's five Layer C names are mapped to the five published headings in the
   intake.

2. **Faction derivation.** The 21 precincts were grouped on eleven columns:
   `renter_share_est`, `median_hh_income_est`, `median_gross_rent_est`,
   `unit_share_50plus_est`, `unit_share_1detached_est`, `bch_2024_yes_pct`,
   `m207_yes_pct`, `ge_2024_president_harris_pct`, `crime_rate_per_1000`,
   `s311_rate_per_1000`, and `bike_route_m`. Each column was standardized; Ward-linkage
   hierarchical clustering yielded the six-group partition used. k=6 was selected because
   k=5 merged the single-detached Southport/Roscoe precinct into the low-density belt and
   k=7 split the two lakefront high-rise precincts. Named landmarks were then tested
   against the M1 precinct polygons by point-in-polygon (Wrigley Field; Center on
   Halsted; Halsted/Belmont; Halsted/Briar; Advocate Illinois Masonic;
   Southport/Addison; Racine/Roscoe; Racine/Addison; Belmont Harbor; Diversey Harbor;
   Nettelhorst; Broadway/Roscoe; Clark/Belmont; Clark/Roscoe; Clark/Wellington;
   Roscoe/Southport). Every precinct is assigned exactly once; no precinct is split.
   Faction labels are analytical shorthand, not official boundaries, and the cluster
   labels are not cited as model columns.

3. **Plank × faction matrix.** Five plank sections, each with the same three subsections
   (Program of record; Plank–faction matrix; Section note) and the same six faction rows.
   Each of the 30 cells has an Evidence line, a TENSION line, and an
   EDITORIAL-OPEN-QUESTION line. Pooled percentages are Σ numerator ÷ Σ denominator
   across the faction's member precincts; ranges are the minimum and maximum of the named
   precinct column. Every Evidence and TENSION cell names at least one model column with
   a value or a value range.

4. **Naming and register notes.** Facts only, drawn from F4 `org` names and
   `boundary_description_verbatim` text and S6 §2.1/§2.3/§8: Lake View vs Lakeview;
   Northalsted vs Boystown; Wrigleyville as a neighborhood name; Lakeview East as a
   chamber service area; Southport Corridor as a commercial-corridor usage; Central Lake
   View as a CLVN boundary. No naming form is treated as a position.

5. **Constraint discipline.** The strawman is marked
   "STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION" at the top and at the start
   of each section (11 occurrences). The five planks are presented in the principal's
   order with equal section depth and no ranking. The only campaign program text is the
   verbatim intake; no new position, slogan, or messaging line was drafted. The matrix
   is descriptive: it records measured footholds, measured counter-signals, and data
   gaps.

## Counts and structural checks

| check | result |
|---|---|
| precincts assigned | **21/21**, each once; faction sizes A 2, B 6, C 6, D 1, E 5, F 1 |
| planks | **5**, equal section depth (each has 2.1/2.2/2.3, 3.1/3.2/3.3, etc.) |
| matrix cells | **30** (5 planks × 6 factions) |
| matrix rows per plank | **6** (A–F), all five tables |
| Evidence/TENSION citation check | **PASS** — every Evidence and TENSION cell contains at least one backticked model column (script check on all five matrix tables) |
| Markdown table pipe counts | **PASS** — all table blocks consistent (one separator row corrected before hashing) |
| banner occurrences | **11** — top, provenance, faction map, five plank sections, naming, limitations, closing |
| `Lakeview Urbanists (DISCLOSED ASSET)` mentions in strawman | **4 exact tagged mentions; 0 untagged** |
| intake tag | quote retains the campaign's verbatim name; source note tags it **Lakeview Urbanists (DISCLOSED ASSET)** |
| 2019 legacy columns in matrix | **0** — the matrix uses F1 2024/2026, F2, F3, F4, and the swing table only |
| forbidden-language grep | only the banner/meta text and the verbatim campaign bullet "mentorship opportunities" remain; no recommendation or slogan language |

## Acceptance

| criterion | result |
|---|---|
| every placement claim cites a model column with its value (no naked assertions) | **PASS** — 30 Evidence cells and 30 TENSION cells name a column and a value or value range; the column inventory is F1 `bch_2024_yes_pct`, `m203_yes_pct`, `m204_yes_pct`, `m207_yes_pct`, `m208_yes_pct`, `ballots_2026`, `reg_2026`; F2 `renter_share_est`, `owner_households_est`, `households_est`, `median_hh_income_est`, `median_gross_rent_est`, `unit_share_50plus_est`, `unit_share_1detached_est`, `unit_share_2units_est`, `unit_share_3to4_est`, `unit_share_5to9_est`, `population_est`; F3 `crime_rate_per_1000`, `s311_rate_per_1000`, `permit_rate_per_1000`, `bike_route_m`; F4 `mapped_precincts`; swing `swing_sur_minus_bch` |
| all five planks appear with equal structural weight (same section depth) | **PASS** — five `##` plank sections, each with the same three `###` subsections and six rows |
| the DISCLOSED ASSET tag on Lakeview Urbanists appears wherever it is referenced | **PASS** — 4 exact tagged mentions in the strawman, 0 untagged; the intake's verbatim quote is followed by a tagged source note |
| no invented messaging, no slogan drafting, no recommendation language | **PASS** — program text is the verbatim intake; the matrix is descriptive; no slogan or messaging line was drafted; the banner disclaims recommendation |
| census with method + sha of strawman | **PASS** — this document; strawman sha `d0419ba2451f3cf65af50ad56777bcbf173b7896a468bff231dcb307a6f5aef2` |

## Findings and deviations

1. **No prior intake record.** The manifest said to use a `deliverables/` intake record
   "if present; else re-extract and hash." None was present. The five plank sections were
   re-extracted and hashed; the intake file is the source of record.
2. **k=6 faction choice.** The partition is a derivation aid. The single-precinct
   Wrigleyville faction (D) and the single-precinct Southport/Roscoe faction (F) are kept
   separate because k=5 merges them into adjacent groups and k=7 splits the lakefront
   high-rise pair. The labels are analytical, not official boundaries.
3. **One polygon, two named areas.** 44013 contains Wrigley Field and is 42 m from Center
   on Halsted; Wrigleyville and the northern Northalsted corridor overlap in that polygon.
   The strawman assigns 44013 to D on its permit/crime/50+ profile and says so.
4. **Recut and registration anomaly.** 44004 and 44008 are `APPROX (2025 recut)`. 44008's
   `reg_2026` 736 is below `ballots_2026` 1,220, so the faction-B turnout is reported both
   raw (84.11%) and excluding 44008 (76.70%).
5. **2026 is UNOFFICIAL.** `m203`–`m208` remain unofficial until the Board of Elections
   proclamation posts (S2d §6.0). The BCH and 2026 measures are different elections and
   electorates; the swing is not a panel.
6. **Data gaps are declared, not backfilled.** No crash/injury, bus-stop,
   vehicle-ownership, rent-burden, mental-health, youth-employment, CARE, PART,
   corporate-donation, public-financing, or participatory-budgeting column exists in the
   Stage 7 fold. The strawman marks those as EDITORIAL-OPEN-QUESTIONs. F4
   `mapped_precincts` is ESTIMATE(street-grid), and the **Lakeview Urbanists (DISCLOSED ASSET)** record has `mapped_precincts` blank.
7. **No 2019 legacy columns.** The matrix does not use the crosswalk-allocated 2019
   estimates; they are not needed for the six-faction placement model.
8. **Gate verdict not claimed here.** This census closes the draft with `S7B-OK`. The
   orchestrator's gate verdict and ledger entry are separate steps; the draft does not
   assert a PASS on the principal's behalf.

## Hashes

```
d0419ba2451f3cf65af50ad56777bcbf173b7896a468bff231dcb307a6f5aef2  deliverables/layer-C-strawman.md
3fda1cd749b8f0b80928c2497fc9651be17b0cd99555d5aea54500cf2561e96f  deliverables/S7b-plank-intake.md
```

## Census close

S7B-OK
