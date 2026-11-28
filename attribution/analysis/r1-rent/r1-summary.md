# R1 — corridor-grain rent readout

## Billing / lane (verbatim)

This seat runs on the opencode lane via OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

## Method (pre-registered, never re-tuned)

- Crosswalk: `build_renttax_ecological.py` `assign_block_groups` (l.188–209) reproduced verbatim under `~/miniconda/bin/python` (shapely 2.2.0 / numpy 2.5.1). For each `pip_audit.csv` cluster, cluster `lon`/`lat` → point-in-polygon against the 38,784 M5 2020 census-block polygons (WKT parsed, STRtree candidate filter, `polys[i].contains(point)`), ties resolve by ascending geoid, `block_full[:12]` = block-GROUP geoid; a geoid outside the 23 gated stage-4 ACS files is dropped. The geoid is carried to every pin in the cluster via `pin10_cluster_map.csv`. This is CLUSTER-level, never a parcel-centroid point-in-block; a 15-digit census block is a different method and out of scope.
- `pin10 = digits(keypin)[:10]` (the e22 `load_controls` rule).
- NO-FETCH LAW held: zero network requests; every input read from disk.
- R-B3 facts only: e14 `owner`/`taxpayer` columns are never read as identities and never quoted.

## Cell identity / multi-row rule (declared BEFORE pairing)

- Leg-A cell statistics are ROW-grain: `row_count` counts e14 ROWS; present-n / mean / median are computed over all rows in the (corridor, year) cell with the target field nonblank; blanks are excluded from that field's statistics, never imputed.
- Paired pool (parcel = pin10): per (pin10, year), the representative value for a field is the first row by (keypin, file row index) among rows where that field is present; if every row in the cell is blank the field is BLANK for that parcel-year. A pin enters the paired pool for field F iff it has a representative value for F in BOTH 2021 and 2024; it is then excluded from the unpaired pool under the same definition (xor). Delta = 2024 − 2021 as recorded; percent delta requires 2021 ≠ 0 (zero-2021 cases are counted, not divided).
- Measured multi-row structure reproduced: 52 (pin10,year) cells hold >1 e14 row (max 7); 23 duplicate (keypin,year) (max 4); 15 pin10s collapse >1 keypin. No per-pin mean/median is reported without its denominator (rows-present or pin-collapsed).
- Corridor = the `class` column of `n2-corridor-axis.csv` (CORRIDOR-COMMERCIAL / RESIDENTIAL-STREET / OTHER / UNCLASSIFIABLE-ADDRESS), the established corridor stratification. V1 re-derives these same cells over the same e14 universe; two populations for one fact is a FAIL.

## Crosswalk coverage census (accepted)

| class | count |
|---|---:|
| ASSIGNED pins | 2856 |
| UNASSIGNED pins | 2277 |
| TOTAL axis pins | 5133 |

Unassigned reasons (cluster-level, carried to pins):

| reason | pins |
|---|---:|
| CLUSTER-NO-COORDINATES | 428 |
| CLUSTER-NO-POLYGON-HIT | 796 |
| CLUSTER-OUTSIDE-ACS-BG | 1053 |
| CLUSTER-ABSENT-FROM-PIP | 0 |

e22-close cluster counts reproduced: cluster coordinates blank 140 (close 140); cluster no polygon 618 (close 618); cluster outside ACS 664 (close 664).

Crosswalk method identity: per-geoid count of ward-44 ASSIGNED pins matches `e22-blockgroup-panel.csv` `n_parcels` (WARD44_ONLY / INCLUDING_APPROX) at every geoid — 0 nonzero deltas. Crosswalk ASSIGNED pins total 2856 (all ward + citywide) vs panel ward slice 2849; the difference is citywide-assigned pins, enumerated never absorbed.

## Leg A — commercial rent/SF by corridor (assessor valuation basis)

| corridor | year | rows | adj_rent_sf n / mean / median | fmv n / mean / median | caprate n / mean |
|---|---:|---:|---|---|---|
| CORRIDOR-COMMERCIAL | 2021 | 264 | 178 / 37.2071264045 / 38 | 264 / 2948899.4324802179 / 1474964.4781249999 | 263 / 0.0832889734 |
| CORRIDOR-COMMERCIAL | 2024 | 276 | 167 / 37.3628982036 / 36 | 231 / 3193463.2034632033 / 1412000 | 231 / 0.0744588745 |
| RESIDENTIAL-STREET | 2021 | 240 | 49 / 32.1335663265 / 31.5 | 240 / 3694120.4840154671 / 2476631.7409999999 | 240 / 0.0872604167 |
| RESIDENTIAL-STREET | 2024 | 241 | 46 / 34.5870434783 / 36 | 230 / 4655440.2173913047 / 3139000 | 231 / 0.0705194805 |
| OTHER | 2021 | 255 | 82 / 34.7359969512 / 33.775 | 255 / 5519414.114328648 / 1985104.7287499998 | 250 / 0.08646 |
| OTHER | 2024 | 274 | 85 / 35.8249882353 / 36 | 246 / 6220830.9552845526 / 2393000 | 244 / 0.0719262295 |
| UNCLASSIFIABLE-ADDRESS | 2021 | 2 | 2 / 24.53 / 24.53 | 2 / 3835726.7987500001 / 3835726.7987500001 | 2 / 0.09 |
| UNCLASSIFIABLE-ADDRESS | 2024 | 1 | 1 / 39.6 / 39.6 | 1 / 4604000 / 4604000 | 1 / 0.07 |
| =ALL-CORRIDORS-TOTAL | 2021 | 761 | 311 / 35.6746784566 / 36 | 761 / 4047595.8200917151 / 1901769.375 | 755 / 0.0856192053 |
| =ALL-CORRIDORS-TOTAL | 2024 | 792 | 299 / 36.5061270903 / 36 | 708 / 4722273.5381355928 / 2211000 | 707 / 0.072291372 |

Paired 2021→2024 deltas (as recorded, two-point change — NOT a trend):

| corridor | paired adj_rent_sf n / mean Δ / median Δ | paired fmv n / mean Δ / median Δ / mean %Δ (zero-2021 excluded) |
|---|---|---|
| CORRIDOR-COMMERCIAL | 148 / 0.7408403716 / 0.3 | 207 / 455774.1606360722 / 32714.28 / 11.1884857513 (0) |
| RESIDENTIAL-STREET | 33 / 2.6571893939 / 3.462 | 216 / 1010705.2622755649 / 599269.3125 / 27.2967984743 (0) |
| OTHER | 67 / 1.0305746269 / 3.36 | 225 / 1764991.1643719103 / 453687.7524999999 / 27.8081062309 (0) |
| UNCLASSIFIABLE-ADDRESS | 1 / 10.34 / 10.34 | 1 / -978343.4975000005 / -978343.4975000005 / -17.5256771271 (0) |

BASIS: `adj_rent_sf` is the assessor's valuation-model rent, NOT observed market rent; carried in every leg-A cell. Two snapshots (2021, 2024) are not a series. e14 selection onto the assessor's commercial-valuation universe is a basis fact (1,553 rows, all with a resolvable corridor).

## Leg B — residential gross rent by corridor composition

Primary slice WARD44_ONLY / INCLUDING_APPROX = 51 panel rows; EXCLUDING_APPROX 46 and all WARD44 97 are declared sensitivity slices, never mixed into the primary; CITYWIDE_IN_UNIVERSE is the labeled comparison baseline.

Parcel-weighted mean of ACS block-group medians (n_parcels weights; explicitly NOT a corridor median), grouped by each block group's declared dominant corridor class. Dominant class = class with the most crosswalk-assigned pins; ties resolve by declared order CORRIDOR-COMMERCIAL > RESIDENTIAL-STREET > OTHER > UNCLASSIFIABLE-ADDRESS. Mixed block groups carry their split in `mixed_class_flag` and the per-class pin counts.

| dominant class | block groups | parcels (weight sum) | parcel-weighted mean of BG medians | blank-rent BGs excluded |
|---|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 1 | 23 | 2012 | 0 |
| OTHER | 23 | 1458 | 2148.037037037 | 1 |
| RESIDENTIAL-STREET | 26 | 1291 | 2032.8450813323 | 0 |

Blank ACS `median_gross_rent` (suppressed values) is excluded from the weighted mean and counted in `dominant_class_rent_blank_blockgroups` in the CSV; never zero-filled. Composition pin counts are cluster-assignment facts carried to parcels, NOT parcel-centroid measurements; 2,277 of 5,133 pins have no block group.

## OPEN — named, never narrated

- Tenant-level rents, lease series, and any pre-2021 rent observation are NOT in any gated input. The 90s/2000s rent story has NO data leg here and is declared, never narrated.
- Ecological association only: a block-group correlation is not evidence about any individual landlord; per-landlord rent behavior is not testable from public data. No causal language.
- Two assessment snapshots are not a time series; the paired delta is a measured two-point change only.
- No property-tax amount or levy rate exists in any frozen input (V1 owns the tax-basis statement).

## Conservation / falsifiers

- Leg A: 1553 of 1,553 e14 rows land in exactly one (corridor, year) cell; unresolvable 0.
- Paired census: paired parcels counted once per year-pair and disjoint from the unpaired pool under the declared rule.
- Leg B: all 196 panel rows reconciled across the four labeled slices; crosswalk coverage 2856 + 2277 = 5133.
- Crosswalk method identity: per-geoid `n_parcels` delta = 0 at every geoid vs the named panel slice.
- Determinism: byte-identical shas on re-run (see close).
- Zero network fetches; chunk-log sha re-measured at close equals the gate pin.

_Marker: close-R1-rent.md is written last; reply DONE-R1._
