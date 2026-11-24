DISPATCH — SEAT C (NEWS & ASSEMBLY) under DISPATCH-2E-DONOR-DOSSIER-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
and the dispatch document at:
/home/greenknight/ward44-model/dossier-2e/DISPATCH-2E-DONOR-DOSSIER-v1.md

Read BOTH first via absolute paths. The charge is the contract (THE CHARGE
WINS). Your phase: SEAT C — G4 (news tie-in), G5 (dossier assembly), G6 (close
report). Seats A and B have completed; their artifacts are your inputs.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly/ .
  Never run git write operations. Never rm/delete. No cleanup. No cost figures.
- FIRST ACTION: verify shas of your inputs reproduce:
  - a-census/tables/donor_census.csv + donor_entity_roster.csv (shas in
    a-census/close-a.md HANDOFF block)
  - b-crossmatch/donor_property_hits.csv + donor_tier2_unverified.csv (shas in
    b-crossmatch/close-b.md HANDOFF block, updated after GAP-1 closure §14)
  Any mismatch = STOP and report NOT-DONE with the named blocker.
- INPUTS SUMMARY (from the gated phases):
  - Census: 1,032 rows (14 labeled ISBE-A1-Q4-2026; strict D-2 reading =
    933 rows / $802,166.67); per-period reconciliation $0.00.
  - Roster: 95 entities. Peak = CONFIRMED ("Peak Properties", $500).
    BJB Properties = the principal-ruled entity behind "JBJ" (see charge
    AMENDMENT RECORD) — BJB is a confirmed donor with ZERO in-ward hits;
    its RESOLUTIONS paragraph states that with the search basis.
  - Hits: 137 exact-match rows, 5 entities (DLG Management 79, Peak
    Properties 41, GB Property Management 12, Jennifer Koehler 3,
    John Borovicka 2), plus SLICE-J tax-sale hits labeled TAX-SALE LIEN
    PURCHASE if present among them, plus historical activity context rows
    (b-crossmatch/matched_pin_history_context.csv) for matched PINs.
  - Tier-2: 46 near-miss rows — appendix only, labeled UNVERIFIED.
- G4 NEWS TIE-IN: for each of the 5 hit entities (and BJB if coverage exists),
  targeted web search for named developments; each tie carries URL +
  publication date + verbatim supporting sentence; 403/bot-block ->
  UNVERIFIED-RESOLUTION -> tier-2. No paraphrase from memory. Output:
  c-assembly/donor_news_ties.csv then promote at close.
- G5 DOSSIER ASSEMBLY: deliverables/donor-development-dossier.md (write it in
  your workspace, orchestrator promotes):
  - Top banner: FACTS ONLY — EDITORIAL LAYER BELONGS TO THE PRINCIPAL.
  - One section per confirmed entity, WITHOUT EXCEPTION (all 5): donations
    (amount/date/source), in-ward property (PIN/precinct/dates/amounts, with
    TAX-SALE LIEN PURCHASE and HISTORICAL ACTIVITY rows labeled by
    provenance), news ties.
  - RESOLUTIONS section: Peak (confirmed) and BJB Properties (principal-ruled
    entity behind "JBJ"; confirmed donor, zero in-ward hits in the captured
    slices, with the basis stated) + every ABSENT-DECLARED roster entity.
  - UNVERIFIED TIER-2 appendix: all 46 rows, one line each, labeled UNVERIFIED.
  - Precinct geography on every property row.
- G6 CLOSE REPORT: dossier-2e/close-report-2e.md schema per the charge:
  per-goal DONE/NOT-DONE for ALL THREE seats (A and B statuses consolidated
  from their close files, not re-derived), per-period reconciliation table
  (from A), declared gaps (SOS unreachable, GAP-1 closure note, permit-name
  surface absent), ambiguities consolidated, no cost figures.
- Facts-only: the charge's grep list applies to every deliverable (zero hits;
  quoted news sentences are the only exempt text). Record ambiguities under
  AMBIGUITIES in your close file; never resolve silently.
- Write files in small appends; keep deliverables on disk as you go.
