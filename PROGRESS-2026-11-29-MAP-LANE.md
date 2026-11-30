# PROGRESS-2026-11-29-MAP-LANE

AS-OF: 2026-11-29 ~18:50 CST (America/Chicago). Program: Ward 44 map lane
(production-map preparation). Repo: ~/ward44-model (master, PUSHED through
de0de58 — working tree clean). History lives in ledger.md, dated HANDOFFs,
gate records, and JOURNAL entries — not here. Later phase closes overwrite
this fixed path.

## Where the map lane is

The map-fabric wave is COMPLETE and the alignment diagnosis is DONE. The
production map run (first formal charge) is UNBLOCKED on evidence; its only
remaining gate is the house-style research → principal ratification.

## Closed today (all gated at disk, all pushed)

1. **MNJ adjudication (map-fabric wave's final seat)** — gate PASS,
   SOUND-WITH-AMENDMENTS. B1–B12 independently confirmed; defect-2
   adjudicated (MVR bucket-first reading concurred). Cost DB-truth
   $0.01350082. Note: last-night's failed MNJ dispatch attempts (14 probes
   + 14 warmups, ~$0.015 dead) are visible in the opencode DB; root cause
   was a missing in-file DONE-MVR terminal marker (fixed as a faithful
   transcription, commit 3645e47).
2. **Defect-2 RESOLVED (principal-ratified)** — bucket-first amendment
   applied deterministically via the collision tag: unit_band=UNKNOWN +
   band_source=class on the 1,044 collision-tagged designation rows
   (1,040 condominium + 4 institutional_exempt), flags retained, other
   4,186 rows byte-identical on all 47 cols. UNKNOWN grain now
   2,736/5,230 = 52.3%. Disposition + shas:
   map-fabric/defect-2-resolution.md (commit f1812ba).
3. **Disk-vs-GitHub audit** — commits were in sync; the gap was untracked
   files. Folded: 8 small dispatch prompts/logs + capture census dotfiles
   (dc88790), 33 seat session logs (c95ee6f). register.csv (1 GB) stays
   local-only per design (.LOCAL-ONLY.txt, sha-verified intact).
4. **ALIGNMENT DIAGNOSIS GATED PASS** (commits fec610d → de0de58; costs
   ALN $0.046416 + ALNc $0.020113 = $0.066529 measured) —
   map-fabric/alignment/:
   - VERDICT: **NEITHER fires as written.** H-B (systematic
     transformation offset) REJECTED (mean-vector ratio ≤0.23 everywhere;
     brute-force shift improves mean residual only 0.65%). H-A letter
     fails (A1 false) with a DECLARED suggestive observation: M3 legacy
     lines align 3.4× better than M2 at the pct-4/8 recut stratum
     (1.46 m vs 4.96 m, n=643; window-sensitive — corridor subset shows
     almost no contrast; do not treat as established).
   - DOMINANT FACT: uniform ~10 m DIRECTIONLESS base-convention offset
     between the 2021 parcel layer and the current-generation precinct
     lines, ward-wide (per-precinct medians 9.9–12.3 m except pct 8
     4.57 m / pct 3 5.62 m; parcel→OSM-centerline distance is the same
     9.98 m). This is a property of the PUBLIC SOURCE LAYERS, not our
     pipeline. M1 ≡ M2 to the decimal (effectively one geometry).
   - OPERATIONAL: **production map run PROCEEDS, no rebuild.** Carried
     caveat: any future parcel-corner-precise product states the ~10 m
     source-layer precision limit.
   - Close is a LABELED RESCUE (two cap-deaths, substance survived both;
     gate completed close + determinism). Defects declared: charge F3's
     H-A rule encoded the contrast direction backwards (authoring
     defect); cosmetic plate typo "all-recuv" declared unfixed.

## Map-lane open items (dependency order)

1. **HOUSE-STYLE RESEARCH** ← NEXT (the only remaining gate on
   production). Orchestrator researches and PROPOSES; principal ratifies.
   Full task definition + resume instructions:
   HANDOFF-2026-11-29-HOUSE-STYLE.md (repo root).
2. **PRODUCTION RUN** (21 precincts + final interactive = first formal
   charge) — unblocked on evidence; fires after house-style ratification
   + principal dispatch order.
3. **Interactive delivery check** (#3) — 3.3MB prototype_interactive.html
   failed to load for principal (Obsidian import suspected); verify
   standalone-browser render; GitHub Pages option. Two-minute check.
4. **Polling-place overlay** — GAP declared (BoE 403s); unblock:
   campaign-supplied list (best) or FOIA. Principal's layer.
5. **Layer C strawman editorial markup** — deliverables/layer-C-strawman.md
   awaits principal pass. Principal's layer.
6. Related principal-layer debts: editorial pass on donor dossier +
   ownership/reduction appendix; three curatorship ratifications; docent
   L1–L5 labels.

## Lessons this session (class + falsifier)

- A close report can be substantively complete yet fail a downstream
  seat's dependency guard if the terminal marker is missing FROM THE
  FILE. Grep the marker in the file, not just the seat log (MNJ case).
- `git add <directory>` sweeps local-only artifacts into commits; remote
  pre-receive rejects, amend with git rm --cached, verify sha after.
- Lane defaults: cmd/GOAT (deepseek-v4.1-flash class) is the DEFAULT for
  ALL seats; opencode/OpenRouter only when the principal names it for
  that wave. Recorded in skill seat-lane-ops.md.
- Charge rules must encode the mechanism's ACTUAL predicted direction
  (F3 inversion); when a seat dies mid-validation of a suspicious
  result, the continuation's first deliverable is the adjudication.
