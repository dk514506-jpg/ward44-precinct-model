# CLOSE-1B-WEB — Seat 1B (Interactive Web App v1) — Finish Micro-Resume

**Charge:** `CHARGE-PRODUCTION-MAP-RUN-v1`
**Charge sha256:** `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d` (Gate A verified — MATCH)
**Seat:** 1B — The Public Ledger (MapLibre GL + PMTiles + React)
**Resume profile:** cross-lane finish seat; predecessor build was substantive-complete and killed twice by external SIGTERM. This seat did NOT rewrite the app; it ran verification legs, applied only mechanical fixes, and closed.
**Run date:** 2026-11-30
**No `git commit` / `git push` performed** (per brief).

---

## 1. LINEAGE

Predecessor lane: `xiaomi/mimo-v2.6-pro` (local `mimo` CLI). Two external SIGTERM kills occurred *after* the substantive build (src complete, dist built). Log evidence:

| Log | Size | Contents (evidence) |
|---|---|---|
| `logs/SEAT-1B-PROD.log` | 94,374 B | Full build transcript. **Tail ends mid-`splitCompare` fix**: `src/App.tsx(544,11): error TS2322: Type 'PublicLedgerAppState' is not assignable to type 'AppState'. Property 'splitCompare' is missing...` then `→ Read site/src/App.tsx [limit=20, offset=538]` — the seat was reading the fix target when killed. |
| `logs/SEAT-1B-PROD.attempt1-permissionwall.log` | 76,482 B | Earlier attempt 1; reached data/manifest emission before permission wall. |
| `logs/SEAT-1B-FINISH.log` | 274 B | First finish attempt: `Real defect surfaced: 'Unimplemented type: 4' — MapLibre is parsing gzip-compressed MVT as raw protobuf...` then `Warning: Reached maximum conversation turns (30)... Retry with --max-turns 60`. |
| `logs/SEAT-1B-FINISH2.log` | 0 B | Second finish attempt — killed before any output (empty). |
| `logs/SEAT-1B-CONT.log` | 35 B | Continuation banner: `> build · mimo-v2.6-pro`. |

External SIGTERM is the orchestrator/nanny kill (not recorded as a numeric signal inside the seat logs; the transcript simply stops). Orchestrator-verified state at handoff: `site/src/` complete (App.tsx, MapView.tsx, layers.ts, types.ts, tokens.ts, …), `site/dist/` built (4,605,207 B), `site/node_modules` present, package.json pins exact versions.

**Gate A:** `sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` → `b7bbdd7d…83f938d` — MATCH. Proceeded.

**Type defect status at handoff:** The predecessor's TS2322 `splitCompare` error referenced in `SEAT-1B-PROD.log`'s tail was **not present on disk** at resume — `npx tsc --noEmit` returned exit 0 on the first run. No TS source fix was required by this seat.

---

## 2. NPM PINS (site/package.json + package-lock resolved)

| Package | package.json pin | Lockfile resolved |
|---|---|---|
| maplibre-gl | `4.7.1` | 4.7.1 |
| pmtiles | `3.2.1` | 3.2.1 |
| react | `18.3.1` | 18.3.1 |
| react-dom | `18.3.1` | 18.3.1 |
| @types/react | `18.3.12` | 18.3.12 |
| @types/react-dom | `18.3.1` | 18.3.1 |
| @vitejs/plugin-react | `4.3.4` | 4.3.4 |
| typescript | `5.6.3` | 5.6.3 |
| vite | `5.4.11` | 5.4.11 |

All pins exact (no caret/tilde); lockfile matches declarations.

---

## 3. AUTHORIZED TILE-COMPRESSION LEG (ledger.md PHASE 1 DEFECT AUTHORIZATION, 2026-11-30)

Authorized remediation: re-emit BOTH `site/tiles/*.pmtiles` with UNCOMPRESSED (raw) internal MVT encoding (`pmtiles.Writer`, `compression=None`), keep the mapbox-vector-tile encoder unchanged, keep zoom ranges and property schemas identical, update provenance-manifest toolchain pins, re-run the determinism double-run over `site/data` AND `site/tiles`, record new digests.

**Edits to `scripts/build_ecosystem_data.py` (ETL pipeline — the ONLY ETL change):**
- `build_pmtiles()`: removed `gzip.compress(raw, mtime=0)`; now `w.write_tile(zxy_to_tileid(z, x, y), raw)` (raw MVT bytes).
- PMTiles header: `"tile_compression": Compression.GZIP` → `Compression.NONE`.
- Docstring determinism note: `gzip mtime=0` → `raw (uncompressed) MVT tiles`.
- Manifest `toolchain_pins`: `pmtiles_writer` → `"pmtiles==3.8.1 (python pmtiles.Writer, MVT/raw)"`; `pmtiles_tile_compression` → `"none (raw MVT)"`.
- Mapbox-vector-tile encoder call, zoom ranges (`parcels 13–15`, `streets 10–14`), and property schemas **unchanged**.

**Determinism double-run (two consecutive `~/miniconda/bin/python scripts/build_ecosystem_data.py`, both exit 0):**

```
data run1/run2:  8f4b73b8a89344af45c6e74e8a1a66ecfd2b42de71563b06c42b323bd66b88f2  -
                8f4b73b8a89344af45c6e74e8a1a66ecfd2b42de71563b06c42b323bd66b88f2  -   → IDENTICAL
tiles run1/run2: 7a3e989ac85aaf79771837624b682f148fc77cd714607a71648572b482d0c339  -
                7a3e989ac85aaf79771837624b682f148fc77cd714607a71648572b482d0c339  -   → IDENTICAL
```

**New tile digests + sizes:**

| File | sha256 | Bytes (raw) | Prior (gzip) |
|---|---|---|---|
| `site/tiles/w44-parcels.pmtiles` | `d72a641cd3a2a55160a0a4ed4633ffcbcb8af93c0450c05f1bbde2412bae07fa` | 1,081,523 | 348,959 |
| `site/tiles/w44-streets.pmtiles` | `efc949ed92cb39109586d7435dfb8b6051f40ac6748358dc6581ef0152df11ca` | 142,649 | 68,768 |

**Validity of new archives (independent, Node: pmtiles `FileSource`/`FetchSource` + `@mapbox/vector-tile` + `pbf`):**
- Header reads `tileCompression=1 (None)`, `tileType=1 (Mvt)`.
- Full sweep of both archives: parcels 22 tiles, streets 11 tiles → **0 parse errors**; layers decode as `parcels` / `streets`+`parks`. Sample z15/8406/12170: 14,514 B, first byte `0x1a` (valid MVT layer tag).

---

## 4. VERIFICATION LEGS (raw results)

### Leg 1 — `npx tsc --noEmit`
```
$ cd site && npx tsc --noEmit
tsc_exit=0
```
Exit 0. (Also re-confirmed clean inside `npm run build`, which runs `tsc --noEmit && vite build`.)

### Leg 2 — Payload size
```
$ du -sb site/dist
5411635	site/dist
```
5,411,635 B ≤ 12,582,912 B (12 MB) — **PASS** (43% of cap).

### Leg 3 — Headless render, 1440×900 and 390×844
Served `site/dist` over a Range-capable local HTTP server (Node static server with `Accept-Ranges` / 206 byte-serving; Python `http.server` was rejected because PMTiles requires HTTP byte-range serving — see OPEN). System Chrome (Playwright 1.65.1, `channel:'chrome'`; the cached Playwright chromium build `1247` was absent). Assertions: zero `console.error`, zero `pageerror`, `window.__PUBLIC_LEDGER.precinctsRendered == 21`, ≤1 active context lens.

RAW (first pass, before mechanical fixes): failed with 2–6 console errors — pmtiles byte-serving errors + `Unimplemented type: 4` ×3 + `/favicon.ico` 404.
RAW (final pass, after mechanical fixes below):
```
{"size":"desktop-1440x900","pass":true,"console_error_count":0,"console_errors":[],
 "pageerror_count":0,"pageerrors":[],
 "ledger":{"precinctsRendered":21,"activeContestId":"schoolboard_4a","activeContextLensId":null,"tokenVersion":"1.0.0"},
 "precinctsRendered":21,"active_lenses_dom":0}
{"size":"mobile-390x844","pass":true,"console_error_count":0,"console_errors":[],
 "pageerror_count":0,"pageerrors":[],
 "ledger":{"precinctsRendered":21,"activeContestId":"schoolboard_4a","activeContextLensId":null,"tokenVersion":"1.0.0"},
 "precinctsRendered":21,"active_lenses_dom":0}
OVERALL_PASS
```
**PASS at both viewports.**

**Residual-error root cause + mechanical fixes (front-end only; NOT the ETL pipeline):**
1. `Unimplemented type: 4` ×3 — traced to the **glyph source**, not the tiles. MapLibre requested `https://fonts.openmaptiles.org/Open%20Sans%20Regular,Arial%20Unicode%20MS%20Regular/0-255.pbf`, which returns an **HTML document** with HTTP 200 (first bytes `<!DOCT` = `3C 21 44 4F 43 54`; byte `0x3C` → wire type 4). MapLibre parsed HTML as PBF → `Unimplemented type: 4`. The host does not serve the `Arial Unicode MS Regular` fallback in a combined fontstack. Fix: `site/src/layers.ts` — both symbol layers (`precinct-labels`, `street-labels`) `text-font` `['Open Sans Regular','Arial Unicode MS Regular']` → `['Open Sans Regular']` (single font returns a valid PBF, verified `0x0a` first byte).
2. `/favicon.ico` 404 console error — Fix: `site/index.html` added `<link rel="icon" href="data:," />` to suppress the browser favicon request.

Both are mechanical, single-line, no redesign. Rebuilt via `npm run build` (exit 0); dist grew 4,605,207 → 5,411,635 B (still ≤ cap).

### Leg 4 — PII grep over `site/dist` file CONTENTS
```
-- contact_ --
      1 site/dist/data/provenance-manifest.json:contact_
-- attribution/ --
      1 site/dist/data/provenance-manifest.json:attribution/
      1 site/dist/data/provenance-manifest.json:attribution/captures/
      1 site/dist/data/provenance-manifest.json:attribution/captures/e5-permits-ward44.csv
      1 site/dist/data/provenance-manifest.json:attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
```
All hits are confined to `provenance-manifest.json` (caveat prose / frozen `frozen_input_pins_git_blob` keys) — the brief's explicit whitelist. **Zero hits in any non-whitelisted bundle file → PASS.** No deploy-bundle filename matches an `attribution/captures/` filename (bundle names: `assets/*`, `data/{contests,permits-2010-2026,precincts,provenance-manifest,tokens,transit}.*`, `tiles/*.pmtiles`, `index.html`).

### Leg 5 — `site/dist/data/tokens.json` vs `tokens/public-ledger.tokens.json`
```
$ diff -q site/dist/data/tokens.json tokens/public-ledger.tokens.json && echo TOKENS_IDENTICAL
TOKENS_IDENTICAL
```
**PASS.**

---

## 5. CHANGE SET (no commit)

- `scripts/build_ecosystem_data.py` — authorized tile-compression re-emit (raw MVT) + manifest pins + docstring. (ETL)
- `site/src/layers.ts` — drop unsupported fallback font in both symbol layers. (mechanical)
- `site/index.html` — inline `data:` favicon link. (mechanical)
- Regenerated outputs: `site/data/*` (manifest compression pin updated), `site/tiles/*.pmtiles` (raw MVT), `site/dist/*` (rebuilt bundle).
- Diagnostic scratch (`site/repro*.mjs`) created during investigation then removed; not left in the tree.

Note: `site/` and `scripts/` are untracked in git (predecessor scaffolds), so `git diff --stat` is empty for them.

---

## 6. OPEN ITEMS / NOTES

1. **PMTiles requires HTTP Range (byte-serving).** `python -m http.server` returns 200-with-full-body and PMTiles throws *"Server returned no content-length header... / supports HTTP Byte Serving."* The headless leg therefore used a Range-capable static server (206). GitHub Pages serves Range, so production is unaffected. Flag for Phase-2 QA: use a Range-capable server, not `python -m http.server`.
2. **Glyph dependency is external** (`fonts.openmaptiles.org`). Verified reachable here and returns valid PBF for the single `Open Sans Regular` font. Offline builds will have no map labels (not a console error for tiles; glyph fetch would fail gracefully). Environmental, not a bundle defect.
3. **Headless browser tooling:** used system Chrome via Playwright 1.65.1 (`channel:'chrome'`) because the Playwright-cached chromium build (`1247`) was not present on this host; assertion coverage is unchanged.
4. **Raw MVT costs ~+0.9 MB** vs gzip (tiles 348,959+68,768 → 1,081,523+142,649 B). Total bundle 5.41 MB, well under the 12 MB cap. This is the deliberate trade for a raw-MVT-in-PMTiles archive per the authorized fix.
5. **Observation for the record:** the predecessor attributed `Unimplemented type: 4` to gzip MVT. The authorized raw re-emit was executed as ordered and independently re-validated (all 33 tiles parse). Post-fix diagnosis showed the *residual* console error originated from the external glyph endpoint returning HTML for the combined fontstack — a separate latent defect, fixed mechanically here. Both the tile re-emit and the glyph fix were necessary for a zero-console-error PASS.
6. No cap breach observed (well inside 60 turns / 40k output tokens / $0.30).

---

DONE-PROD-1B
