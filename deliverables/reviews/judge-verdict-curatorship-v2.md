I'll read the three documents and inspect the workspace structure in parallel.
Now let me verify workspace structure, deliverable paths, and counts on disk.
Let me ground the review further by checking the charter, ledger, roles config, and whether named paths/artifacts actually exist.
VERDICT: NOT-CONFORMANT — the charge's PRIMARY OBJECTIVE still commissions the superseded v1 "narrated tour" docent in direct conflict with the revised LEGIBILITY contract and its own G5/A5, and its write/acceptance gates are not mechanically triggerable.

FINDINGS:

1. BLOCKER — CHARGE v2, PRIMARY OBJECTIVE (lines 40–45). "The docent then gives the collection its FIRST GUIDED TOURS: narrated walks … audience-aware, every interpretive claim tied to an object"; deliverable "one tour document (the principal's tour), plus the tour's offer list for other audiences." This is the v1 concept the frontmatter says was REPLACED. It contradicts docent SOUL.md:12 ("mandate is LEGIBILITY"), :20 ("rather than narration" is in the charge itself at line 20), :28–31 (facts-only; INTERPRETATION only where permitted), and charge NON-GOALS:126 ("No campaign messaging, framing, or recommendations"). "Audience-aware" tours and an offer list are editorial framing. D1:132–134 says SOUL.md governs on conflict, so the charge contradicts its own governing rule.

2. BLOCKER — PRIMARY OBJECTIVE vs G5/A5 deliverable identity + A6 (lines 42–45, 71, 119–121). G5 names `deliverables/docent-legibility-review.md`; the objective names a tour + offer list; G6 names `deliverables/close-report-curatorship.md`. The curator's "one curatorial report" (line 42) has no path. A6's "three deliverable paths + close report" reconciles to neither set (only two explicit paths exist). Its falsifier "git status at gate shows only the deliverables as new" is false before either seat runs: `git status --short` already shows 18+ untracked entries (`briefs/S-map2-brief.md`, `deliverables/reviews/`, `logs/S2b.log`, `logs/s8b_interactive.png`, `raw/stage-*`, `scratch-quarantine-S1S2/`, `dossier-2e/slices/context/*`). The write-boundary gate cannot fire, and an undefined curator path lets a seat write anywhere and claim compliance.

3. MAJOR — addressee_seats (lines 15–23). The docent gets `-m deepseek/deepseek-v4.1-flash --max-turns 100`; the CURATOR gets no lane, model, or turn budget. Curator SOUL.md:31 forbids trusting a CLI default model id; the seat must guess.

4. MAJOR — frontmatter line 6 calls the docent "interpreter for visitors," reasserting the superseded audit/narration concept even while lines 3–7 declare it replaced. The governing role statement is internally contradictory.

5. MAJOR — A2/A5 falsifiers (lines 104–118). A2 requires "at least 5 spot-checked ledger claims" but its falsifier covers only "a spot check with no printed derivation" — one check passes. A5 requires ">= 10 visitor questions" and "a wayfinding map produced by traversal," yet neither appears in its falsifier. These named goals are passable without being exercised.

6. MAJOR — facts-only guardrail (lines 95–97 vs G5/A5). The verbatim grep list is applied to "the tour document," which G5 does not create; the list itself is external (dossier v2 A6, lines 161–166: 14 stems with a "verbatim-quoted" carve-out), not quoted here. With INTERPRETATION permitted in the legibility review (line 82) but A5 checking only "a label proposal containing editorial language," editorial prose outside label fields passes. Prior `judge-verdict-v1.md`:9 already flagged that list as inadequate.

7. MAJOR — snapshot/boundary rule (lines 26–27, D3:138, MEASURED BASELINE:142–145). "Timestamped snapshots, never tidied" has no acceptance item or falsifier, and a read-only seat cannot snapshot files without violating A6. "Read-only across /home/greenknight/ward44-model" also conflicts with writing deliverables.

8. MAJOR — two-seat coordination. G6 (lines 83–84) is assigned to no seat yet reports "per-goal status" including G5, though seats share no files and dispatch is simultaneous ("then" is undefined as a handoff). Both SOUL.md:32/35 require recording ambiguities in "the ambiguities file"; the charge routes them to the close report, names no ambiguities file, and none exists on disk. No adjudicator is named for curator-vs-docent factual disagreement; D1 defers to SOUL.md only on role-concept conflicts.

9. MAJOR — G4/A4 "objects (by catalog reference)" (lines 68, 110–112). No catalog/index file exists on disk (only `ledger.md` and `manifests/`), and G2 is precisely testing whether catalog entries exist. With no reference namespace, "an exhibition of unnamed objects" is not mechanically falsifiable.

10. MINOR — D4 (lines 139–140) says the dossier charge (v2) "is not yet dispatched," but `CHARGE-2E-DONOR-DOSSIER-v2.md` is on disk; the stated state is stale/unverified.

POINTS OF IMPROVEMENT:

1. Replace all tour/narration/audience language in the objective with the docent's three instruments; make "audience-aware" a per-object visitor question.
2. Assign G6 to a named seat and define a cross-seat handoff artifact only if per-goal status requires it.
3. Inline the facts-only stem list and state that no prose sentence may appear outside label/INTERPRETATION fields.
4. Give the curator an explicit lane and require a pre-write git-status baseline (HEAD + untracked set) before A6 is graded.
5. Define a catalog-reference convention (e.g., `manifests/<file>#<row>` or `ledger.md:<stage>`).
6. Define "timestamped snapshot" for a read-only seat (log entry vs file copy).

WHAT IS MISSING:

1. The curator's deliverable path.
2. Curator launch command, model id, turn budget.
3. Falsifiers for A2's ≥5 count, A5's ≥10 questions and traversal-produced map.
4. A valid A6 baseline and a definition of "three deliverable paths."
5. A named adjudicator / disagreement-routing step.
6. An owner for G6 and an ambiguities file (or explicit SOUL.md override).
7. An inline facts-only grep list and INTERPRETATION scope for the legibility review.
8. An enforceable snapshot mechanism and its falsifier.

BASIS: Read `CHARGE-2E-WORKSPACE-CURATORSHIP-v2.md` (145 lines), curator `SOUL.md` (38), docent `SOUL.md` (43), `CHARTER.md`, `ledger.md` (lines 1–120), `dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md` (lines 155–166). Disk checks: root/deliverables/manifests/dossier-2e listings; `dossier-2e/slices/**` listing; `git status --short` + `git rev-parse --short HEAD` (4ab6a68); `roles.json` at `/home/greenknight/Desktop/roof/tools/roles.json`; confirmed absence of `docent-legibility-review.md`, `close-report-curatorship.md`, any `*curat*` deliverable, any `ambiguities` file, and `charges/` contents. v1 not re-reviewed.
