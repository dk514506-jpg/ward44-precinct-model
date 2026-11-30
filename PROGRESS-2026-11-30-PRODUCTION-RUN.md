# PROGRESS-2026-11-30-PRODUCTION-RUN

AS-OF: 2026-11-30 ~12:30 CST (America/Chicago). Program: Ward 44 map lane.
Repo: ~/ward44-model (master, PUBLIC, PUSHED through 99c6b24). History
lives in ledger.md, dated closes, and JOURNAL entries — not here. Later
phase closes overwrite this fixed path.

## Where the map lane is

**CHARGE-PRODUCTION-MAP-RUN-v1 is COMPLETE (6/6 falsifiers PASS) and the
Public Ledger is DEPLOYED:** https://dk514506-jpg.github.io/ward44-precinct-model/
(GitHub Pages, /docs on master, build status `built`, data + tokens serving).
The 27 print plates exist under deliverables/production-run/plates/ (not part
of the web payload by design). Nothing is staged or awaiting ratification in
this lane; next moves are principal-owned.

## What shipped (all gated at disk, pushed through 99c6b24)

1. **Tokens + validator** — tokens/public-ledger.tokens.json incl.
   contextLenses.unitBands (8 hexes incl. 4 reserved bands, zero
   collisions); scripts/validate_tokens.py enforces all six §2.1
   invariants incl. WCAG 2.x pinned formula; exit 0.
2. **Deterministic ETL** — scripts/build_ecosystem_data.py: byte-identical
   double-run over site/data AND site/tiles (digests in CLOSE-P0-ETL.md).
   15,690 permits 2010–2026 with coords; 12 ContestSpecs; precincts
   44001–44021; parcel counts 5,230/2,736 UNKNOWN. Toolchain pinned
   (pmtiles==3.8.1, raw MVT post MapLibre fix).
3. **27 print plates** — deliverables/production-run/plates/ (6 ward +
   21 precinct) at exact 3600×2400; badge/blank checks PASS; duplicated
   44008 caveat defect fixed in render_plates_d2.py.
4. **The Public Ledger web app** — site/ (React+TS+Vite+MapLibre+pmtiles);
   dist 5.41 MB ≤ 12 MB floor; headless QA at 1440×900 + 390×844, zero
   console errors, precinctsRendered==21; PII content-grep clean;
   .nojekyll present; docs/ = deploy payload.
5. **Paper trail** — CLOSE-P0-ETL / CLOSE-1A-PLATES / CLOSE-1B-WEB /
   CLOSE-P2-QA (incl. P2-R1 fix-cycle section) /
   CLOSE-PRODUCTION-MAP-RUN-v1 (terminal marker
   DONE-PRODUCTION-MAP-RUN-v1); panel artifacts under
   deliverables/ecosystem-research/panel-neon-review/; all seat prompts
   under charges/_dispatch/.

## Cost (DB-truth)

$0.3288 total, 11 seat sessions (14.42M in / 331k out tokens, cmd/GOAT
ledger). 1B build on mimo (Xiaomi plan, zero incremental). All per-phase
dollar caps respected.

## Open threads (none blocking)

1. **External SIGTERM killer** — 3 seat kills today (2 mimo, 1 cmd
   tracked); root cause NOT identified. Mitigation in use: detached
   launch (start_new_session) + one-shot cron watchdog. Next session:
   correlate kill timestamps with gateway/service restart logs.
2. **Phase-0 soft-target exception** — permits-2010-2026.geojson
   2,997,111 B vs soft 2.5 MB target (12 MB hard floor passes with
   margin; target proven unreachable without contracted schema loss).
   Adjudicated ACCEPTED; revisit only if the payload grows.
3. **Google Fonts egress** — flagged by QA as a non-falsifier note
   (font fetch at runtime is a third-party dependency of the page).
   Cosmetic; disposition open.
4. **Public-repo exposure posture** — principal accepted attribution
   corpus public; names-register (1.09 GB, donor/owner PII) is
   gitignored and never pushed. If posture changes: move corpus to a
   private repo, keep only site payload public.
5. **Cloudflare** — account OAuth flow not completed (callback timeout);
   dropped when Pages went live. No credential stored.

## Next session entry points

- House-style/lane continuity: HANDOFF-2026-11-29-HOUSE-STYLE.md and
  PROGRESS-2026-11-29-MAP-LANE.md are SUPERSEDED for run status by this
  file; the ecosystem-lane documents (PROGRESS-2026-11-29-INTERACTIVE-LANE)
  remain authoritative for the other two workstreams (temporal lens,
  educational frame).
- If deploying updates: rebuild site (`npm run build`), sync to docs/,
  commit, push — Pages rebuilds automatically from /docs.
- If running new seats: use detached launch + watchdog from the start
  (open thread 1); never dispatch mimo without `--yolo --dir`.
