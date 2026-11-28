# Z1 close — current zoning district polygons, ward 44

Seat Z1. Charge `CHARGE-ATTR-Z1-ZONING-v1.md` (amended per FOLD-T-panel). Facts only; R-B3 binds where names appear.

Lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## A — Gate verification and provenance
- FIRST ACTION: charge sha256 `9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0`, sha16 `9370b61ab5e91fa7` = pinned sha16, MATCH. All three frozen inputs matched: M4 `cccea265…6029ff56`, axis `bd462753…54049c588a79`, stage-8 addresses `95be4f54…6532397b`. 0 mismatches; no STOP condition.
- Parent integrity at close: `sha256sum -c` over charge + 3 frozen inputs = 4/4 OK; N4 dependency `attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson` = `2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2`, byte-unchanged. No parent artifact was written.
- PINS 1–7 in force (identical to CHARGE-ATTR-T13R-PINPLACEMENT-v1): metering, read-ordering, batching, write-first, flash tiering, persisted-session cost accounting, continuation over re-dispatch. Cap 120.
- Probe receipt `z1-source-probe.md` written first, byte-stable at `b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc` from write through close; close skeleton written before section appends, marker last.

## B — Dated route amendment (within_box containment semantics)
DATED AMENDMENT, 2026-11-27, to the probe-pinned ward-clipped predicate (allowed by the probe falsifier only with a dated in-close amendment):
- Probe pinned `within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)`, `count(1)=408`; bulk row B1 captured exactly 408 features.
- Bulk diagnosis: on this multipolygon layer `within_box` has CONTAINMENT semantics, not intersection — tiny boxes centred on real in-ward parcels returned empty, and 1,108 of 5,230 N4 physical parcels had zero zoning coverage under the pinned query. The layer's own count is 15,051 citywide rows; NO citywide rows were captured.
- Amended predicate (still ward-scoped, ward-buffer only): `within_box(the_geom,41.97445150880372,-87.68653019704539,41.91252159056354,-87.61042364347358)` (M4 bbox expanded 0.02° on every side); count query 1,817, exported 1,816 features (one row without an exported geometry); 0 exported features touch the expanded box boundary, so no intersecting polygon is truncated by the box. Local clip: `polygon intersects M4`, metric work in EPSG:6454 metres. This yields 331 in-ward polygons and only 8 zero-coverage N4 physical parcels (3 axis pins, all lakefront).
- Route/host/dataset never changed: only `data.cityofchicago.org`, only `dj47-wfun`.

## C — Source, fetches, chunk-log
- Source: City of Chicago Data Portal, `data.cityofchicago.org`, dataset `dj47-wfun` "Boundaries - Zoning Districts (current)"; SoQL GeoJSON `MultiPolygon`, CRS84; `licenseId = SEE_TERMS_OF_USE`, `license = See Terms of Use`, attribution `City of Chicago`, provenance OFFICIAL, `dataUpdatedAt = 2026-11-04T17:50:14+0000`.
- Probe: 9 fetch rows P1–P9, all on the pinned host; 7 CAPTURED, 2 `FAILED-AFTER-3` (P4/P5: HTTP 400 on the `7cve-jgbp` map asset, three bounded retries each, declared). `7cve-jgbp` was a catalog dead end (map asset, empty resource rows), not the source.
- Bulk: B1 = 408 bbox rows, 834,661 bytes, sha `92b9da2f1915b45e0061425a4d66fee763e9abcf7338ca800b78367492e21688`; B2 = 1,816 amended-box rows, 3,405,952 bytes, sha `0cbdaeef2b0cd34f1dde767e6d4e7f4febe3b1cb34b3c3d8eeb6370db38e7d22`.
- Diagnostics D01–D25 are logged one row per fetch (count/predicate probes; response bytes not persisted, recorded as such). Total chunk-log: 36 fetch rows + header. Gate sha `9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6` (9 rows) is a verbatim prefix of close sha `b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89` (36 rows); 0 recorded-row drift. 0 foreign-host fetches, 0 web_fetch/web_search events, 0 retries beyond the declared three, 0 citywide row capture.

## D — Censuses and declared grains
- Geometry grain: 1,816 amended-box features → 1,485 outside M4 → 331 intersecting polygons. 0 duplicate objectid and 0 duplicate geometry; each intersecting polygon appears exactly once in `z1-zoning-ward44.geojson` (331 features) and the census.
- Metric grain: M4 area = 4,413,640.988527 m² in EPSG:6454. Per-polygon in-ward area sum = 3,680,011.323070 m²; overlap between polygons = 447.398988 m², resolved by ascending objectid priority (declared: lowest objectid keeps the overlap m²); zoned union = 3,679,563.924082 m²; unzoned gap = 734,077.064445 m² carried as class `UNZONED-NO-POLYGON` (lakefront / no current zoning polygon).
- Area-share grain: exclusive class area ÷ ward area, overlaps counted once, `UNZONED-NO-POLYGON` included; 64 census rows; `area_share_pct` sums to 100.000000.
- PIN grain: all 5,133 axis pins have an N4 parcel polygon (5,133/5,133 verified); majority-area rule = district holding >50% of the pin's parcel area in EPSG:6454, with top-two separation >1e-7×parcel area; else `AMBIGUOUS-SLIVER`. Result: 5,128 pins assigned to exactly one district, 2 `AMBIGUOUS-SLIVER`, 3 `UNZONED-NO-POLYGON` (lakefront pins `1428210003`, `1428209002`, `1428208001`); 7 pins carry overlapping district coverage and are reported. No unassigned non-sliver pin. `pin_share_pct` sums to 100.000000 (rounding residual ≤1e-6 pp allocated to the largest class).
- Largest classes by pin count: RM-5 1,055; RT-3.5 1,053; RT-4 827; RS-3 498; B3-2 585. Artifacts: `z1-zoning-ward44.geojson` sha `8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2`; `z1-district-census.csv` sha `d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2` (64 rows).

## E — PD parcels and containment
- `z1-pd-parcels.csv`: 174 PD-assigned pins, 24 PD district labels (as-published `PD <n>` strings); corridor tag = N2 axis `class` verbatim (`CORRIDOR-COMMERCIAL`, `RESIDENTIAL-STREET`, `OTHER`, `UNCLASSIFIABLE-ADDRESS`); sha `eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79` (174 rows).
- Containment rule declared: same majority-area rule as section D; `containment_m2` / `containment_share` are the winning district's intersection with the pin's parcel in EPSG:6454. `partial_parcel = PARTIAL` marks parcels intersecting more than one district: 77 of the 174 PD pins are PARTIAL (defect ledger 2 — reported, not absorbed). No ownership or intent inference from PD labels or names.

## F — 2010–2026 timeline summary (TIMELINE-BOUNDED-2010)
- This is the current snapshot's OWN amendment attributes on the 331 in-ward polygons, not a rezoning-event record. `edit_date` year distribution: 2021:107, 2022:3, 2023:110, 2024:20, 2025:40, 2026:51; 0 polygons carry an `edit_date` before 2010. `create_dat` spans 2010–2026 (4 as-published nulls). PD in-ward polygons carry `edit_date` in 2021:14, 2023:9, 2024:1, 2025:2, 2026:6.
- TIMELINE-BOUNDED-2010: 1990–2009 is a named OPEN (right-censored here); this close does NOT narrate "no rezoning before 2010". The on-disk e7 docket is citywide, has no ward field, and is barred by principal order (2026-11-27) as a source for this charge; no ward projection from legislative text was attempted. Historical polygon re-capture is a NON-GOAL / named OPEN for a ward-scoped later charge.

## G — Acceptance: determinism, parent integrity, R-B3
- Acceptance 1 (probe precedes bulk, byte-stable): PASS — probe sha unchanged; route amendment dated above, no undisclosed route change.
- Acceptance 2 (census): PASS — 331 polygons counted once against the layer's 1,816 exported features; 5,133/5,133 pins assigned or declared; shares sum to 100%.
- Acceptance 3 (determinism): PASS — three full builds (stage + two scratch rebuilds) re-created all four derived artifacts byte-identically: geojson `8c8c1c6d…`, census `d5d89f35…`, pd `eb671112…`, diagnostics `4e0ac488…`; 0 sha drift.
- Acceptance 4 (fetch discipline): PASS — only the pinned host appears in any fetch row or transcript event; chunk-log gate sha is an unchanged prefix of close sha; derived shas unchanged.
- Parent integrity: 4/4 frozen/parent shas OK, N4 byte-unchanged. R-B3: facts only; published strings reported verbatim; no identity, intent, or beneficial-owner inference.

## H — Metering and cost
- Metering (cap 120): `T1 turns≈30/120 proj≈36` (seat-observed approximation; this lane exposes no cmd T1 counter); `T1 turns≈36/120 proj≈42` (post-build, determinism PASS); `T1 turns≈42/120 proj≈48` (close-authoring). Peak projection ≈48 < cap; no forced write-first cutoff, no silent breach. Write-first probe and close skeleton, marker last; batched shell calls; index-first reads; no raw-corpus full re-reads.
- Cost accounting: session `ses_de074ed6bffebHzqRM7IqRYTNC` persisted (no `--no-session`); measured at close-authoring time from the session ledger (`session.cost`, opencode DB): `usage.costUsd` = **0.016899076** USD; co-measured tokens in 97,571 / out 27,121 / reasoning 28,718 / cache_read 3,759,141. DB model field `tencent/hy4-flash` recorded; brief lane line kept verbatim above. No estimated cost.
- Deliverable shas are recorded in the ledger row and wave-manifest rows appended with this close.

DONE-Z1
