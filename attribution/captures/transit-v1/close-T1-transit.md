# Close — Seat T1 (transit geometry capture)
Status: IN PROGRESS — skeleton written first; sections appended; completion marker appended LAST.
Charge: CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1 (sha256 025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f; sha16 pin 025c33ba81835b70 verified FIRST ACTION).
Stage: `attribution/captures/transit-v1/`.

## Gate verification (entered at skeleton time)
- Charge sha256 025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f (sha16 pin 025c33ba81835b70) verified FIRST ACTION before any fetch.
- Frozen input 1 `verified/stage-1/M4-ward44-boundary.geojson` sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56 — VERIFIED.
- Frozen input 2 `attribution/analysis/n2-corridor/n2-corridor-axis.csv` sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79 — VERIFIED.
- Frozen input 3 `raw/stage-8/P1-parcels-2021-ward.geojson` sha256 ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74 — VERIFIED.
- Reuse artifacts (declared, not frozen): `tables/w44_transit_points.csv` sha256 9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3; `raw/stage-7c/T2-rail-stations.json` sha256 f7786ee7e9d0dbde8e7a2c21588046f7a3d7a42c52ab518a60c03366b106babe — VERIFIED.

## Route and host ledger (entered at skeleton time)
- Host of record (ONLY): `data.cityofchicago.org`. Datasets: lines `xbyr-jnvx`, stations `3tzw-cg4m`.
- Source probe written before bulk; receipt `t1-source-probe.md` byte-stable.
- FETCH LAW: single pinned host; no geocoder, no mirror, no OSM/Wikipedia host, no file-host asset; no unpinned-host fetch of any kind.

## Deliverables
| file | sha256 | rows / notes |
|---|---|---|
| `t1-source-probe.md` | ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9 | FIRST deliverable; written before bulk; byte-stable (gate and close shas identical) |
| `t1-rail-lines.geojson` | 5820bbf88c8ed014aa54178eba9bacfcb3d4287ac02f5107248978bfc9064bc1 | 8 ward-intersecting line features, 6 Brown-labeled |
| `t1-stations.geojson` | d6a95196bc021d5908d455eae2a9e60225f87a39f7c452055122fcea8ddf65cd | 22 stations within R, 14 Brown |
| `t1-pin-station-distance.csv` | 3b9caf6ab3e0906125f7000fd3414fa308174767522eb504942acfc6cd30e71a | 5,133 axis PIN rows + 4 header comment lines |
| `chunk-log.csv` | f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0 | 9 fetch rows (1 discovery + 6 probe + 2 bulk) |
| `bulk/stations-source.json` | cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7 | 145 source station rows |
| `bulk/lines-source.json` | c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89 | 153 source line rows |
| `build_t1.py` / `verify_t1.py` / `fetch_harness.py` | 1c9598dd0623539b2740c8a119220740dc178452a1a4cd36e4087ddf52775013 / ea43608fdc4dc4aa8aac6b9414dc73702b0e12d665ea87b716b9f8e57e1c65e2 / 6620a2e32db43f075017a991d926e0165db2a31abdcf909376b361e8e9788766 | deterministic build, independent verifier, one-row-per-fetch harness |
| `close-T1-transit.md` | (this file; sha recorded in ledger/wave-manifest after the marker is appended) | skeleton first, marker last |

## Analysis and census
- Geometry pipeline: CRS84 → EPSG:6454 (metres, verified unit EPSG 9001) before every distance. PIN point = representative interior point of the largest P1 polygon part per PIN10 (tie-break lowest feature index); 5,133/5,133 axis PINs have a P1 point. Reuse OSM/T2 points are NOT used for measurement; their `lines_served` is blank on all 442 rows.
- Pipeline validation: re-running the same transform on the pinned T2 OSM points reproduces the charge's outside-ward distances exactly — Diversey 6.8≈7 m, Sheridan 132.4≈132 m, Fullerton 828.5≈828 m, Wilson 1148.0≈1148 m, Lawrence 1656.3≈1656 m; Addison/Belmont/Southport/Wellington 0.0 m. CTA-source point coordinates differ from OSM by up to ~30 m, so CTA-source distances to M4 (Diversey 0.0, Sheridan 158.5, Fullerton 844.4, Wilson 1089.5, Lawrence 1633.2 m) are reported as measured source facts, not substituted for the T2 reference. Both are carried as facts.
- Radius set: 22 of 145 source stations lie within 3,000 m of a P1 ward parcel (STRtree nearest-parcel distance; not a bbox). Includes the in-ward four (Belmont-North Main = Red/Brown/Purple, Southport = Brown, Wellington = Brown/Purple-Express, Addison-North Main = Red) and the edge station Diversey. 14 of the 22 carry Brown identity from the source `lines` field.
- Coverage facts reconciled: Paulina (source station 1310, 'Brown Line') PRESENT in CTA source, absent from OSM/S7c; Brown-Line Addison is present as 'Addison-Ravenswood' (station 1440, 'Brown Line'), distinct from the in-ward Red-Line 'Addison-North Main' (station 1420). Neither was silently omitted from the Brown nearest column; both are in the 14-station Brown roster. The declared T1-A2 in-ward roster is confirmed by the source `lines` field; the probe's outside expectation 'Sheridan=Red/Brown/Purple' and 'Wilson=Red/Brown/Purple' is refined by the source to Red-only and Red/Purple respectively (Brown membership is source-driven, never invented).
- Nearest-station and nearest-Brown station are straight-line (not network walk) and always name a station from the declared 22-set / 14-Brown subset. Straight-line only is declared in the CSV header and defect ledger.
- Band census (nearest-station distance, left-open right-closed at 400/800/1600): LE400 2,570 / 400-800 2,035 / 800-1600 526 / GT1600 2 = 5,133. Each PIN in exactly one band; 0 gaps, 0 double-banded. GT1600 pins 1428209002 and 1428210003 (lakefront) are named, not dropped.
- 10 axis rows carry the literal address 'UNKNOWN' (no empty/case-variant); all 10 receive a P1 geometry point and are flagged ADDR-UNKNOWN, 0 dropped. Distance range 4.115–1,791.715 m (metre scale; no degree-scaled value).
- 8 rail-line segments intersect M4; 6 labeled Brown via source `lines` containing 'Brown' (Brown Line explicitly labeled, T1-A2). Bus routes are not captured (OPEN); no ridership/series; no narrative.

## Acceptance / falsifier checklist
- [x] Probe precedes bulk, byte-stable — receipt written before the two bulk fetches; gate sha ef00f31d…6134d9 = close sha. FALSIFIER not triggered.
- [x] Distance census 5,133/5,133 valued; unique pins = axis set; one band per pin, sum 5,133. FALSIFIER not triggered.
- [x] Station conservation — source universe 145 pinned in probe, 22 within R computed from that pinned set; named four + Diversey present; every nearest-station answer names a member of the 22-set; Paulina and Brown-Line Addison present. FALSIFIER not triggered.
- [x] Determinism — two full builds byte-identical on all three derived files (0 sha drift). FALSIFIER not triggered.
- [x] Fetch discipline — all 9 chunk-log URLs on the single pinned host; gate chunk-log sha f0a890cf…8eec0 unchanged at close (append-only, 0 row drift); 0 foreign hosts, 0 retries, 0 FAIL-OPEN. FALSIFIER not triggered.
- Independent verifier (`verify_t1.py`, no build import): INDEPENDENT-PASS CLEAN — 0 failures over 24 checks including band/distance consistency, set membership, metre-scale, UNKNOWN handling, source counts/shas, frozen inputs, probe stability, T2 reference reproduction.

## Chunk-log and fetch discipline
- `chunk-log.csv` 9 rows: 1 discovery (webfetch catalog, saved text conversion), 6 probe fetches (2 view schemas, 2 five-row samples, 2 count queries), 2 bulk fetches (full 145-station and 153-line captures). One row per fetch, byte-captured, sha per row.
- Gate sha f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0 recorded before bulk; re-measured unchanged at close (no fetches after bulk).
- Host of record only `data.cityofchicago.org`; no CTA developer-static host, GTFS fallback not invoked, no geocoder, no OSM/Wikipedia/file-host fetch. Defects carried: straight-line not network distance; stations layer pinned (not entrances); pre-2009 Brown Line expansion OPEN; PIN point = P1 representative point; declared roster verified against source; radius edge effect surfacing Diversey reported.

## Metering (lane/billing)
- Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Session `ses_de064c3a1ffes70p2gZwHzTYl5` (title "Seat T1 Transit Geometry Execution Brief"); cap 80; flash tier.
- `usage.costUsd` measured from opencode session DB `session.cost` at close-authoring time: **0.013444021500000002** (tokens in 148,631 / out 14,595 / reasoning 16,532 / cache read 2,579,062). DB `model` field records `tencent/hy4-flash` / provider `openrouter`; the brief lane line is kept verbatim above and not overwritten by the DB field. R-B3: measured value, no estimate fabricated.

## Completion marker
- Status COMPLETE — all sections appended; marker appended LAST. Close written — **DONE-T1**.
