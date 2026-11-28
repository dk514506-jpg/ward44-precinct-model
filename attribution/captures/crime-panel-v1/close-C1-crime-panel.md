# Close — Seat C1 (crime incident panel)

Charge: `CHARGE-ATTR-C1-CRIME-PANEL-v1` — sha256
`c10ea17714582284b5486c017c7e1c3d99b8109abaced49e73cc7af95462facb`
(sha16 pin `c10ea17714582284` verified FIRST ACTION, before any read of the
charge body or frozen inputs). Status: STAGED → EXECUTED.
Stage: `attribution/captures/crime-panel-v1/`.

Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter,
model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

Write-first skeleton was created before any bulk fetch (sha
`6e95a7e4c535f4631ab089cf942efff89b949759af20224b1184f6744d6f40b6`, sections
pending, no marker); sections appended as completed; completion marker last.

## A — Source provenance
- `c1-source-probe.md` written FIRST among deliverables, before any bulk; sha256
  `cba2b4b2c56efe859648c3582f7706b15e7714e2788e6ff6e5b6ba126bbd9ae6`
  (5,924 bytes), byte-stable — re-measured unchanged at close.
- Gate verification (FIRST ACTION): charge sha16 `c10ea17714582284` MATCH; all
  3 frozen inputs MATCH (M4 `cccea265…29ff56`, axis `bd462753…588a79`,
  M5 `fe280065…f60d278`). 3/3 frozen inputs, 0 mismatch.
- Resolved route: **FETCH, source-ladder PRIMARY** (no cached layer existed).
  Single host `data.cityofchicago.org` (City of Chicago Data Portal) — no other
  host was fetched; the demo-host catalog row was rejected at probe.
  Dataset id `ijzp-q8t2` "Crimes - 2001 to Present" (Public Safety / Police),
  resolved by catalog search (P1), not assumed. Endpoint
  `https://data.cityofchicago.org/resource/ijzp-q8t2.csv` (SoQL CSV export).
- Column list (`$select`, as published): `id, case_number, date, block, iucr,
  primary_type, description, location_description, ward, fbi_code, year,
  latitude, longitude`. No published field synthesized or reclassified.
- Size anchors pinned in probe before bulk: published `ward=44` `count(1)` =
  **115,012** (corroborating only); M4-bbox `within_box(location,…)` `count(1)` =
  **150,436** = declared ceiling. Filter clause: coarse server-side
  `within_box(location,41.954451509,-87.666530197,41.932521591,-87.630423643)`
  from the frozen M4 bbox; full citywide table never captured.
- Licence / attribution (as published): view `licenseId = SEE_TERMS_OF_USE`;
  metadata v1 `attribution = Chicago Police Department`; "Time Period 2001 to
  present, minus the most recent seven days", "Data are updated daily". Carried
  verbatim; no separate licence page fetched.
- Bulk: 4 ordered chunks (`$order=id`, `$limit=50000`, offsets 0/50000/100000/
  150000), row counts 50,000/50,000/50,000/436 = **150,436/150,436**. Chunk byte
  sizes 8,322,762 / 8,379,663 / 8,524,507 / 75,308. Chunk shas: `890ca6ff…97d5a2`,
  `994fcb31…63d80a`, `d9180d75…56c41`, `2ba6c96d…20e954`. No chunk exceeded the
  ceiling; no citywide span. Probe chunk B1 sample-vs-bulk byte difference on the
  same live query is source churn (the panel is built from the frozen captured
  chunks, never a re-fetch).

## B — Universe / reachability census
- Universe pinned FIRST in the build: ward-44 tract set = M4-boundary ∩ census
  tract of frozen input 3 — the distinct `block_full[:11]` of M5 block polygons
  intersecting M4. **35 tracts**, **397 M5 blocks** in-ward. M5's `tract_fips`
  column is a constant county code (`17031` on all 38,784 rows), so the charge's
  parenthetical is executed literally: tract = `block_full[:11]` (11-digit GEOID).
- `c1-universe.csv` sha `bc5213e34a1e82ec2a06fd1204a29e74a1aaf92b3a38371c74f2f4a92fc63545`
  (35 data rows) carries the full GEOID list, in-ward block count, and per-tract
  incident count. Every GEOID is 11-digit; every GEOID appears in the census.
- Reachability: **12** universe tracts carry zero incidents and are carried as
  zero, never dropped. Sum of `n_incidents` over the universe = **111,495** =
  incident-row total.

## C — Geography assignment + incident conservation
- Edge rule (PINNED): an incident is IN iff its published latitude/longitude
  point falls inside the M4 polygon (point-in-polygon; boundary-touching = IN).
  Geography assignment: each IN point is matched by STRtree to an M5 2020 block
  whose polygon contains it; tract = `block_full[:11]`; multi-block ties resolved
  deterministically by smallest `block_full`. Spatial step under
  `~/miniconda/bin/python` (shapely + STRtree), the estate interpreter.
- Edge partition of the 150,436 captured rows: **111,495 IN-M4-ASSIGNED** +
  **38,941 OUT-M4-BBOX** (bbox over-capture, counted, excluded) + **0**
  un-geocodable + **0** IN-M4-NOBLOCK + **0** IN-M4-TRACT-OUTSIDE-UNIVERSE =
  150,436. No incident outside the pinned tract universe; no silent gap.
- `c1-incidents-ward44.csv` sha
  `8bdc174f7fa9579c569f122e2591791ee059ff36633e96d8cf075de70ee33ef3`
  (111,495 data rows; 19,964,336 bytes): 13 published columns verbatim plus 3
  clearly-named assignment columns (`m5_block`, `tract_fips`, `class_group`);
  no published value reclassified. **111,495 distinct source `id`** values (1:1).
- Class split: published `fbi_code` → group by the probe-declared, versioned
  dictionary (applied as written, never re-tuned). `c1-class-map.csv` sha
  `571febab44e8b52216e0aaeb804270d1c7883db50aa5d4061d4bf80d6bcbc88d` (26
  distinct observed codes, one row each). Declared basis fact: the dictionary
  is keyed to FBI UCR Part I ICR subcode form; codes the source publishes in
  collapsed 2-digit form (`02`, `03`) fall NON-URABLE under the declared set —
  counted, never reclassified or forced. 0 UNMAPPED codes; `n_in_ward` sums to
  111,495.

## D — Tract-year counts (FBI-urable vs non-urable)
- `c1-tract-year-counts.csv` sha
  `16d50a162c08b0a8024e06a6bbd5b86a8dac672ca61bcef920291c8dce5a4ae9`
  (1,820 data rows) — grain **TRACT-YEAR** × class group; census block is an
  intermediate only, never a second output grain. Columns: `vintage_label,
  year, tract_fips, class_group, n_incidents`.
- Full cross product: 35 universe tracts × 26 years (2001–2026) × 2 class groups
  (URABLE / NON-URABLE) = 1,820 cells; zero cells carried as zero, no duplicate
  cells. Cell sum = **111,495** = incident-row total (both-way census).
- Vintage label `M5-2020-blocks | M4-2022-ward | fixed-geography (2001-2026)`
  on **every** row (defect ledger 4): fixed-geography counts, never era-native;
  never compared across a boundary change as if era-native.

## E — Acceptance falsifiers
- [PASS] Probe precedes bulk, byte-stable: probe written before any bulk; sha
  `cba2b4b2…9ae6` unchanged gate→close; bulk begins after it.
- [PASS] Conservation census: 150,436 = 111,495 IN + 38,941 OUT; 111,495 =
  sum of universe reachability = sum of class-map `n_in_ward` = sum of tract-year
  cell counts = 111,495 distinct ids; 35-tract universe fully covered; 12 zero
  tracts carried; no silent unit or count gap.
- [PASS] Determinism by RE-RUN: three consecutive full builds reproduced all
  four derived CSVs byte-identically — incidents `8bdc174f…33ef3`, universe
  `bc5213e3…5c45`, class-map `571febab…c88d`, tract-year `16d50a16…4ae9`, **0
  sha drift**.
- [PASS] Fetch discipline / chunk-log: 14 fetches, all `data.cityofchicago.org`,
  0 foreign hosts, 0 retries, 0 FAILED; one row per fetch; close chunk-log sha
  `d5aaf679…358938`; gate bytes (header + 10 probe rows, sha `235ad4ad…b67120d699`)
  are a verbatim byte-stable prefix of the close log (append-only, 0 recorded-row
  drift). Historical estate ledger untouched.
- Independent verifier `verify_c1_crime_panel.py` (does not import the builder):
  **INDEPENDENT-PASS CLEAN — 0 failures** across 27 checks — frozen shas, probe
  byte-stability, chunk-log gate prefix/host/retries, full independent spatial
  re-derivation of every IN row and its block/tract/class (111,495 ids match),
  universe reachability, class-map coverage, cell-by-cell reaggregation, full
  year cross product, vintage labeling.
- Defect ledger honored: block-anchored precision (1); reporting-practice changes
  recorded, not corrected (2); CITY-record-vs-experience, counts/rates only (3);
  2020-fixed-geography / 2022-ward vintage labeled in every cell (4).

## F — Parent integrity / R-B3
- `sha256sum -c` over charge + 3 frozen inputs = **4/4 OK** at gate and again at
  close; no parent artifact was written; no out-of-stage deliverable touched.
- **R-B3 (facts only):** every figure is a count, rate, ratio, GEOID, code, or
  basis label — never a characterization of an area or population, never an
  identity, intent, owner, or causal claim. No demographic cross-reference is
  computed here (a later analysis charge owns any join). Class groups are
  published-code groupings under a declared dictionary, not judgments.

## G — Fetch discipline / chunk-log
- 14 fetches total: 10 probe (P1–P9 incl. P4a/P4b) + 4 bulk (B1–B4). All to
  `data.cityofchicago.org`; no other host string is a fetch target. `chunk-log.csv`
  one row per fetch with host, resource, status, http_code, bytes, source sha,
  retry_count; append-only; bounded-retry clause (3 then declared) never
  exercised. Chunk-log close sha `d5aaf679bfd9f30b9101393506f354b0840e0e58eb9a9e57bf9d8e0dd7457938`
  (6,392 bytes).

## H — Metering
- Metering (PINS 1/4/5/6): `T1 turns≈34/100 proj≈38` — seat-observed tool events;
  the opencode lane exposes no cmd-style T1 counter, so this is a declared
  approximation, not a cmd measurement. Cap 100, flash tier. Write-first close
  skeleton before bulk, completion marker last; probe written first; deterministic
  re-run (not rewrite); index/schema-first reads; no raw-corpus re-reads; batched
  shell passes; no continuation or re-dispatch.
- `usage.costUsd` = **0.015419987999999999** (measured, not estimated) from
  session `ses_ddd105ff4ffeQkF60cepOSTpzY` (title "SEAT-C1-or"), field
  `session.cost` in `~/.local/share/opencode/opencode.db`, read at
  close-authoring time. Co-measured tokens: input 173,797 / output 17,113 /
  reasoning 21,237 / cache_read 2,632,612 / cache_write 0. DB model field
  `tencent/hy4-flash` / provider `openrouter`; the brief's lane line is recorded
  verbatim above and not reconciled against this DB field (TOKEN-COST-PINS pin 6:
  real meter reading, no synthetic figure).
- Billing restated verbatim: this seat runs on the opencode lane via OpenRouter,
  model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

DONE-C1
