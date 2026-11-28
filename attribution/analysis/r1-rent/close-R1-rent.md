# R1 close — corridor-grain rent readout

## Gate (first action)

- Charge: `attribution/CHARGE-ATTR-R1-RENT-READOUT-v1.md`, sha256
  `d23a8c148c8fcddad515748d3ba98d3e5ff05fde3b6769ce269cf41bd3dd9348`;
  sha16 pin `d23a8c148c8fcdda` verified FIRST ACTION — MATCH.
- All 8 frozen inputs sha256-verified at gate BEFORE any computation (e14,
  e22 panel, e22 build script, M5 blocks, n2 axis, e22 close, pip_audit,
  pin10_cluster_map): 8/8 MATCH, 0 mismatches. The verbatim method also reads
  the 23 gated stage-4 ACS files; these were sha256-verified against the
  pins in `build_renttax_ecological.py` (23/23 MATCH) plus `precinct_rollup.csv`,
  used only to reproduce the panel's ward-44 `n_parcels` identity check.
- Gate chunk-log sha256: `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv`
  = `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  (MATCH).

## Lane / billing (verbatim, as directed)

This seat runs on the opencode lane via OpenRouter, model
openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

Session persisted; costUsd is lane-metered (opencode DB). No cost figure is
asserted by this seat from its tool surface. Charge pins: Cap 70, session
persisted, flash tier; PINS 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.

## Method executed (pre-registered, never re-tuned)

- Crosswalk: `assign_block_groups` of `build_renttax_ecological.py` (l.188-209)
  reproduced VERBATIM under `~/miniconda/bin/python` (Python 3.13.13,
  shapely 2.2.0, numpy 2.5.1). Cluster `lon`/`lat` from `pip_audit.csv` →
  point-in-polygon against the 38,784 M5 2020 census-block polygons (WKT
  parsed, STRtree, `polys[i].contains(point)`), ties ascending geoid,
  `block_full[:12]` = block-GROUP geoid; geoid outside the 23 ACS files is
  dropped. Carried to every pin in the cluster via `pin10_cluster_map.csv`.
  CLUSTER-level, never parcel-centroid; 15-digit census block is a different
  method, out of scope. An independent reason pass was asserted equal to the
  verbatim function on all 4,042 clusters before any output was written.
- `pin10 = digits(keypin)[:10]`; corridor = axis `class` (the established
  corridor stratification); leg-A cell stats are ROW-grain; paired rule
  declared before pairing (first nonblank row by keypin, file order per
  (pin10, year); xor paired/unpaired). See `r1-summary.md` for full declarations.

## Deliverables (under attribution/analysis/r1-rent/)

| file | data rows | sha256 | run-1 = run-2 |
|---|---:|---|---|
| `r1-pin-block-crosswalk.csv` | 5,133 | `4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671` | BYTE-IDENTICAL |
| `r1-commercial-rent-by-corridor.csv` | 10 | `d42accba95a28046acbb385b1a15f7d4ea66d8ab03ec55aed2e2482f4feea553` | BYTE-IDENTICAL |
| `r1-residential-rent-by-corridor.csv` | 196 | `ada0ff7544826c26fb39c014e47452b3c658341d671e74a24e620729a1a55454` | BYTE-IDENTICAL |
| `r1-summary.md` | 97 lines | `aa725cac3520de6e0d3abb45cc02f814cfde0c06bd986a38ee7a4f34b57af1aa` | BYTE-IDENTICAL |
| `build_r1_rent.py` | 697 lines | `49b06b90159007aa574ccc4027ff2dace1b3db62e5d1e1823ee0b0cf998e1a72` | — |
| `verify_r1_rent.py` | 195 lines | `19902616e3575eb919faa785508d56dc9aa370480605c0edb845b106bc656a2a` | — |
| `close-R1-rent.md` | — | measured after write | — |

Seven `R1-*` rows appended to `attribution/analysis/wave-manifest.csv` and one
ledger row appended to `ledger.md`.

## Censuses (falsifier results)

- Crosswalk coverage: 2,856 ASSIGNED + 2,277 UNASSIGNED = 5,133 axis pins.
  Unassigned reasons (cluster-level carried to pins): no coordinates 428 pins
  (140 clusters, matches e22-close 140); no polygon hit 796 pins (618 clusters,
  matches e22-close 618); outside ACS 1,053 pins (664 clusters, matches
  e22-close 664); absent-from-PIP 0. No other split; drift enumerated, never
  absorbed.
- Crosswalk method identity: per-geoid count of ward-44 ASSIGNED pins equals
  e22 panel `n_parcels` (WARD44_ONLY / INCLUDING_APPROX) at every geoid —
  0 nonzero deltas. Crosswalk ASSIGNED total 2,856 vs panel ward slice 2,849;
  the 7-pin difference is citywide-assigned pins, declared.
- Leg A conservation: 1,553 / 1,553 e14 rows land in exactly one
  (corridor, year) cell; unresolvable 0. Multi-row structure reproduced
  (52 multirow cells max 7; 23 duplicate keypin-year max 4; 15 collapsing
  pin10). Paired pools: 249 pin10s with adj_rent_sf in both years, 649 with
  finalmarketvalue in both, counted once per field and disjoint from unpaired.
  Row counts and caprate present-n/mean are the shared cells V1 leg A re-derives
  over the same e14 universe.
- Leg B conservation: 196 panel rows reconciled across four labeled slices —
  WARD44_ONLY / INCLUDING_APPROX = 51 (PRIMARY), EXCLUDING_APPROX = 46 and
  all WARD44 = 97 (SENSITIVITY, never mixed); CITYWIDE_IN_UNIVERSE = 52 / 47
  (comparison BASELINE). Bidirectional key reconciliation to the panel: 0
  mismatches; `n_parcels`, `median_gross_rent`, `n_rent_blank` reproduced
  cell-for-cell. 1 primary-slice block group with blank rent excluded from
  the weighted mean and counted in-file, never zero-filled.

## Determinism / independent verification

- Two consecutive full builds of the same procedure produced byte-identical
  shas for all four outputs (0 sha drift); run-1 and run-2 sha256 manifests
  diff clean.
- `verify_r1_rent.py` (stdlib-only, no build import): INDEPENDENT-PASS,
  19 checks, 0 failures — crosswalk census, 12-digit geoid grain, reason
  census, leg-A cell-for-cell recompute, paired census, leg-B bidirectional
  key/value reconciliation, slice census, weighted-mean recompute, dominant
  class declared on every row.

## Walls held

- NO-FETCH LAW absolute: zero network requests — no web fetch/search, no
  curl, no HTTP/browser tool event. Every input read from disk. The only
  network-host strings in outputs are inert text already present in frozen
  inputs (none introduced here).
- Chunk-log sha256 re-measured at close =
  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`,
  equal to gate pin. 0 change.
- Parent artifacts byte-unchanged: all 8 frozen inputs + the chunk-log
  re-verified at close (9/9 MATCH). No parent file was written.
- R-B3 facts only: e14 `owner` / `taxpayer` columns are never read as
  identities and never quoted. No causal language; no landlord-level claim;
  ecological association only. Basis caveats ([SS] situs snapshot, assessor
  valuation-rent, mean-of-ACS-BG-medians) carried in every output cell.
- OPEN named, never narrated: tenant-level rents, lease series, pre-2021
  rents are absent from every gated input; the 90s/2000s rent story has no
  data leg here. No tax amount/levy rate exists in any frozen input (V1 owns
  the tax-basis statement).

DONE-R1
