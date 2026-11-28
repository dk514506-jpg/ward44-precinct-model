# VERDICT — Seat PA5 (architect; design soundness of five staged capture charges; blind to siblings)

## SUBJECTS — FULL sha256 VERIFIED FIRST ACTION (all five, before any review)

| # | subject (absolute path) | measured sha256 | brief pin | result |
|---|---|---|---|---|
| S1 | `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-C1-CRIME-PANEL-v1.md` | `345bf1c63ec8e9763b7757fa23ccfee93cb5be892ba79907c5c5e8abb0cf8dc5` | same | MATCH |
| S2 | `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md` | `a3901541a413433d9d268ffdf1544b8f894c83193586ee53326f7f2082eb9e63` | same | MATCH |
| S3 | `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md` | `26ae214aeaceaff1148599c50d1dbeee949413f7297cc5bb85eba4717b093022` | same | MATCH |
| S4 | `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md` | `371e24a4862d8df94db0fa504e6fa15e58af749f085faae24eebf7d76525b767` | same | MATCH |
| S5 | `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md` | `ccb0921d4f478553ecf866ca9cdd90b06fc5f096e26f2c705ed0ae66b043340b` | same | MATCH |

All five MATCH; review proceeds. No subject was edited; no sibling verdict (PA/PE/PJ) was read.

## LANE / BILLING (verbatim per brief)

This seat runs on the opencode lane via OpenRouter, model `openrouter/deepseek/deepseek-v4.1-flash`. Not commandcode/GOAT, not Nous, not Xiaomi local CLI. Measured live session id `ses_ddf8eb0fbffeXO` (model `deepseek/deepseek-v4.1-flash`, provider `openrouter`) in `~/.local/share/opencode/opencode.db`.

## HEADER VERDICTS

- **S1 (C1 crime panel): SOUND-WITH-AMENDMENTS** — BLOCKING S1-A1 (source ladder names no host/dataset-id/size and has no STOP-until-resolved/size gate); S1-A2 (ward-44 tract universe/census denominator unpinned).
- **S2 (G1 demographic panel): SOUND-WITH-AMENDMENTS** — BLOCKING S2-A1 (source ladder unresolved: no host/dataset-id/table-ids/size, no STOP/size gate, no no-citywide bar); S2-A2 (income real/nominal basis unlabeled).
- **S3 (X1 tax-delinquency): SOUND-WITH-AMENDMENTS** — BLOCKING S3-A1 (frozen input #2 path `attribution/captures/e22-blockgroup-panel.csv` is ABSENT at disk; real file is `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`); S3-A2 (source ladder unresolved); S3-A4 (route claim conflicts with V1 gap statement's named capture A).
- **S4 (P1 construction series): SOUND-WITH-AMENDMENTS** — BLOCKING S4-A1 (48.5% of e5 rows carry no PIN yet the charge has no pin→corridor rule or UNASSIGNED bucket); S4-A3 (pinned demolition-band artifact has no year dimension).
- **S5 (V2 vacant land): SOUND-WITH-AMENDMENTS** — BLOCKING S5-A2 (pinned class source e13-reschar carries only residential classes 202–297, no vacant-land 1xx class; class-anchored vacancy rule cannot fire as written); S5-A1 (N4/B1 dir inputs carry no measured sha).

## DISK EVIDENCE BASE (measured read-only, this run)

- **M4 boundary** `cccea265…` MATCH (1 feature, ward_id 44, MultiPolygon). **n2 axis** `bd462753…` MATCH, 5,133 data pin10; class counts measured CORRIDOR-COMMERCIAL 745 / OTHER 2196 / UNCLASSIFIABLE-ADDRESS 22 / RESIDENTIAL-STREET 2170 = 5,133.
- **e22 blockgroup panel** `1c9dc8fc…` MATCH **at `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`** (197 lines; columns incl. variant/boundary_mode/geoid/mean_effective_rate/mean_certified_value). `attribution/captures/e22-blockgroup-panel.csv` **does not exist**.
- **e5 permits** `554c8289…` MATCH; 18,336 data rows; `issue_date` years measured **2006–2026** (P1's declared window CONFIRMED); `permit_type` has 9 distinct values incl. `PERMIT – EXPRESS PERMIT PROGRAM` (en-dash) 5,456 and `PERMIT - EASY PERMIT PROCESS` 4,395; `pin_list` blank on **8,901/18,336 (48.5%)**; `reported_cost` present 17,740/18,336.
- **t13-precinct-universe** `86b8d74c…` MATCH; columns `ward_precinct,in_stage2_current,stage8_distinct_pin10_n,…,demolition_permits_n` — **no year column**; demolition_permits_n nonzero on only 3 rows. Year-dimensioned demolition artifacts at disk are `t13-year-contrast.csv` (col `year`) and `t13-precinct-year-demolition.csv` (cols `precinct,year`).
- **e13-reschar** `84c6c79b…` MATCH; 83,588 rows; years 1999–2026 with **mixed format** (`2024.0`,`2025.0`,`2026.0`); distinct `class` measured **202–297 only (no 1xx vacant-land class)**.
- **e14-commval** present (NOT pinned by V2); years 2021/2024; `parking` nonblank **0/1,553**, `parkingsf` nonblank **5/1,553** (the "e14 parking fields" rung is effectively empty).
- **N4** `attribution/captures/parcel-geometry-v1/` present (geojson + taxpin-vs-physical); **B1** `attribution/captures/building-footprints-v1/` present (footprint-by-pin + geojson). Both dependency layers exist on disk.
- **R1** crosswalk present `4da090b2…`, geoid 12-digit on 2,856 assigned + 2,276 empty (unassigned) = 5,132 of 5,133 (1 shifted by quoted-caveat comma; R1 close attests 5,133/12-digit). **V1** outputs + `v1-tax-gap-statement.md` present.
- **No e19 artifact** exists at disk (`*e19*` glob empty); e19 is named only as a future view.
- **OPEN-CHARGES.md** rows confirm G1/C1/X1/P1/V2 are staged, pins match, and item 6 holds that the **Treasurer tax-bill series capture is "not yet authored"** and is distinct from X1.

## METHOD

Charge text judged against disk READ-ONLY. All five subject shas verified FIRST ACTION (MATCH). All frozen-input pins re-derived (results above; the only broken pin is X1 input #2). The gated R1/V1 artifacts were read for cross-charge consistency (allowed). No fetches; no subject edits; no sibling verdict reads. Amendments are the gate input, never a patch.

---

# S1 — CHARGE-ATTR-C1-CRIME-PANEL-v1

## S1-A. EXECUTABILITY — FAIL AS WRITTEN (S1-A1 BLOCKING)

- §SOURCE LADDER names only `City of Chicago Data Portal crimes-2001-to-present (filterable export; geocoded blocks)` — **no host URL, no Socrata dataset id, no format, no row/size ceiling**. This is exactly the FOLD-VP1 F1/F2 blocking class ("datasets named without host/URL/dataset-id/size"). The ladder is not resolvable to host/dataset/size before bulk as written, so a seat cannot prove it is fetching the intended table rather than a same-named one.
- The probe is named (`c1-source-probe.md (first; byte-stable)`) but it is **not STOP-until-resolved** and does not require the per-source resolution row (host / dataset id / format / size / join field / year window) that FOLD-VP1 F9 and the amended VP1 charge make mandatory. "Probe precedes bulk" alone cannot fail.
- **Year coverage:** objective claims 2001–2026. The dataset is "2001-to-present", so **2026 is a partial current year** and is not declared as such; no reachable-window declaration exists.
- **Grain:** block-level obfuscated geocode is correctly acknowledged (defect 1), but the ward-filter/edge rule is self-declared (see S1-A4), so the spatial universe is not pinned.

## S1-B. SPEC COMPLETENESS — GAPS (S1-A2, S1-A3, S1-A4)

- **B1 (S1-A2): no pinned ward-44 universe/denominator.** §ANALYSIS item 3 says "counts by year × class group × tract/block-group; census reconciles to the incident row count" but the charge never pins **which tracts/block-groups constitute ward 44**. A conservation census whose denominator is chosen at runtime is not falsifiable.
- **B2 (S1-A3): "FBI-urable vs non-urable" is an un-pre-registered classification.** §PRIMARY OBJECTIVE requires "counts by FBI-urable vs non-urable classes" but the charge supplies no `primary_type → UCR-urable` mapping and does not make that mapping a deliverable (contrast P1, which makes its permit-class mapping a deliverable "applied as written, never re-tuned"). A seat's judgment call would silently define the classes.
- **B3 (S1-A4): the edge rule is a self-declared boundary mode.** `edge incidents georeferenced to the ward boundary polygon are included with the edge rule declared` — "declared" means chosen by the seat at runtime (decorative). The VINTAGE of M4 is 2022 and the block-geocode anchoring must be stated (block centroid in M4 vs incident point, which does not exist).
- **B4:** 2026 partial-year not declared (see A).

## S1-C. ACCEPTANCE FALSIFIABILITY — PASS IN INTENT, NOT YET OPERATIONAL (S1-A2, S1-A5)

- "Conservation census: every expected unit accounted or reasoned. FALSIFIER: any silent unit or count gap." "Every expected unit" has **no pinned expected total** (universe not named, S1-A2) → not yet two-sided.
- The probe falsifier ("FALSIFIER: unverified bulk") is one-clause.
- `chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event.` is the **one-clause form**, not the operational RVA form: it names no allowed-host allowlist, no per-fetch chunk-log row (incl. retries), no size ceiling, no re-run-not-paraphrase determinism. This is the same defect R1-A6/V1-A5 repaired.

## S1-D. RISK & DEFECT COVERAGE — RIGHT BONES, FOUR MISSES (S1-A6)

- Ledger 1–3 are the correct core classes (block-level geocode obfuscation; reporting-practice drift; city record ≠ neighborhood experience; counts/rates-only framing). Good.
- **Missing:** (i) **offense multiplicity** — a Socrata crime row can be one offense per incident and incidents can have several offenses; the row/incident/victim identity is undeclared; (ii) **record suppression/redaction** (masked/`N/A` geocodes, sex-offense/crime-type suppression) creates structural missingness by year; (iii) **`primary_type`/`description` vocabulary drift** across 25 years (the classification basis); (iv) **partial 2026** (see A).

## S1-E. COST/TOKEN DISCIPLINE — PASS WITH NOTE

- Cap 100 for a ~25-year ward-filtered incident pull plus aggregation and a probe. Chicago citywide is millions of rows; ward 44 is a small fraction, but the incident-level CSV is the heaviest artifact of the five capture charges. Headroom is thin but plausible; no cap change. Add the size ceiling (S1-A1) so the cap cannot be blown by an accidental citywide pull.

## S1-F. SCOPE DISCIPLINE — PINS GOOD, HOST/SCOPE BAR MISSING (S1-A1)

- Both frozen pins MATCH at disk (M4 `cccea265…`; axis `bd462753…`).
- **Missing:** a pinned host allowlist, a dataset-id pin, an explicit **no-citywide/size gate**, and a source manifest. The "no foreign host" falsifier has no allowlist to test against. This is the standing principal no-citywide bar (OPEN-CHARGES Z1 directive; FOLD-VP1 F9) unapplied.

## S1 AMENDMENTS (patch-ready)

**S1-A1 (BLOCKING — resolvable source ladder + STOP probe + size/no-citywide gate; §SOURCE LADDER).**
Exact text to change — §SOURCE LADDER:
```
- PRIMARY: City of Chicago Data Portal crimes-2001-to-present
  (filterable export; geocoded blocks).
- BOUNDING: the ward boundary polygon is the filter; edge incidents
  georeferenced to the ward boundary polygon are included with the
  edge rule declared.
```
Replacement:
```
- PRIMARY: City of Chicago Data Portal (Socrata host
  data.cityofchicago.org) crimes-2001-to-present. HOST + DATASET ID are
  PINNED BY THE PROBE, not assumed: the probe records the resolved
  resource id, export format, column list, licensed size (row count and
  MB) and the ward-44 filter clause BEFORE any bulk; a ladder rung with
  no resolved id/size is NOT DISPATCHABLE (STOP-until-resolved, never
  probe-into-bulk in one pass).
- FILTER / NO-CITYWIDE: the capture is bounded to the ward-44 tract/BG
  set (S1-A2); the full citywide table is NEVER captured. A declared
  size ceiling (probe-measured row ceiling) gates every chunk; a chunk
  exceeding the ceiling STOPS and reports, never silently spans the city.
- BOUNDING: the ward boundary polygon M4 (pinned) is the filter; the
  boundary mode is PINNED (S1-A4), not seat-chosen.
```
Why: the ladder as written names a dataset by informal title only — unexecutable as a verifiable fetch and open to a citywide pull; FOLD-VP1 F1/F2/F9 require the measured host/id/size and a size/no-citywide gate before bulk.

**S1-A2 (BLOCKING — pin the ward-44 universe + census denominator; §ANALYSIS item 3 + §ACCEPTANCE).**
Exact text to change — §ANALYSIS item 3:
```
3. c1-tract-year-counts.csv: counts by year × class group ×
   tract/block-group; census reconciles to the incident row count.
   FALSIFIER: any count gap.
```
Replacement:
```
3. c1-tract-year-counts.csv: counts by year × class group ×
   tract/block-group. UNIVERSE PINNED FIRST: enumerate the ward-44
   tract/block-group set as M4-boundary ∩ census tract/BG (the tract
   count and the full GEOID list are a deliverable, c1-universe.csv),
   and carry a reachability census (tracts with zero incidents are
   carried as zero, never dropped). Census reconciles BOTH ways: every
   incident row lands in exactly one (year, class, GEOID) cell and the
   cell sum equals the incident-row total (row count pinned in the
   probe). FALSIFIER: any count gap, any incident row outside the
   pinned universe, or any universe GEOID absent from the census.
```
Why: "every expected unit" is undefined until the ward-44 tract/BG universe is enumerated; a census with a runtime denominator cannot fail.

**S1-A3 (FBI-urability classification as a pre-registered deliverable; §PRIMARY OBJECTIVE + §ANALYSIS add item).**
Exact text to change — §PRIMARY OBJECTIVE clause:
```
aggregated in the readout to tract-year counts by FBI-urable
vs non-urable classes
```
Replacement:
```
aggregated in the readout to tract-year counts by a PRE-REGISTERED
FBI-urability classification: the mapping table primary_type (and
description where primary_type is ambiguous) → URABLE / NON-URABLE /
UNCLASSIFIED is a first deliverable (c1-class-map.csv), declared and
applied as written, never re-tuned after seeing counts; UNCLASSIFIED
is a carried class, never forced into either side.
```
Why: without a pinned mapping the two headline classes are seat judgment; every observed `primary_type` value must map to exactly one class or be carried UNCLASSIFIED.

**S1-A4 (pin boundary mode + partial 2026; §SOURCE LADDER BOUNDING + §ANALYSIS item 2).**
Exact text to change — §ANALYSIS item 2:
```
2. c1-incidents-ward44.csv: incident rows as published (no
   reclassification), ward-filtered with the edge rule applied.
```
Replacement:
```
2. c1-incidents-ward44.csv: incident rows as published (no
   reclassification), ward-filtered by a PINNED boundary mode: an
   incident is in-ward iff its published block-geocode falls on a 2020
   census block whose block centroid is inside the M4 ward-44 polygon
   (M4 vintage 2022 declared); incidents whose geocode is masked/blank
   or whose block centroid is on the boundary are counted in an
   EDGE/UNGEOLOCATED class, never silently included or dropped. YEAR
   COVERAGE declared from the probe; 2026 is a PARTIAL year and is
   labeled partial in every cell, never presented as a full year.
```
Why: "the edge rule declared" is a runtime self-declaration; M4 + 2020 blocks are pinned and the mode must be one deterministic rule, with partial 2026 labeled.

**S1-A5 (operational fetch/determinism acceptance; §ACCEPTANCE).**
Exact text to change — §ACCEPTANCE items 3–4:
```
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.
```
Replacement:
```
- [ ] Fetch discipline: hosts ONLY the probe-pinned City of Chicago
      Data Portal host; the allowed host is pinned before the first
      fetch; the chunk-log carries one row per fetch (incl. retries)
      with a sha recorded at close; no >declared-ceiling unsized bulk;
      no citywide pull. FALSIFIER: a foreign host, an unsized bulk, a
      missing chunk-log row, or any citywide-scope fetch.
- [ ] Determinism: derived CSVs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
- [ ] Zero non-portal network events: no web_search or HTTP/browser
      tool event outside the pinned host in the seat's persisted
      opencode session transcript; the only other network-host strings
      are inert text already present in frozen inputs.
```
Why: the one-clause form names no allowlist, no per-fetch chunk row, no size ceiling, and no re-run-not-rewrite rule — the operational RVA/VP1 form is required.

**S1-A6 (defect ledger append: multiplicity, suppression, vocabulary drift, partial year; §DEFECT LEDGER).**
Exact text to change — §DEFECT LEDGER item 3:
```
3. The dataset is the CITY's record, not neighborhood experience;
   framing discipline (counts/rates only) is binding.
```
Replacement (keep item 3, append 4–7):
```
3. The dataset is the CITY's record, not neighborhood experience;
   framing discipline (counts/rates only) is binding.
4. Row/incident/offense identity is not one-to-one: a row is one
   offense per incident and incidents may carry several offenses; the
   count grain (offense-rows vs incidents) is declared in every cell.
5. Record suppression and masked/blank geocodes are structural and
   year-dependent; the EDGE/UNGEOLOCATED class carries them, never
   dropped and never backfilled.
6. primary_type/description vocabulary drifts over 2001–2026; the
   pre-registered class map (c1-class-map.csv) is the basis and
   UNCLASSIFIED is carried.
7. 2026 is a partial year; partial-year cells are labeled and never
   compared as full years.
```
Why: these are the surface's real failure classes and are currently unnamed.

---

# S2 — CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1

## S2-A. EXECUTABILITY — FAIL AS WRITTEN (S2-A1 BLOCKING)

- §SOURCE LADDER names `Census Bureau open APIs/FTP` and `NHGIS-style archives if public-access` — **no host URL, no API endpoint, no dataset/table ids, no size ceiling**. ACS 5-year 2009–2024 and four decennials are ranges, not resolvable endpoints. This is the FOLD-VP1 F1/F2 blocking class again: not resolvable to host/dataset/size before bulk.
- The probe is named but **not STOP-until-resolved** and does not require per-source resolution rows (host / table id / vintage / format / size / join key).
- **No no-citywide/size gate.** A Census API query without an explicit ward-44 geography clause silently pulls countywide/statewide/tract-all; the charge has no bound.
- **No pinned ward-44 tract/BG universe**, so the panel's row universe (which GEOIDs, how many) is a runtime choice. The e22 anchor (input 2) is a grain anchor only, not the demographic universe.
- Addressee is `U.S. Census Bureau / IPACS-style open host(s) ONLY` — "IPACS-style" is not a resolvable host/identifier (if IPUMS/NHGIS is intended, name it).

## S2-B. SPEC COMPLETENESS — GAPS (S2-A2, S2-A3)

- **B1 (S2-A2, material basis label): income across decades is un-based.** §ANALYSIS item 2 carries "median household income" for 1990–2024 with no real/nominal declaration. A 35-year income series that mixes nominal dollars across decades is a basis error; the charge must declare nominal-as-published vs deflated-to-a-stated-base-year (and the deflator source), or the trend is uninterpretable.
- **B2 (S2-A2): share denominators unpinned.** "race/ethnicity shares", "owner/renter units", "vacancy rate", "bachelor's+ share" are ratios whose denominators (total population / total housing units / occupied units / adults-25+) must be named, or different seats produce non-comparable shares.
- **B3 (S2-A3): the boundary crosswalk is named but unpinned.** `handled by the declared crosswalk rule (2010 tracer where published)` — no crosswalk dataset/host id is pinned; `g1-boundary-crosswalk.md` records a decision but the source of the crosswalk is a runtime choice.
- **B4:** era-split is offered as an alternative ("or carried as era-split panels"), which is sound, but the probe must choose and declare it before bulk (ties to S2-A1 STOP).

## S2-C. ACCEPTANCE FALSIFIABILITY — PASS IN INTENT, NOT YET OPERATIONAL (S2-A4)

- The four acceptance items are the same template as S1: probe (one-clause), conservation census with no pinned universe/denominator, determinism, and the one-clause "chunk-log sha recorded … no foreign host" form.
- **The operational RVA form is required** (allowed-host allowlist, per-fetch chunk row, size/no-citywide ceiling, re-run-not-rewrite determinism).

## S2-D. RISK & DEFECT COVERAGE — GOOD BONES, THREE MISSES (S2-A5)

- Ledger 1–3 are the right core classes (boundary-vintage change; ACS MOE; 1990 reconstruction). Good.
- **Missing:** (i) **ACS 5-year period estimates overlap** — consecutive 5-year vintages share four years and are not independent snapshots; comparing 2014–2018 to 2019–2023 as "change" double-counts; (ii) **2020 tract vintage vs 2010** (the tract boundary change is named, but the ACS 2010-vintage vs 2020-vintage table break is not); (iii) **group quarters / universe definitions** change across decennials and ACS (e.g., income universe, tenure universe), which moves the denominators.

## S2-E. COST/TOKEN DISCIPLINE — PASS WITH NOTE

- Cap 100 for four decennials + up to 16 ACS 5-year vintages × six metrics + a crosswalk. This is the **most call-intensive** of the five charges (many small API pulls), but token cost is turn-bound, not byte-bound; cap 100 is plausible with modest headroom. No cap change; the size/no-citywide gate (S2-A1) protects the cap.

## S2-F. SCOPE DISCIPLINE — ANCHOR PIN GOOD; HOST/SCOPE BAR MISSING (S2-A1)

- Frozen input 1 (M4 `cccea265…`) and input 2 (e22 panel `1c9dc8fc…` at the **analysis** path) both MATCH at disk. The e22 "2010+ block-group anchor" use is coherent.
- **Missing:** pinned host/table ids, a source manifest, and an explicit no-citywide/size gate. Same standing principal directive as S1-F.

## S2 AMENDMENTS (patch-ready)

**S2-A1 (BLOCKING — resolvable source ladder + STOP probe + no-citywide/size gate; §SOURCE LADDER + addressee).**
Exact text to change — §SOURCE LADDER:
```
- PRIMARY: Census Bureau open APIs/FTP (decennial 1990/2000/2010/2020
  tract files; ACS 5-year series 2009-2024); NHGIS-style archives if
  public-access (license line recorded).
- GRAIN CHECK IN PROBE: tract grain with 1990 reachability declared;
  boundary vintage changes (1990/2000 tracts differ from 2010+) are
  handled by the declared crosswalk rule (2010 tracer where published)
  or carried as era-split panels, never silently spliced.
```
Replacement:
```
- PRIMARY: U.S. Census Bureau open host (api.census.gov / www2.
  census.gov FTP). HOST + DATASET/TABLE IDs are PINNED BY THE PROBE,
  not assumed: the probe records, per rung, the resolved endpoint,
  decennial summary-file or ACS table id, vintage, format, licensed
  size, and the ward-44 geography clause (tract/BG GEOID list) BEFORE
  any bulk; a rung with no resolved id/table/size is NOT DISPATCHABLE
  (STOP-until-resolved). "NHGIS-style archive" is usable only if the
  probe resolves a public host and records its license line; otherwise
  that rung is EMPTY: unreachable.
- FILTER / NO-CITYWIDE: every query is bound to the pinned ward-44
  tract/BG GEOID set; the full county/state/national table is NEVER
  pulled. A declared size ceiling gates every request; a request
  exceeding it STOPS.
- GRAIN CHECK IN PROBE: tract/BG grain with 1990 reachability declared;
  boundary-vintage change (1990/2000 vs 2010/2020) is handled by a
  PINNED crosswalk source (S2-A3) or era-split panels, never silently
  spliced. The probe SELECTS and DECLARES crosswalk-vs-era-split before
  bulk.
```
AND exact text to change — addressee line:
```
addressee seat: one capture seat (U.S. Census Bureau / IPACS-style open host(s) ONLY)
```
Replacement:
```
addressee seat: one capture seat (U.S. Census Bureau open host(s) — and a named public NHGIS/IPUMS host only if the probe resolves it and records its license — ONLY)
```
Why: the ladder names programs, not resolvable endpoints; with no host/table ids, STOP rule, or no-citywide/size gate a seat can silently pull a non-ward universe (FOLD-VP1 F1/F2/F9).

**S2-A2 (income basis + share denominators; §ANALYSIS item 2).**
Exact text to change — §ANALYSIS item 2:
```
2. g1-demographic-panel.csv: geography × year × metric (population,
   median household income, race/ethnicity shares, owner/renter units,
   vacancy rate, bachelor's+ share), with source-table citation per
   row and era/vintage labels.
```
Replacement:
```
2. g1-demographic-panel.csv: geography × year × metric (population,
   median household income, race/ethnicity shares, owner/renter units,
   vacancy rate, bachelor's+ share), with source-table citation per row
   and era/vintage labels. INCOME BASIS: income is carried BOTH
   nominal-as-published AND deflated to a stated base year (deflator
   named and pinned in the probe) — a nominal-only cross-decade series
   is barred. SHARE DENOMINATORS pinned per metric: race shares over
   total population; owner/renter over occupied housing units; vacancy
   over total housing units; bachelor's+ over population age 25+; each
   denominator cited with its source table.
```
Why: a 1990–2024 income series in mixed nominal dollars is a basis error, and undefined share denominators make cross-seat/cross-decade comparison meaningless.

**S2-A3 (pin the boundary crosswalk source; §ANALYSIS item 3 + §FROZEN INPUTS).**
Exact text to change — §ANALYSIS item 3:
```
3. g1-boundary-crosswalk.md: the tract-vintage handling record
   (crosswalk used or era-split declared).
```
Replacement:
```
3. g1-boundary-crosswalk.md: the tract-vintage handling record. If a
   crosswalk is used, its source host + dataset id + vintage and a
   sha of the crosswalk file are PINNED in this deliverable's header
   (recorded at first read, re-measured at close); if era-split is
   used, the split boundaries are enumerated. A "declared rule" with
   no pinned crosswalk source is not admissible.
```
Why: `the declared crosswalk rule` currently lets the seat choose any crosswalk at runtime; the source must be resolvable and pinned.

**S2-A4 (operational fetch/determinism acceptance; §ACCEPTANCE items 3–4).**
Exact text to change — §ACCEPTANCE items 3–4:
```
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.
```
Replacement:
```
- [ ] Fetch discipline: hosts ONLY the probe-pinned Census host (and a
      probe-resolved public archive host if used); the allowed host is
      pinned before the first fetch; the chunk-log carries one row per
      request (incl. retries) with a sha recorded at close; every query
      is ward-GEOID-bounded with the declared size ceiling; no
      countywide/statewide/national pull. FALSIFIER: a foreign host, an
      out-of-ward query, an unsized bulk, or a missing chunk-log row.
- [ ] Determinism: derived CSVs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
- [ ] Zero non-host network events: no web_search or HTTP/browser tool
      event outside the pinned host in the persisted opencode session
      transcript; only inert frozen-input host text appears in outputs.
```
Why: port the operational form (R1-A6/V1-A5, VP1 item 6); the one-clause form cannot test host allowlist or scope.

**S2-A5 (defect ledger append: ACS period overlap, 2020 vintage break, group quarters; §DEFECT LEDGER).**
Exact text to change — §DEFECT LEDGER item 3:
```
3. 1990 tract income data at tract grain is partially reconstructed in
   modern archives; reachability declared in the probe.
```
Replacement (keep item 3, append 4–6):
```
3. 1990 tract income data at tract grain is partially reconstructed in
   modern archives; reachability declared in the probe.
4. ACS 5-year period estimates OVERLAP: consecutive vintages share four
   years and are not independent snapshots; year-to-year differences
   between overlapping vintages are not change and are barred as trend.
5. The 2010-tract vs 2020-tract boundary break (not only 1990/2000)
   changes table GEOIDs; the pinned crosswalk/era-split governs both
   breaks.
6. Group-quarters and income/tenure universe definitions change across
   decennials and ACS; the denominator carried per metric states its
   universe.
```
Why: these are the demographic surface's real failure classes beyond boundary vintage and MOE.

---

# S3 — CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1

## S3-A. EXECUTABILITY — FAIL AS WRITTEN (S3-A1 + S3-A2 BLOCKING)

- **FAIL-1 (S3-A1, BLOCKING): frozen input #2 does not exist at the pinned path.** The charge pins `attribution/captures/e22-blockgroup-panel.csv — sha256 1c9dc8fc…`. Measured at disk: that path is **ABSENT**; the real file is `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv` with the **same sha `1c9dc8fc…`**. So the pin itself is correct but the **path is wrong** → the FIRST-ACTION sha verification fails at the stated path and the charge is not dispatchable as written. (G1 pins the same sha at the correct analysis path.)
- **FAIL-2 (S3-A2): the source ladder is unresolved.** §SOURCE LADDER names `Cook County Treasurer open-data delinquency/scavenger exports; Cook County Clerk recorded-tax-judgment lists` — **no host URL, no Socrata/dataset id, no format, no size ceiling**, and no STOP-until-resolved probe. FOLD-VP1 F1/F2 blocking class.
- No no-citywide/size gate (countywide Treasurer/Clerk tables are large); no pinned ward-44 PIN universe (the axis is pinned as an input but the capture scope is not bound to it).
- **Dead pin:** the e22 panel is pinned as "the appeal/reduction panel cross-reference", but §ANALYSIS never consumes it (no join, no column). An input that is pinned but never used is a scope leak — either use it with a declared join or strike it (folded into S3-A1).

## S3-B. SPEC COMPLETENESS — GAPS (S3-A3)

- **B1 (S3-A3): amount semantics undeclared.** `PIN × year → delinquent flag/amount as published` does not say whether "amount" is tax, total due, tax+penalty+interest, or a per-installment figure; and `blank = ?` is unstated (blank must stay blank, never 0).
- **B2 (S3-A3): scavenger outcome vocabulary unpinned.** `x1-scavenger-record.csv: … outcome as published` carries no outcome code list; "as published" over a 1990–2026 window is drift-prone.
- **B3:** PIN identity/format drift (14-char vs 10-char pin10), duplicate rows, and the forfeiture-vs-scavenger distinction are unnamed. R-B3 purchaser handling is correct and good.

## S3-C. ACCEPTANCE FALSIFIABILITY — PASS IN INTENT, NOT YET OPERATIONAL (S3-A5)

- Same four-item template: one-clause probe, conservation census with no pinned denominator, determinism, and the one-clause "chunk-log sha recorded … no foreign host" form. The operational RVA/VP1 form is required (allowed-host allowlist, per-fetch chunk row, size/no-citywide ceiling, re-run-not-rewrite).

## S3-D. RISK & DEFECT COVERAGE — GOOD BONES, FOUR MISSES (S3-A6)

- Ledger 1–3 are the right core classes (list year-lag; as-published amounts; sparse pre-digital scavenger). Good.
- **Missing:** (i) **status-vs-list basis** — a delinquent-property list is an annual snapshot, not current status; redemption/reversal after publication is invisible; (ii) **forfeiture vs scavenger-sale vs tax-judgment** are distinct mechanisms and the charge names only scavenger; (iii) **duplicate/PIN-format drift**; (iv) **blank amount ≠ 0** (must stay blank).

## S3-E. COST/TOKEN DISCIPLINE — PASS WITH NOTE

- Cap 100 for multi-decade delinquency lists + scavenger cycles + a probe. Plausible; the size/no-citywide gate (S3-A2) is needed to keep the countywide tables from blowing the cap. No cap change.

## S3-F. SCOPE DISCIPLINE — ONE BROKEN PIN + ROUTE CONFLICT WITH V1 (S3-A1, S3-A4)

- Input 1 (axis `bd462753…`) MATCH. Input 2 sha is right but the path is absent (S3-A1).
- **Cross-charge conflict (S3-A4):** §PRIMARY OBJECTIVE says the delinquency route is `the same route that can later carry the tax-bill series (named companion capture)`. The **gated V1 gap statement** (`v1-tax-gap-statement.md`, read at disk) names the tax-bill capture as **Capture A — Cook County Treasurer tax-bill history, per PIN** (a specific dataset: `bill_amount, tax_amount, levy_rate, taxing_district_id, installment, payment_status…`) and Capture B — Assessor tax-calculation export. X1's delinquency/scavenger exports are a **different dataset on the same host**, not the tax-bill series. `OPEN-CHARGES.md` item 6 confirms the Treasurer tax-bill capture is "not yet authored" and distinct from X1. The "same route" claim conflates two named captures and must be made precise, or downstream discovery will treat the delinquency export as the tax-bill source.

## S3 AMENDMENTS (patch-ready)

**S3-A1 (BLOCKING — correct the frozen input path and resolve the dead pin; §FROZEN INPUTS item 2).**
Exact text to change — §FROZEN INPUTS item 2:
```
2. attribution/captures/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9 (the appeal/reduction panel cross-reference)
```
Replacement (either branch):
```
2. attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9
   (the appeal/reduction panel cross-reference). MEASURED at gate: the
   path above; the charge's prior path
   attribution/captures/e22-blockgroup-panel.csv is ABSENT at disk and
   is a STOP if pinned. USE DECLARED: the cross-reference is a
   per-geoid lookup of mean_effective_rate / appeal_success_rate joined
   to the delinquency panel by the block-group of each PIN (12-digit
   geoid); if no join is intended, STRIKE this input — a pinned-but-
   unused input is a scope leak, not a licence.
```
Why: the pinned path is absent at disk, so the mandatory sha-first verification fails; and an input the analysis never consumes is a leak. Either fix the path and declare the join, or strike it.

**S3-A2 (BLOCKING — resolvable source ladder + STOP probe + no-citywide/size gate; §SOURCE LADDER).**
Exact text to change — §SOURCE LADDER:
```
- PRIMARY: Cook County Treasurer open-data delinquency/scavenger
  exports; Cook County Clerk recorded-tax-judgment lists.
- GRAIN CHECK IN PROBE: PIN grain and earliest reachable year
  declared; pre-digital depth named OPEN if absent.
```
Replacement:
```
- PRIMARY: Cook County Treasurer open-data delinquency/scavenger
  exports; Cook County Clerk recorded-tax-judgment lists. HOST +
  DATASET IDs are PINNED BY THE PROBE, not assumed: the probe records,
  per rung, the resolved host URL, dataset id, format, licensed size,
  PIN-join field, and earliest reachable year BEFORE any bulk; a rung
  with no resolved id/size is NOT DISPATCHABLE (STOP-until-resolved).
- FILTER / NO-CITYWIDE: every pull is bound to the ward-44 axis PIN
  universe (S pin); the full countywide Treasurer/Clerk table is NEVER
  captured. A probe-declared size ceiling gates every chunk; a chunk
  exceeding it STOPS.
- GRAIN CHECK IN PROBE: PIN grain and earliest reachable year
  declared; pre-digital depth named OPEN if absent.
```
Why: same F1/F2/F9 class as S1/S2 — a dataset named by informal title with no id/size and no scope bound is unexecutable and citywide-dangerous.

**S3-A3 (amount/scavenger vocabulary + blanks + PIN/duplicate guards; §ANALYSIS items 2–3 + §DEFECT LEDGER).**
Exact text to change — §ANALYSIS item 2:
```
2. x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as
   published.
```
Replacement:
```
2. x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as
   published. AMOUNT SEMANTICS declared per source column (tax only vs
   total due vs tax+penalty+interest, per installment or annual);
   blank amount stays BLANK, never 0. PIN normalization (14-char vs
   pin10 = digits(pin)[-10:-1] rule pinned) and duplicate (pin, year)
   handling declared before any count.
```
AND exact text to change — §ANALYSIS item 3 clause:
```
3. x1-scavenger-record.csv: scavenger-sale cycles — PIN, sale date,
   outcome as published; R-B3 (purchaser names are RECURRING-NAME
   facts, never identities).
```
Replacement:
```
3. x1-scavenger-record.csv: scavenger-sale cycles — PIN, sale date,
   outcome as published under a PINNED outcome code list (raw code
   carried verbatim AND its declaration); distinguish FORFEITURE vs
   SCAVENGER-SALE vs TAX-JUDGMENT mechanisms (named, never merged);
   R-B3 (purchaser names are RECURRING-NAME facts, never identities).
```
Why: "amount as published" and "outcome as published" leave the semantics and vocabulary to the seat; blanks coerced to 0 and merged mechanisms are silent basis errors.

**S3-A4 (reconcile the route claim with V1's named capture A; §PRIMARY OBJECTIVE).**
Exact text to change — §PRIMARY OBJECTIVE clause:
```
the distress-to-investor-acquisition mechanism
layer, and the same route that can later carry the tax-bill series
(named companion capture).
```
Replacement:
```
the distress-to-investor-acquisition mechanism
layer. ROUTE NOTE: this is the Treasurer/Clerk DELINQUENCY/SCAVENGER
record, a DIFFERENT dataset from the tax-bill series named in V1's
gap statement (Capture A: Cook County Treasurer tax-bill history per
PIN — bill_amount/tax_amount/levy_rate/installment/payment_status).
It shares the Treasurer host but is NOT the tax-bill route and is
never presented as one; the tax-bill capture remains a separate named
charge (OPEN-CHARGES item 6).
```
Why: the gated V1 gap statement names the tax-bill route as the Treasurer tax-bill-history dataset; X1's delinquency export is a distinct product. Conflating them risks sourcing the tax series from the wrong table.

**S3-A5 (operational fetch/determinism acceptance; §ACCEPTANCE items 3–4).**
Exact text to change — §ACCEPTANCE items 3–4:
```
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.
```
Replacement:
```
- [ ] Fetch discipline: hosts ONLY the probe-pinned Treasurer/Clerk
      host(s); the allowed host is pinned before the first fetch; the
      chunk-log carries one row per fetch (incl. retries) with a sha
      recorded at close; every pull is ward-axis-PIN-bounded within the
      declared size ceiling; no countywide pull. FALSIFIER: a foreign
      host, an out-of-ward pull, an unsized bulk, or a missing
      chunk-log row.
- [ ] Determinism: derived CSVs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
- [ ] Zero non-host network events: no web_search or HTTP/browser tool
      event outside the pinned host in the persisted opencode session
      transcript; only inert frozen-input host text appears in outputs.
```
Why: port the operational form; the one-clause form cannot test host allowlist or scope.

**S3-A6 (defect ledger append: list-vs-status, mechanism split, PIN/duplicate, blanks; §DEFECT LEDGER).**
Exact text to change — §DEFECT LEDGER item 3:
```
3. Scavenger outcomes are sparsely recorded pre-digital; completeness
   labels carried.
```
Replacement (keep items 1–3, append 4–6):
```
3. Scavenger outcomes are sparsely recorded pre-digital; completeness
   labels carried.
4. A delinquent-property list is an annual PUBLICATION snapshot, not
   current status; post-publication redemption/reversal is invisible
   and is stated, never corrected.
5. Forfeiture, scavenger-sale, and recorded tax-judgment are distinct
   mechanisms with distinct records; they are named separately and
   never merged into one "distress" count.
6. PIN-format drift (14-char vs pin10) and duplicate (pin, year) rows
   are handled by the pinned normalization/dedup rule; blank amounts
   stay blank, never 0.
```
Why: these are the delinquency surface's real failure classes and are currently unnamed.

---

# S4 — CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1

## S4-A. EXECUTABILITY — PASS ON PINS, ONE BROKEN CROSS-REF (S4-A3)

- All three frozen pins MATCH at disk: e5 `554c8289…` (18,336 rows), axis `bd462753…` (5,133 pin10), t13-precinct-universe `86b8d74c…`.
- **Year coverage CONFIRMED:** e5 `issue_date` spans **2006–2026** exactly as the objective declares; `reported_cost` present on 17,740/18,336 (96.7%). The declared 2006–2026 window is truthful.
- **FAIL (S4-A3): the pinned demolition-band artifact has no year dimension.** §ANALYSIS item 3 cross-references "the demolition-band years" using frozen input 3 `t13-precinct-universe.csv`, but that file's columns are `ward_precinct,in_stage2_current,stage8_distinct_pin10_n,…,demolition_permits_n` — **no `year` column**; demolition_permits_n is nonzero on only 3 rows. The year-dimensioned demolition artifacts at disk are `t13-year-contrast.csv` (col `year`) and `t13-precinct-year-demolition.csv` (cols `precinct,year`). As written the "band years" cross-reference cannot be computed from the pinned file.

## S4-B. SPEC COMPLETENESS — TWO MATERIAL GAPS (S4-A1, S4-A2)

- **B1 (S4-A1, material grain guard): `pin_list` is blank on 8,901/18,336 (48.5%) of e5 rows.** The series is "year × corridor × class", but the charge never declares the permit→corridor join (e5 `pin_list` → pin10 → axis `class`) nor how the **48.5% pin-less rows** are placed. Without a rule, half the corpus has no corridor and the corridor denominators are undefined.
- **B2 (S4-A2): the permit-class mapping must handle channel labels, not only work types.** Measured `permit_type` has 9 distinct values, including `PERMIT – EXPRESS PERMIT PROGRAM` (5,456, **en-dash**) and `PERMIT - EASY PERMIT PROCESS` (4,395, **ASCII hyphen**) — these are **process channels, not work classes** (10,851 rows, 59%). Mapping them to OTHER is defensible only if declared as a channel class, never inferred to be alteration/construction from `work_description`. The charge says "unmapped types are declared, never forced" (good) but does not require each observed value to map to exactly one class (no double count) nor handle the en-dash variant.
- `reported_cost` blanks (596 rows) and zero-values must be declared (present-n, never imputed) — covered in spirit by "values as recorded, never imputed" but not in the falsifier.

## S4-C. ACCEPTANCE FALSIFIABILITY — TOO THIN (S4-A4)

- §ACCEPTANCE has only two items (determinism; zero-fetch). **There is no conservation census at all** — no gate that every one of the 18,336 e5 rows lands in exactly one (year × corridor × class) cell or an UNASSIGNED bucket. This is the primary defect: the other four charges carry a census; P1 does not.
- The determinism/NO-FETCH lines are the **one-clause form** (not the operational RVA form with re-run-not-rewrite + session-transcript audit).

## S4-D. RISK & DEFECT COVERAGE — GOOD BONES, THREE MISSES (S4-A5)

- Ledger 1–3 are correct (declared values self-reported; vocabulary drift; issue-year pipelining). Good.
- **Missing:** (i) **48.5% no-PIN corridor loss** (the dominant basis fact for a per-corridor series); (ii) **EXPRESS/EASY channel vs work class** (a channel label is not a construction type); (iii) `reported_cost` blank/zero handling and `permit_status` blanks (t13 precinct-year shows high `permit_status_blank_n`).

## S4-E. COST/TOKEN DISCIPLINE — PASS, HEADROOM

- Cap 60 for an 18,336-row on-disk analysis (no fetch) plus the class census and series. Lighter than R1; headroom real. Adding the conservation census (S4-A4) does not threaten the cap.

## S4-F. SCOPE DISCIPLINE — PINS GOOD; ONE WRONG ARTIFACT (S4-A3)

- Paths/shas: all three MATCH. Non-goals are sound (no cost-truth, no cross-corpus joins beyond axis).
- The only scope defect is the wrong demolition-band artifact (a file that carries no year dimension).

## S4 AMENDMENTS (patch-ready)

**S4-A1 (BLOCKING — pin→corridor join + UNASSIGNED bucket + conservation census; §ANALYSIS item 2 + §ACCEPTANCE).**
Exact text to change — §ANALYSIS item 2:
```
2. p1-value-series.csv: year × corridor × class — permit count and
   declared construction-value sum (present-n declared per cell;
   values as recorded, never imputed).
```
Replacement:
```
2. p1-value-series.csv: year × corridor × class — permit count and
   declared construction-value sum (present-n declared per cell;
   values as recorded, never imputed). CORRIDOR JOIN DECLARED:
   corridor = axis `class` reached via e5 pin_list → pin10 (digits
   rule) → axis; a permit whose pin_list is BLANK or whose pin10 is
   not in the 5,133 axis lands in a first-class UNASSIGNED-NO-PIN
   corridor bucket (measured 8,901/18,336 = 48.5% of e5 rows carry a
   blank pin_list). UNASSIGNED is a corridor value, never dropped and
   never backfilled. Conservation: the sum over all corridor buckets
   (incl. UNASSIGNED-NO-PIN) equals the e5 row total per year.
```
AND exact text to change — §ACCEPTANCE:
```
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha unchanged. FALSIFIER: any fetch event or sha change.
```
Replacement:
```
- [ ] Conservation census: every one of the 18,336 e5 rows lands in
      exactly one (year × corridor × class) cell or the
      UNASSIGNED-NO-PIN / UNMAPPED-TYPE bucket; the sum of all buckets
      equals 18,336 and each year's bucket sum equals that year's row
      count (measured 2006=307 … 2026=619). FALSIFIER: any row counted
      twice, any row missing from every bucket, or any bucket-sum gap.
- [ ] Determinism: outputs re-produced by RE-RUNNING the same build
      procedure (not paraphrase/re-write); byte-identical shas.
      FALSIFIER: any re-run sha drift.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or any
      HTTP/browser/search tool event in the seat's persisted opencode
      session transcript; the only network-host strings are inert text
      already present in frozen inputs. FALSIFIER: any fetch/search
      event or any re-run sha drift.
```
Why: half the corpus carries no PIN, so a per-corridor count without an UNASSIGNED bucket silently reports a universe that is not the corpus; and the charge currently has no conservation gate (every other subject does).

**S4-A2 (permit-class mapping must cover all 9 values, exactly once, handle the en-dash, and treat channel labels as channels; §ANALYSIS item 1 + §DEFECT LEDGER).**
Exact text to change — §ANALYSIS item 1:
```
1. p1-permit-class-census.csv: the e5 permit-type vocabulary census
   (declared mapping of permit_type values to NEW-CONSTRUCTION /
   ALTERATION / DEMOLITION-ADJACENT / OTHER; the mapping table is a
   deliverable, applied as written, never re-tuned).
```
Replacement:
```
1. p1-permit-class-census.csv: the e5 permit-type vocabulary census.
   The 9 observed values are (measured): PERMIT - NEW CONSTRUCTION
   (975); PERMIT - RENOVATION/ALTERATION (3,786); PERMIT -
   WRECKING/DEMOLITION (653); PERMIT – EXPRESS PERMIT PROGRAM (5,456,
   EN-DASH, a process CHANNEL not a work class); PERMIT - EASY PERMIT
   PROCESS (4,395, a CHANNEL); PERMIT - SIGNS (1,945); PERMIT -
   ELEVATOR EQUIPMENT (630); PERMIT - SCAFFOLDING (364); PERMIT -
   REINSTATE REVOKED PMT (132). The mapping table maps EACH value to
   EXACTLY ONE class (NEW-CONSTRUCTION / ALTERATION /
   DEMOLITION-ADJACENT / OTHER-WORK / OTHER-CHANNEL), is a deliverable
   applied as written, never re-tuned; an unmapped value is carried
   UNMAPPED, counted, never forced. EXPRESS/EASY are OTHER-CHANNEL and
   are NEVER reclassified as construction/alteration from
   work_description. Matching is exact-string including the en-dash
   variant; the census reports the value counts and the class totals.
```
Why: 59% of permits carry a channel label, not a work type; a mapping that ignores the en-dash or infers work class from free text silently manufactures construction counts.

**S4-A3 (correct the demolition-band cross-reference input; §FROZEN INPUTS item 3 + §ANALYSIS item 3).**
Exact text to change — §FROZEN INPUTS item 3:
```
3. attribution/analysis/t13-demolition/t13-precinct-universe.csv
   sha256 86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476
```
Replacement:
```
3. attribution/analysis/t13-demolition/t13-year-contrast.csv (the
   demolition-BAND year series: columns year,wrecking_permits_n,
   description_demolition_permits_n,wrecking_permits_with_pin10_n,
   renovation_first_yes_pins_n,e19_transitions_n) — sha recorded at
   first read; AND attribution/analysis/t13-demolition/
   t13-precinct-year-demolition.csv (precinct × year demolition share)
   — sha recorded at first read. NOTE: the previously pinned
   t13-precinct-universe.csv carries NO year column and cannot supply
   "demolition-band years"; it may be retained only as a precinct
   roster, never as a band-year source.
```
AND exact text to change — §ANALYSIS item 3 clause:
```
3. p1-summary.md: the series readout; the demolition-band years
   cross-referenced as counts only; every OPEN named.
```
Replacement:
```
3. p1-summary.md: the series readout; the demolition-band years
   cross-referenced as counts only from t13-year-contrast.csv /
   t13-precinct-year-demolition.csv (the year-dimensioned artifacts);
   every OPEN named.
```
Why: the pinned file has no year dimension, so the declared cross-reference is unexecutable; the band years live in the year-dimensioned t13 artifacts.

**S4-A4 (add the conservation falsifier + operational form; folded into S4-A1/S4-A5 above).** See S4-A1 (census) and S4-A5 (operational fetch/determinism). No separate item.

**S4-A5 (operational NO-FETCH/determinism already given in S4-A1's acceptance replacement; defect ledger append; §DEFECT LEDGER).**
Exact text to change — §DEFECT LEDGER item 3:
```
3. Permit year = issue year; pipelining effects are named, not
   modeled.
```
Replacement (keep items 1–3, append 4–6):
```
3. Permit year = issue year; pipelining effects are named, not
   modeled.
4. 48.5% of e5 rows carry a blank pin_list; the UNASSIGNED-NO-PIN
   corridor is a first-class bucket and corridor shares are stated
   over the pin-bearing universe only, never over the whole corpus.
5. EXPRESS PERMIT PROGRAM / EASY PERMIT PROCESS are process CHANNELS,
   not work classes; they are OTHER-CHANNEL and their underlying work
   type is unknown, never inferred from description.
6. reported_cost is blank on 596 of 18,336 rows and may be 0 as
   recorded; present-n is declared per cell and blanks/zeros are never
   imputed. permit_status is blank on many rows; status is not a basis
   for inclusion.
```
Why: the corpus's dominant structural facts (no-PIN, channel labels, blank cost/status) must be named in the ledger, not only implied.

---

# S5 — CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1

## S5-A. EXECUTABILITY — CONDITIONAL, ONE BLOCKING FEASIBILITY FAIL (S5-A2)

- **Dependency layers exist and are gated at disk:** `attribution/captures/parcel-geometry-v1/` (N4: `n4-parcels-ward44.geojson`, `n4-taxpin-vs-physical.csv`) and `attribution/captures/building-footprints-v1/` (B1: `b1-footprint-by-pin.csv`, `b1-footprints-ward44.geojson`) are both present. The STOP-guard is correct.
- **FAIL-1 (S5-A2, BLOCKING): the pinned class source carries no vacant-land class.** Frozen input 4 is `e13-reschar-ward-universe.csv` = "class codes as the assessor's own vacancy signal". Measured distinct `class` values are **202–297 only** (residential codes; min 202, no 1xx vacant-land class). The VACANT rule is "no footprint polygon AND assessor class in the vacant-compatible set (declared list from the class census)". From this source the vacant-compatible set has **no vacant-land codes to draw from**, so the class-anchored leg cannot fire as written (it would either be empty or force non-vacant residential codes into "vacant"). This is a feasibility blocker, not a wording nit.
- **FAIL-2 (S5-A1): the N4/B1 inputs are directories with no measured sha.** `(N4 outputs; sha pinned in the close at first read)` / `(B1 outputs; sha pinned in the close at first read)` cannot be verified at dispatch. VP1's accepted convention for a container/per-file dependency is the container-invariant form (file count + per-file sha map pinned at dispatch), not "pinned at first read in the close".
- **FAIL-3 (S5-A4): the parking rung leans on an effectively empty field.** §ANALYSIS item 2 uses "…or e14 parking fields"; e14 is **not in the frozen set** and, measured, `parking` is nonblank on **0/1,553** rows and `parkingsf` on **5/1,553**. The e14 parking rung contributes nothing and its input is unpinned.

## S5-B. SPEC COMPLETENESS — GAPS (S5-A3, S5-A4, S5-A5)

- **B1 (S5-A3): no e13 class-year rule.** e13 is `(pin, year, card)` with years 1999–2026 in **mixed format** (`2024.0`,`2025.0`,`2026.0`). The `class` can change by year; V2 uses "assessor class" with no year guard (B1/N4's convention was a per-PIN latest-year rule). Without a year rule, "the class" is ambiguous.
- **B2 (S5-A4): "declared threshold" for the footprint ratio is a runtime self-declaration** — a gate that cannot fail (the seat can pick any threshold). It must be pinned or made a deliverable applied as written.
- **B3 (S5-A5): the class census is referenced but is not a deliverable.** `declared list from the class census` presumes a class census that isn't listed among the outputs; add it as a first deliverable (like P1's class census).
- **B4 (S5-A5): the universe is unnamed.** The acceptance counts "every axis PIN" but V2 joins N4 *physical* parcels (tax-PIN vs physical dedup) to the axis; it must say whether the count universe is the 5,133 axis pin10 or the N4 physical-parcel set (and reconcile the two).

## S5-C. ACCEPTANCE FALSIFIABILITY — GOOD CENSUS, NEEDS NAMED UNIVERSE + OPERATIONAL FORM (S5-A5, S5-A6)

- `Every axis PIN appears exactly once as BUILT / VACANT / PARKING-SUSPECT, or is declared UNRESOLVED with reason. FALSIFIER: any silent PIN.` is the right two-sided shape **once the universe is named** (S5-A5).
- The class-anchored falsifier ("a footprint-absent non-vacant-class PIN labeled VACANT") is genuinely mechanical and good.
- Determinism/NO-FETCH are the one-clause form; operational RVA form required.

## S5-D. RISK & DEFECT COVERAGE — GOOD BONES, THREE MISSES (S5-A7)

- Ledger 1–3 are the right classes (footprint vintage gaps; parking proxy; tax-status lag). Good.
- **Missing:** (i) **the pinned class source has no vacant-land codes** (the vacancy rule's own basis, S5-A2); (ii) **e14 parking is ~empty** (0/1,553 and 5/1,553) and unpinned; (iii) **e13 class-year drift** (class changes across 1999–2026). Also `e19 condition onsets` is named but **no e19 artifact exists at disk**, so it must be explicitly OPEN.

## S5-E. COST/TOKEN DISCIPLINE — PASS WITH NOTE

- Cap 60 for an N4 (2.8MB geojson) + B1 (5.4MB geojson) join plus parsing e13-reschar (31MB, 83,588 rows). This is heavier than P1 (two geo joins + a 31MB CSV) but still plausible on flash. No cap change; note headroom is the thinnest of the two analysis charges.

## S5-F. SCOPE DISCIPLINE — DEPENDENCY GUARDS GOOD, PINS/LEAKS WEAK (S5-A1, S5-A2, S5-A4)

- Axis pin `bd462753…` MATCH; e13 pin `84c6c79b…` MATCH. N4/B1 dependency guards correctly STOP if ungated.
- Leaks: N4/B1 dir inputs unpinned (S5-A1); e14 parking referenced but not pinned and ~empty (S5-A4); e19 named with no artifact (S5-A7).

## S5 AMENDMENTS (patch-ready)

**S5-A1 (BLOCKING — file-level pins for N4/B1 container inputs; §FROZEN INPUTS items 1–2).**
Exact text to change — §FROZEN INPUTS items 1–2:
```
1. attribution/captures/parcel-geometry-v1/ (N4 outputs; sha pinned in
   the close at first read)
2. attribution/captures/building-footprints-v1/ (B1 outputs; sha
   pinned in the close at first read)
```
Replacement:
```
1. attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
   and .../n4-taxpin-vs-physical.csv — the N4 outputs, FROZEN and
   DEPENDENT. At dispatch the orchestrator (a) verifies the N4 close
   marker is gated and (b) records the per-file sha256 map at gate;
   STOP on absence or mismatch. Container invariant = the two named
   files by sha, not "the directory".
2. attribution/captures/building-footprints-v1/b1-footprint-by-pin.csv
   and .../b1-footprints-ward44.geojson — the B1 outputs, FROZEN and
   DEPENDENT. At dispatch verify the B1 close marker is gated and
   record the per-file sha256 map at gate; STOP on absence or mismatch.
   Container invariant = the two named files by sha, not "the
   directory".
```
Why: a directory with no dispatch-time pin cannot be gate-verified (V1-A1 precedent); the VP1 container-invariant form is per-file shas at dispatch.

**S5-A2 (BLOCKING — the class source carries no vacant-land class; §FROZEN INPUTS item 4 + §ANALYSIS item 1).**
Exact text to change — §FROZEN INPUTS item 4:
```
4. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (class codes as the assessor's own vacancy signal)
```
Replacement:
```
4. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (assessor class per PIN-year). MEASURED COVERAGE (STOP-RELEVANT):
   its distinct class values are 202–297 only — RESIDENTIAL codes, with
   NO 1xx vacant-land class present. The VACANT rule's
   class-anchored leg therefore CANNOT be satisfied from this input
   alone. Before dispatch the probe MUST resolve a source that
   actually carries vacant-land class codes for the ward-44 axis PINs
   (a full assessor-characteristics class universe or equivalent),
   pinned with host/dataset id/sha; if no such source is reachable,
   the CLASS-ANCHORED vacancy leg returns EMPTY: unreachable-digitsally
   and the deliverable reports the footprint-only universe as
   PARKING-SUSPECT/proxy with the class anchor declared absent. The
   rule is never weakened to "footprint absence = vacant".
```
AND exact text to change — §ANALYSIS item 1 clause:
```
VACANT iff no footprint
   polygon AND assessor class in the vacant-compatible set (declared
   list from the class census), never inferred from footprint absence
   alone.
```
Replacement:
```
VACANT iff no footprint
   polygon AND assessor class in the vacant-compatible set — where the
   set is drawn ONLY from a source measured to carry vacant-land class
   codes (S5-A2; e13-reschar's 202–297 residential classes are NOT a
   vacant-compatible set). The class census (v2-class-census.csv) is
   the first deliverable and lists every observed class with its
   vacancy verdict. If no vacant-land class source is reachable, the
   class-anchored VACANT leg is EMPTY: unreachable-digitally and no PIN
   is labeled VACANT; the rule is never inferred from footprint absence
   alone.
```
Why: the pinned class input contains no vacant-land class, so the VACANT rule as written cannot produce a valid VACANT label; a source that carries the vacant classes must be pinned or the leg declared EMPTY.

**S5-A3 (e13 class-year rule; §ANALYSIS item 1).**
Exact text to change — §ANALYSIS item 1 clause:
```
PIN, area, footprint presence (none /
   present), class code, corridor, precinct — VACANT iff ...
```
Replacement:
```
PIN, area, footprint presence (none /
   present), class code, corridor, precinct. CLASS-YEAR RULE: the
   class is taken at the latest e13 year present per PIN (the B1/N4
   per-PIN-latest-year convention); e13's year column is MIXED-FORMAT
   (e.g. '2024.0') so the year-normalization rule is pinned before
   parsing; a PIN with no class row is UNRESOLVED, never assumed. —
   VACANT iff ...
```
Why: e13 is per-PIN-year and the class can change; without a latest-year rule "the class" is undefined and the mixed-format year will misparse.

**S5-A4 (pin the parking threshold and retire/fix the e14 parking rung; §ANALYSIS item 2).**
Exact text to change — §ANALYSIS item 2:
```
2. v2-parking-parcels.csv: parcels whose footprint ratio < declared
   threshold with parking-indicative class or e14 parking fields —
   labeled PARKING-SUSPECT (proxy, declared).
```
Replacement:
```
2. v2-parking-parcels.csv: parcels whose footprint ratio (footprint
   area / parcel area) < a PRE-REGISTERED threshold recorded as a
   first-class declaration (v2-rule-declaration.md) BEFORE any count,
   applied as written and never re-tuned; AND a parking-indicative
   class. The e14 "parking fields" rung is RETIRED as a surrogate:
   measured e14 `parking` is nonblank on 0/1,553 and `parkingsf` on
   5/1,553 — if e14 is used at all it must be pinned as a frozen input
   with its coverage declared; otherwise the rung is dropped. Labeled
   PARKING-SUSPECT (proxy), never a use determination.
```
Why: a "declared threshold" chosen at runtime is a gate that cannot fail; and the e14 parking fields are effectively empty and currently unpinned.

**S5-A5 (name the universe + add the class-census deliverable; §ANALYSIS + §ACCEPTANCE).**
Exact text to change — §ACCEPTANCE first item:
```
- [ ] Every axis PIN appears exactly once as BUILT / VACANT /
      PARKING-SUSPECT, or is declared UNRESOLVED with reason.
      FALSIFIER: any silent PIN.
```
Replacement:
```
- [ ] Universe named: the count universe is the 5,133 axis pin10 set,
      reconciled to the N4 PHYSICAL parcel set (tax-PIN collapse
      declared per N4); every axis PIN appears exactly once as BUILT /
      VACANT / PARKING-SUSPECT, or is declared UNRESOLVED with reason.
      FALSIFIER: any silent PIN, any axis PIN absent from the
      reconciliation, or any physical parcel not mapped to an axis PIN
      without a declared reason.
```
AND add to §ANALYSIS a first deliverable:
```
0. v2-class-census.csv (FIRST): every observed assessor class in the
   ward-44 axis universe, with a declared vacancy verdict and the
   source it was measured on; this is the basis for the
   vacant-compatible set (S5-A2).
```
Why: the census counts "every axis PIN" but the universe (axis vs N4 physical) and the class census basis are not named/listed, so the denominator and the class set are runtime choices.

**S5-A6 (operational NO-FETCH/determinism; §ACCEPTANCE items 3–4).**
Exact text to change — §ACCEPTANCE items 3–4:
```
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha unchanged. FALSIFIER: any
      fetch event or sha change.
```
Replacement:
```
- [ ] Determinism: outputs re-produced by RE-RUNNING the same build
      procedure (not paraphrase/re-write); byte-identical shas.
      FALSIFIER: any re-run sha drift.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or any
      HTTP/browser/search tool event in the seat's persisted opencode
      session transcript; the only network-host strings are inert text
      already present in frozen inputs. FALSIFIER: any fetch/search
      event or any re-run sha drift.
```
Why: the one-clause form is not the operational RVA form; determinism can otherwise be "passed" by rewriting.

**S5-A7 (defect ledger append: class-source coverage, e14 parking empties, class-year drift; correct the e19 reference; §DEFECT LEDGER).**
Exact text to change — §DEFECT LEDGER item 3:
```
3. Vacant-class tax status can lag actual use; cross-tab with e19
   condition onsets is a named secondary view, not computed here.
```
Replacement (keep items 1–3, append 4–6):
```
3. Vacant-class tax status can lag actual use; a cross-tab with e19
   condition onsets is NAMED OPEN only — no e19 artifact exists at
   disk yet, so it is never computed or implied here.
4. The pinned class source (e13-reschar) carries only residential
   classes 202–297 and NO vacant-land class; the class-anchored VACANT
   leg is feasible only from a separately pinned source, else EMPTY
   (S5-A2).
5. e14 parking fields are effectively empty (parking 0/1,553;
   parkingsf 5/1,553) and are not a surrogate for parking use.
6. e13 assessor class can change across 1999–2026 and the year column
   is mixed-format; the latest-year-per-PIN rule governs and
   unclassed PINs are UNRESOLVED.
```
Why: the ledger must name the vacancy rule's own basis failure (no vacant class), the empty parking surrogate, and the class-year drift; and e19 must be marked absent-at-disk, not a live secondary view.

---

# CROSS-CHARGE CONSISTENCY (axis F, program-wide)

- **No-citywide bar (standing principal directive; FOLD-VP1 F9):** the three network capture charges S1/S2/S3 each name a dataset by informal title with **no host/dataset id, no STOP-until-resolved probe, and no size/no-citywide gate**. Only S4/S5 (NO-FETCH seats) are clean of this. All three capture amendments (S1-A1, S2-A1, S3-A2) port the VP1 `FILTER / NO-CITYWIDE` + size-ceiling + pinned-host form.
- **Ward-44 universe:** only S5 (implied "axis PIN") and S4 (axis corridor) reference the pinned 5,133-pin universe; S1/S2/S3 never pin the ward-44 tract/PIN universe they census against (S1-A2, S2-A1/S2-A5). The program already has the axis (`bd462753…`, 5,133) as the single universe of record; the capture charges should bind to it or to an explicitly enumerated ward-44 tract/GEOID set.
- **e22 anchor path:** S2 pins e22 at the correct `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv` (`1c9dc8fc…`, MATCH). S3 pins the **same sha at a non-existent path** (`attribution/captures/…`) → S3-A1. The two charges must agree on one path for one artifact.
- **X1 vs V1 gap statement (explicit axis-F check):** the gated V1 `v1-tax-gap-statement.md` names the tax-bill capture as **Capture A — Cook County Treasurer tax-bill history, per PIN** (`bill_amount/tax_amount/levy_rate/installment/…`) and Capture B — Assessor tax-calculation export, and `OPEN-CHARGES.md` item 6 confirms that capture is **not yet authored** and distinct from X1. X1's "same route that can later carry the tax-bill series" therefore conflates two named captures (same host, different dataset) → S3-A4.
- **V2 vs N4+B1:** S5's dependency guards correctly require N4 and B1 gated; both layers exist and are gated at disk. The remaining gap is dispatch-time **file-level pins** (S5-A1), not the dependency logic.
- **Shared template drift:** S1/S2/S3 carry an identical four-item acceptance block whose NO-FETCH/determinism line is the one-clause form; S4/S5 carry a two/three-item block that is even thinner. Programs that already gated (R1/V1, VP1) use the operational form; these five must be brought up to it (S1-A5, S2-A4, S3-A5, S4-A1/A5, S5-A6).

# COST / METERING (measured from the actual lane)

- Lane/billing: opencode lane via OpenRouter, model `openrouter/deepseek/deepseek-v4.1-flash`. Not commandcode/GOAT, not Nous, not Xiaomi.
- Persisted session id `ses_ddf8eb0fbffeXOK03ph8KGDOL6` in `~/.local/share/opencode/opencode.db` (the actual lane observed). **Measured `session.cost` = $0.0611956** at verdict authoring (tokens_input 299,456; tokens_output 23,398; tokens_reasoning 24,027; cache_read 1,057,408). Read directly from the session row; never estimated. The verdict-file write adds a few records, so the close figure is marginally higher.
- T1 turns: `turns≈16/150` at verdict authoring (batched read-only census, sha verification, five subject reads, permitted precedents; no corpus re-reads, no fetches).
- All five subject shas re-verified byte-identical at authoring (MATCH, unchanged). No subject edited; no sibling verdict read; no fetch.

JUDGE-COMPLETE
