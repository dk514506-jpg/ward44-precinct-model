# HANDOFF — Ward 44 dossier campaign (2e), assembly line PRIMED
Written: 2026-11-24. Principal: Dallas (Discord "DallyBob"). Orchestrator: Silvey.
Repo: /home/greenknight/ward44-model (git, push at stage closes).

## WHERE WE ARE (one paragraph)

The 2e donor-dossier campaign retrieved, gated and froze the full evidence
inventory (slices + dossier assembly line Phases A/B/C + HISTVAL + APPEALS
+ the donor dossier itself), and STAGED the final analysis leg — Seat D
(ownership clusters + assessment-reduction analysis) — as a 10-item micro-seat
assembly line (todo D1-D10) with briefs written, models ruled, and NOTHING
launched. Standing law: authoring/staging NEVER launches; dispatch requires
the principal's explicit order.

## PRIMED ASSEMBLY LINE (launch on the principal's word)

Dispatch: dossier-2e/DISPATCH-2E-SEATD-v2.md (charge contract:
CHARGE-2E-SEATD-OWNERSHIP-v1.md, sha ec304c9c...). Briefs:
dossier-2e/dossier-work/d-ownership/briefs/D-D<1,2,3,4,5,7,8,9>-brief.md.
Campaign todo D1-D10 carries each item's success criteria.

| todo | role | model (cmd/GOAT unless noted) | goal | cap |
|---|---|---|---|---|
| D1 | builder | tencent/hy4-flash | G0 verify 12 shas + G1 owner-year table | 15 |
| D2 | builder | tencent/hy4-flash | G2 clusters (mechanism-labeled) | 20 |
| D3 | builder | tencent/hy4-flash | G3 reduction history 1999-2026 | 30 |
| D4 | builder | tencent/hy4-flash | G4 appeal-decision facts | 20 |
| D5 | builder | tencent/hy4-flash | G5 ratios + G6 class shifts | 20 |
| D6 | orchestrator | — | gate D1-D5 handoffs (shas + falsifier spot-checks) | — |
| D7 | mechanic | minimax/minimax-m3.1-flash | boundary + sha + grep gate | 15 |
| D8 | mechanic | minimax/minimax-m3.1-flash | independent numeric reproduction (own code) | 30 |
| D9 | author | deepseek/deepseek-v4.1-flash | appendix + close report (verified numbers ONLY) | 40 |
| D10 | orchestrator | — | final gate + promote to deliverables/ | — |
| standby | adjudicator | meta/muse-spark-1.3-contributor (OpenRouter, opencode lane) | fires ONLY on a D8 DISCREPANT | as needed |

Launch pattern (validated all campaign): per micro-seat, background terminal:
cd ~/ward44-model && cmd -p --yolo --tools-all --max-turns <cap> -m <model>
"$(cat dossier-2e/dossier-work/d-ownership/briefs/D-D<n>-brief.md)" > <log>
Adjudicator (if needed): opencode run -m openrouter/meta/muse-spark-1.3-contributor.
Gate each handoff (reproduce shas + one falsifier spot-check per goal) BEFORE
launching the next seat; record in dossier-2e/GATES-2e.md. Linear D1->D5, then
D7+D8, then D9, then D10 promote to deliverables/.

## FROZEN EVIDENCE INVENTORY (all gated PASS, all sha-pinned)

- Donor: census 1,032 rows (per-period reconciliation $0.00; committee created
  2022-08-26); roster 95 entities; Peak CONFIRMED ($500, 12/15/2022; 41 in-ward
  property hits across 6 PINs/5 precincts); "JBJ" = BJB Properties Inc.
  (principal ruling; BJB = confirmed donor, ZERO in-ward hits; news tie:
  Connect CRE 2025-02-21 $11.1M Lument loan; Astor House SRO-conversion quote).
- Dossier: dossier-2e/dossier-work/c-assembly/donor-development-dossier.md
  (5 entity sections incl. DLG Management $13,500 + 79 hits — the largest
  finding; GB Property Management; Koehler; Borovicka; 16 news ties; 46
  tier-2 quarantined; RESOLUTIONS + TIER-2 appendix; facts-only).
- HISTVAL: assessed values 1999-2021 (uzyt-m557, 367,868 rows, all 23 years)
  + tnes-dgyi cross-check (195,723). R6 covers 2022-2026. Union window
  1999-2026 — the long appeal-reduction history is COMPLETE on disk.
- APPEALS: BOR decision history 2010-2025 (120,697 rows; appellant + attorney
  names/firms — 270 firms in the ward slice); Assessor agent layer (42,070).
- Slices (all sha-pinned in dossier-2e/slices/REFERENCE-MANIFEST-2e.csv,
  sha 5feb9211...): sales 35,985; addresses 457,565; PTAX 19,765; historical
  recorder 6,980; tax-sale buyers 209; demolitions 2,010; crashes 46,739;
  TIF 5+18; census leg 460 rows/23 tracts.
- Measured 2e spend: ~$0.48 total (census .019 + donor .035 + context .052 +
  histval .053 + appeals .054 + dossier A .168 + B .096 + C .096).

## STANDING LAW / CONVENTIONS (do not relearn)

- Authoring/staging NEVER launches a seat; dispatch needs the principal's
  explicit order (2026-11-24).
- Orchestrator writes no code/artifacts — analysis and builds go to seats;
  orchestrator gates at disk (self-reports carry zero weight).
- No fuzzy matching, ever; one wrong attribution is defamatory. Facts-only
  grep list (charge-inline) applies to every deliverable; the editorial layer
  belongs to the principal.
- Profile seats (curator/docent/judge roles) run on the profile's own model
  via Nous (hermes -p <role>); cmd seats on GOAT ids live-verified per lane.
  Federated-catalog trap: verify every dataset host via /api/views before use.
- Socrata schema-presence verdicts come from /api/views metadata, never from
  $limit=1 sample rows (all-null columns vanish from samples).
- 2026 election figures UNOFFICIAL until proclamation (re-check
  cboeprod.blob.core.usgovcloudapi.net/prod/2026-11/Proc-2026-11-03.pdf).
- Census key at ~/.census_api_key (chmod 600, env var only, redaction grep at
  gates). Messaging = EDITORIAL ONLY (principal's layer).

## OPEN ITEMS AFTER THE LINE CLOSES

1. Principal editorial pass on the dossier + appendix (the "what it means"
   layer is his).
2. Target sheet (persuadability x mobilization x reachability x cost) —
   inputs now ALL on disk incl. ownership/reduction appendix.
3. Docent label proposals (L1-L5) — apply in render_map.py at next permitted
   render; verified/ promotion gap for stages 7/8b (L4); interactive HTML
   render verification (L3) — the three curatorship ratifications owed.
4. Curator's exhibition proposals ("Follow the Money" now fully stageable).
5. Pre-2022 history is captured (1999+); the historical recorder set covers
   2013-2015 only (source boundary, declared).
6. GitHub push at every stage close (origin: github.com/dk514506-jpg/
   ward44-precinct-model).

## RECOVERY (fresh session, pure file-read)

- cd /home/greenknight/ward44-model && git log --oneline | head -40
- Read dossier-2e/GATES-2e.md (all gate records), DISPATCH-2E-SEATD-v2.md
  (the primed line), the campaign todo list (D1-D10), and
  dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md (the contract).
- The line resumes at D1: launch per the pattern above, gate, proceed.
