You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT 1B — Interactive Web App v1 "The Public Ledger" (CHARGE-PRODUCTION-MAP-RUN-v1)

## Profile
You are a front-end build engineer. You consume the frozen token artifact and ETL bundle exactly as they are — you never modify `tokens/`, `site/data/`, `site/tiles/`, `scripts/`. You scaffold, build, verify headlessly, and close. No `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: STOP, write your close reporting `NOT-DONE` with the observed hash.

## SECOND ACTION — Inputs
Read `tokens/public-ledger.tokens.json` (read at runtime, never hardcode), `site/data/contests.json` (ContestSpec array drives everything), and the ARCHITECTURE contract §3 (TypeScript interfaces) + §4 (layer stack Z-order) + §5.2/§5.3 (npm pins, deploy boundary).

## Deliverable
Static React + TypeScript + Vite + MapLibre GL JS + `pmtiles` + componentry/shadcn under `site/` (app source in `site/src/`, build output per the principal's `/docs`-on-master layout NOT your concern — emit to `site/dist/` and stop). Implement Charge §3 Seat 1B scope:
- NYT-minimal default landing: ward political choropleth + 3-plane reference geography + 2–3 direct annotations + full-width bottom legend with 21-precinct rug strip + amber `UNOFFICIAL 2026` ribbon when triggered.
- Topology-matched contest switcher (all 12 ContestSpecs; P1 hinge, P2 leader-hue via `leaderHueMap`, P3 declared windows/breaks, P4 one-sided sienna).
- Max-1-active Context Lens: Temporal Permits (glyphs + year scrubber 2010–2026 + 1y/3y/cumulative) and Semantic-Zoom Parcel Fabric (z≥14.5 or toggle; `class_bucket` vs `unit_band` sub-modes with the exact token palette incl. 45° UNKNOWN hatch + reserved-band legend note; provenance drawer).
- Click-lock precinct dossier panel + Split-Compare mode.
- MapLibre layer stack strictly per ARCHITECTURE §4 (18 layers, bottom-to-top, exact paint rules incl. the 0.82→0.16 precinct wash and 0.0→0.88 parcel fade at 14.5→15.5).
- `window.__PUBLIC_LEDGER = { precinctsRendered, activeContestId, activeContextLensId, tokenVersion }`.
- npm dependencies pinned to exact versions; version list recorded into a copy of the provenance info in your close (do not mutate `site/data/provenance-manifest.json`).

## Verification legs (run yourself, record raw results)
1. `npm run build` (or equivalent) succeeds; `site/dist/` populated.
2. Total deploy payload ≤ 12 MB (`du -sb site/dist`).
3. Serve `site/dist` on a local HTTP port; headless load at 1440×900 and 390×844; assert zero `console.error`/`pageerror`, `window.__PUBLIC_LEDGER.precinctsRendered == 21`.
4. Zero PII: grep built bundle for any `contact_` field content and `attribution/` filenames — expect zero hits.

## Caps (Charge §5)
50 tool turns · 80k output tokens · $0.65 dollar cap. Breach → `PARTIAL` + halt, state resumable, explained in close.

## Close File
`deliverables/production-run/CLOSE-1B-WEB.md`: charge sha, npm pins, build result, payload size, headless QA raw outputs, OPEN items, and END with the literal line `DONE-PROD-1B`.

## Completion Receipt
End your final reply with exactly `DONE-PROD-1B` (or `NOT-DONE` + one-line reason).

BRIEF-END
