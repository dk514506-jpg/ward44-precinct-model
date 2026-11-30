You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT 1B FINISH (micro-resume, cross-lane) — QA Legs & Close

## Profile
You finish a predecessor web-build seat (xiaomi/mimo-v2.6-pro) that was killed twice by EXTERNAL SIGTERMs after the substantive build was already complete. You do NOT rewrite the app. You run the verification legs, fix only mechanical failures found, and close. No `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: STOP, write close with `NOT-DONE`.

## State on disk (verified by orchestrator)
- `site/src/` complete (App.tsx, MapView.tsx, layers.ts, types.ts, tokens.ts, …)
- `site/dist/` built: index.html, assets/, data/, tiles/ — 4,605,207 B total
- `site/node_modules` present; package.json pins exact versions (maplibre-gl 4.7.1, pmtiles 3.2.1, react 18.3.1, …)
- Predecessor was fixing a TS2322 `splitCompare` type error when first killed — run `cd site && npx tsc --noEmit` FIRST: if it still errors, fix the minimal type-level defect(s) only, rebuild (`npm run build`), and record what you changed.

## Verification legs (record RAW output of each in the close)
1. `npx tsc --noEmit` exit 0 (after any minimal fix above).
2. `du -sb site/dist` — payload ≤ 12 MB (12,582,912 B).
3. Serve `site/dist` on a local HTTP port (e.g. `python -m http.server` in background of the seat's own shell); headless load at 1440×900 AND 390×844 (playwright/chromium is available via npx; if headless browser tooling is unavailable, record OPEN with the exact failure and use the built-bundle static checks as partial). Assert: zero `console.error`/`pageerror`, `window.__PUBLIC_LEDGER.precinctsRendered == 21`.
4. PII grep over `site/dist` file CONTENTS for `contact_` strings and `attribution/` filenames — zero hits expected (manifest caveat prose excepted).
5. Verify `site/dist/data/tokens.json` matches `tokens/public-ledger.tokens.json` (diff).

## Additional authorized leg (see ledger.md Phase 1 defect authorization)
The predecessor found: MapLibre fails to parse `site/tiles/*.pmtiles` written as GZIP-compressed MVT (`Unimplemented type: 4`). Fix mechanically: re-emit BOTH pmtiles files with UNCOMPRESSED (raw) internal MVT encoding (`pmtiles.Writer` with `compression=None` — keep the mapbox-vector-tile encoder unchanged), keeping zoom ranges and property schemas identical. Then update `site/data/provenance-manifest.json` toolchain pins (`pmtiles_tile_compression`), re-run the double-build determinism check over site/data AND site/tiles, and record the new digests. Do not change anything else in the pipeline. Then continue with the verification legs and close as below.

## Caps
60 tool turns · 40k output tokens · $0.30. Breach → `PARTIAL` + halt in close.

## Close File
`deliverables/production-run/CLOSE-1B-WEB.md`: charge sha, lineage (two external-SIGTERM kills on mimo lane + log paths, orchestrator-verified dist state at handoff), npm pins table, each leg's raw result, OPEN items, and END with literal line `DONE-PROD-1B`.

## Completion Receipt
End with exactly `DONE-PROD-1B` (or `NOT-DONE` + one-line reason).

BRIEF-END
