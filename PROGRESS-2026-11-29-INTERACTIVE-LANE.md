# PROGRESS-2026-11-29-INTERACTIVE-LANE

AS-OF: 2026-11-29 ~21:00 CST (America/Chicago). Program: Ward 44 map lane
→ interactive ecosystem lane (production-map preparation + web build
foundations). Repo: ~/ward44-model (master, PUSHED through 08dd13d).
History lives in ledger.md, dated HANDOFFs, gate records, and JOURNAL
entries — not here.

## Where the interactive lane is

The ecosystem research wave is COMPLETE — all three phases gated, closed,
pushed. House style D is RATIFIED. The ONLY remaining gate on the
production map run (#1 below) is the principal's dispatch order.

## Closed this session (all gated at disk, all pushed through 08dd13d)

1. **RESEARCH-PLAN-2026-11-29-INTERACTIVE-ECOSYSTEM.md** — authored per
   principal's revised intent: supersedes HANDOFF-2026-11-29-HOUSE-STYLE
   scope; three workstreams (W1 web scout / W2 purpose inventory / W3
   house-style) serving the interactive map ecosystem (static layer-stack
   page + temporal interactive + educational historical framing).
2. **CHARGE-ECOSYSTEM-RESEARCH-v1** — authored, then AMENDED per a
   three-body QA panel via opencode/OpenRouter (muse-spark-1.3-contributor,
   muse-ember, glm-5.3 judge): 32 findings → 18 patches (3 BLOCKER) ALL
   FOLDED. Panel verified facts at disk (caught: brace-pattern bundle
   glob, phantom violations-join/ dir, 17 S-census files, git-blob pin
   algorithm, precinct pin 9df907cd…). Token caps raised on principal
   question, measured basis: 60k/50k/40k output per seat (~3x largest
   comparable 21.4k).
3. **PHASE 1 DISPATCHED + COMPLETE** (principal order):
   - Seat 1A web scout: cmd/deepseek-v4.1-flash DIED 3x same-shape
     (silent early exit at web-fetch phase); pivoted to opencode/
     muse-spark-1.3-contributor per principal order. COMPLETE: 17-row
     register, 10 KEEP flags each citing an on-disk asset+role, 5 named
     leads CONFIRMED (reflex OSS-vs-consulting distinction correct),
     5 PASS-with-reason rows (incl. npm-verified tilehuria ghost).
     All 5 falsifiers PASS.
   - Seat 1B purpose inventory: cmd/hy4-flash. COMPLETE: 16/16 assets
     role-lined (7-role taxonomy + plan mapping), pins 4/4
     git-hash-object verified, all counts measured, delivery-check
     PASS-WITH-REASON (headless browser unavailable in seat; folium
     prototype statically inspected: Leaflet 1.9.4, CDN deps, 4 geoJSON;
     GitHub Pages VIABLE — no build step; keep 427MB captures out of
     payload).
4. **PHASE-1 GATE: PASS.** Dead spend recorded: 3 aborted cmd 1A launches.
5. **PHASE 2 DISPATCHED + COMPLETE**: opencode/deepseek-v4.1-flash
   (model kept, lane pivoted). house-style-proposal.md: 3 named UNORDERED
   options (ASSESSOR'S DESK / NIGHT-OF / CARTOGRAPHER-NEUTRAL), all
   parameters source-cited, all hard constraints PASS, 84/120 lines,
   falsifier PASS. (One cosmetic line-split artifact confirmed as display
   interleaving only — file clean at disk.)
6. **ADDENDUM-D RATIFIED** (principal): house style D — "The Public
   Ledger" — light-editorial fusion of A+C (B's dark palette REJECTED),
   NYT election-results FUNCTIONAL GRAMMAR, progressive-disclosure
   social-context lenses. Binding spec:
   deliverables/ecosystem-research/ADDENDUM-D-RATIFIED.md. Ratified
   resolutions: navy #1f3a5f = interactive/active-state-only domain
   (never data); signal red #c62828 = political emphasis + UNOFFICIAL
   stamp domain (never UI); UNKNOWN = hatch /// over grey; era bands as
   lens + year ticks as control; serif/sans/mono hierarchy;
   MapLibre GL + static GitHub Pages + PMTiles + componentry chassis
   (Reflex demoted to future docent backend; NO dark mode in v1).

## Interactive-lane open items (dependency order)

1. **PRODUCTION-RUN CHARGE ← NEXT** — first formal charge (full anatomy,
   sha pins, two-sided falsifiers) rendering 21 precincts + final
   interactive TO THE ADDENDUM-D SPEC. NOT YET AUTHORED. Fires only on
   the principal's dispatch order — staging never launches.
2. **Principal-side delivery check** — 3-minute standalone browser look at
   maps/prototype_interactive.html (seat could not drive a browser
   headlessly). Static inspection PASS; confirm render + console clean.
3. **v1 scope (principal's approved framing)**: production v1 = static
   base + political layer + ONE context lens (progressive disclosure,
   NYT-minimal default); full social-context suite lands as v1.1 lenses.
4. **Polling-place overlay** — GAP stands (BoE 403s); principal's layer.
5. **Layer C strawman editorial markup** — awaits principal pass.
6. **Hosting**: GitHub Pages confirmed viable + ratified as preference.
   No .nojekyll/docs/CNAME at repo root yet — decide layout at build.

## Lessons this session (class + falsifier)

- cmd/deepseek-v4.1-flash long-run seats can die silently mid-web-work
  (3x same shape, exit 0, no stderr); opencode same model survived. Lane
  falsifier: if a cmd seat exits 0 without its close-file marker, pivot
  to opencode lane after the 2nd same-shape failure (pty rule insufficient
  — the death is not a TTY artifact).
- Parallel terminal outputs interleave in this session's transcript and
  LOOK like file corruption; grep/sed the FILE before repairing anything
  (3 false alarms tonight).
- opencode run + timeout wrapper works for long seats; keep outputs under
  deliverables/<lane>/ and per-seat close files with per-seat DONE markers
  (charge-level marker belongs to the orchestrator close only).
