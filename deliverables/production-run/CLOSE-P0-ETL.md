# CLOSE — PRODUCTION PHASE 0 ETL (continuation micro-resume)

Charge: `CHARGE-PRODUCTION-MAP-RUN-v1`
Seat: PHASE 0 CONTINUATION (micro-resume) — resumed a turn-budget-deceased predecessor.
Charge sha256: `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d` — Gate A **PASS** (matches required digest).

## Lineage
Legs 1–4 are a continuation of a predecessor seat that died on the turn budget
(`logs/SEAT-P0-PROD.log`: predecessor state = "Two files exceed the §5.1 size
targets (permits 3.03 MB vs 2.5 MB; contests 333 KB vs 60 KB) … measure what's
inflating them" → `Warning: Reached maximum conversation turns (30)`). Its artifacts
were on disk and correct in substance: `tokens/public-ledger.tokens.json`, both
scripts, all four `site/data/*` artifacts, both `site/tiles/*.pmtiles`, and the
provenance manifest. This seat verified rather than rebuilt them, and completed
the unfinished legs (size remediation + determinism gate + close).

## Verification of predecessor state
- `scripts/validate_tokens.py` → **exit 0**, `RESULT PASS (all six invariants)`
  (inv1 zero-chromatic-overlap; inv2 ratio=6.286; inv3 ward-dominance; inv4 all
  four contrast pairs; inv5 topology-tagging; inv6 zero-raw-red).
- `site/tiles/w44-parcels.pmtiles` = 348,959 B; `site/tiles/w44-streets.pmtiles`
  = 68,768 B — both non-zero (the brief's census note "tiles not yet emitted" was
  stale; both were on disk before this seat began).
- Predecessor build already emitted the exact contract whitelist for permits
  (`id`,`y`,`c`,`cost`,`addr`,`wp`) — no residual fields present.

## Leg 1 — Size-ceiling remediation
### contests.json — FIXED (root-cause bug)
- Cause: `acs_median_income` fell through to the default `pct_breaks` (step 5)
  across a **dollar** domain (74,003–250,001), generating ~4,500 thresholds →
  311,602 B in a single `breaks` array. This alone was ~94% of the file's 333 KB.
- Also removed `precinctValues` from each `ContestSpec`: it duplicated the `rug`
  ticks verbatim and is **not** a member of the ARCHITECTURE §3 `ContestSpec`
  interface (free-text/duplicate redundancy stripped per brief).
- Fix: `pct_breaks` rewritten to pick the smallest "nice" step (1,2,5,10,25,50,
  100,250,500,1k,2.5k,5k,10k,25k,50k,100k) that keeps the threshold count bounded
  (`max_breaks=7`). Income contest now carries 4 round breaks `[100000,150000,
  200000,250000]`. All other contests retain their pre-existing explicit/implicit
  breaks (unchanged behaviour, verified per-contest break counts ≤ 7).
- Result: **332,588 B → 17,127 B** (ceiling 61,440 B) — **PASS**. 12 `ContestSpec`s
  intact; `rug` (21/21/18) + `summary` retained.

### permits-2010-2026.geojson — CEILING UNREACHABLE WITHOUT FORBIDDEN DATA LOSS
- The file already carries **exactly** the contract's compact schema and nothing
  else — `id`,`y`,`c`,`cost`,`addr`,`wp` — at 6dp float coords. The whitelist the
  brief prescribes is already what the build emits; there are no residual fields
  to drop.
- Applied the one remaining lossless quantization: `cost` emitted as `int` when
  integral (all reported costs are whole dollars — 15,145 / 15,690 integral; zero
  information loss). 3,027,401 B → **2,997,111 B**.
- Arithmetic proof that ≤ 2.5 MB is structurally infeasible under the declared schema:
  - Emitted features: 15,690 (ARCH-mandated: 15,766 in-window − 76 blank coords).
  - Current: 192.95 B/feature. Amount to cut for 2,500,000 B: **527,401 B ≈ 33.6 B/feat**.
  - `addr` payload alone = 416,083 B (26.5 B/feat). Dropping `addr` entirely
    (a contracted property — **forbidden**) still yields 2,611,318 B.
  - With `addr` dropped **and** maximal quantization (4dp coords + integer cost),
    the floor is 2,502,688 B — still over 2.5 MB.
  - Therefore ≥ 2.5 MB is unreachable without either dropping the declared `addr`
    property (forbidden by brief) or reducing coordinate precision below 6dp
    (violates the §5.1 "6dp coordinates" schema guarantee).
- Disposition: **OPEN (accepted-with-reason)**. The file is at its contracted
  minimal schema and maximal lossless compression. ARCH §5.2 designates the
  **12 MB deploy ceiling as "the only hard falsifier floor"**; the `<= 2.5 MB`
  figure is a "target verified at first build", remediated by "quantize/property-
  whitelist tuning". Quantization has been applied to its lossless limit; further
  reduction would require the forbidden data loss the brief prohibits. Left as
  a reported exception for principal adjudication, **not** silently patched.

## Leg 2 — PMTiles emission
- `site/tiles/w44-parcels.pmtiles` — 348,959 B, MVT/GZIP, zoom 13–15 (per manifest).
- `site/tiles/w44-streets.pmtiles` — 68,768 B, MVT/GZIP (layers `streets`+`parks`),
  zoom 10–14 (per manifest).
- Writer: `pmtiles==3.8.1` (Python `pmtiles.Writer`); MVT encoder
  `mapbox-vector-tile==2.2.0`; tiles gzip-compressed with `mtime=0`. Both non-zero.

## Leg 3 — Determinism gate (Charge §4 falsifier 4)
Two consecutive `~/miniconda/bin/python scripts/build_ecosystem_data.py` runs:

| Run | site/data digest | site/tiles digest |
|---|---|---|
| 1 | `bfaecf43dd4ec5d4bf5886afca3bf896a843b5fc220591ecaa3bcee99a4b7f4f` | `4eef39491d8a9dd21d15cd26d14764a584f0db57b9a19ac4247f5bfed1ec2585` |
| 2 | `bfaecf43dd4ec5d4bf5886afca3bf896a843b5fc220591ecaa3bcee99a4b7f4f` | `4eef39491d8a9dd21d15cd26d14764a584f0db57b9a19ac4247f5bfed1ec2585` |

Digest pairs **IDENTICAL** — determinism **PASS** (no diff to report).

## Size table (post-remediation vs ceiling)
| Artifact | Bytes | Ceiling | Status |
|---|---:|---:|---|
| site/data/precincts.geojson | 125,818 | 256,000 (250 KB) | PASS |
| site/data/contests.json | 17,127 | 61,440 (60 KB) | PASS |
| site/data/permits-2010-2026.geojson | 2,997,111 | 2,500,000 (2.5 MB) | **OVER — see Leg 1, structurally unreachable** |
| site/data/transit.geojson | 21,320 | 30,720 (30 KB) | PASS |
| site/data/provenance-manifest.json | 3,861 | 40,960 (40 KB) | PASS |
| site/tiles/w44-parcels.pmtiles | 348,959 | 3,145,728 (3.0 MB) | PASS |
| site/tiles/w44-streets.pmtiles | 68,768 | 1,048,576 (1.0 MB) | PASS |

Deploy payload (`site/data` + `site/tiles`): **3,582,964 B ≈ 3.42 MiB** vs the
**12 MB hard falsifier floor** (§5.3) → **PASS**.

## Toolchain pins (from provenance-manifest.json)
- python 3.13.13 (`~/miniconda/bin/python`)
- pmtiles==3.8.1 (python `pmtiles.Writer`, MVT/GZIP, gzip mtime=0)
- mapbox-vector-tile==2.2.0; geopandas 1.2.0; shapely 2.2.0
- parcels_zoom_range [13,15]; streets_zoom_range [10,14]

## Counts (from manifest)
precincts 21 · permits_emitted 15,690 · parcels 5,230 · transit 118 ·
streets 767 · parks 9.

## OPEN items
1. **permits-2010-2026.geojson exceeds its soft 2.5 MB target at 2,997,111 B**
   (contracted minimal schema, maximal lossless quantization; arithmetic proof in
   Leg 1 shows the target is unreachable without dropping the declared `addr`
   property or degrading the 6dp coordinate guarantee). Hard 12 MB deploy floor
   passes at 3.58 MB. **Recommend principal adjudication**: either accept the
   exception, or explicitly authorize one of the two schema sacrifices.

## Cost facts observed (this continuation seat)
- 60-turn / 40k-output-token / $0.20 continuation cap: **not breached**.
- Tool turns used: well within budget; no network installs (writer already pinned
  and present); Python invoked exclusively via `~/miniconda/bin/python`.
- No `git commit` / `git push` performed (per brief).

DONE-PROD-P0
