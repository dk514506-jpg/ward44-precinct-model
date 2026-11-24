VERDICT: CONFORMANT-WITH-CONDITIONS — all 12 v1 findings are substantively addressed in the v2 charge, but three unresolved plan↔charge/internal contradictions (manifest-lock ordering, G6 identity, staging note) must be corrected before dispatch.

RESOLUTION CHECK
1. RESOLVED — frontmatter `read_only_inputs` (L15–20) repoints stage-8 to `tables/w44_parcels_stage8.csv`; PLAN §1 L20–23 corrected. Disk: `verified/stage-8` absent, table present (5,231 lines).
2. UNRESOLVED (partial) — charge `stage: …/dossier-2e` (L13), RULING CONTEXT L101–102, NON-GOALS L168–170 fixed; but PLAN L5–7 still says "workspace: ~/ward44-dossier, own git," contradicting PLAN §5 L102–104 ("self-contained subtree… orchestrator commits").
3. RESOLVED — A7 L148–154 rewritten as provenance gate; bulk `tables/donor_census.csv` now allowed if sourced.
4. RESOLVED — G5 L80–88 mandatory RESOLUTIONS + tier-2 appendix; A3 L122–126, A6 L138–147.
5. RESOLVED — G0 L45–49 `source_manifest.csv`; A9 L158–161 gate.
6. RESOLVED — G2 L63–65 "This roster IS the canonical variant table"; A4 L127–132 orchestrator re-runs seat code.
7. RESOLVED — A1 L109–117 `census_basis=PRIMARY|FALLBACK`, fallback reconciles to chicagopolitics totals.
8. RESOLVED — G1 L53–59 enumerated token list, "No client-relationship inference."
9. RESOLVED — A6 L142–144 expanded stems + quoted-verbatim carve-out.
10. RESOLVED — A5 L133–137 403/bot-block → UNVERIFIED-RESOLUTION + curl transcript; D4 L184.
11. RESOLVED — A3 L123–125 (≥3 sources, ≥5 variants, date); G6 L89–93 defines `dossier-2e/close-report-2e.md` schema.
12. RESOLVED — `related_plan` L14 corrected.

NEW-DEFECTS SWEEP
- NEW-CONFLICT (G0 ordering): PLAN §3 L55–65 enumerates G1 SCOUT, G2 ROSTER, then G0 "MANIFEST LOCK (seat, first action)" — third, after filing-derived retrieval. Charge A9 requires the manifest "BEFORE any raw/ capture." A seat following PLAN §3 violates its own gate.
- NEW-CONFLICT (G6 identity): PLAN §3 L81–83 G6 = "TARGET-SHEET FEED (deferred)"; charge §SECONDARY GOALS L89–93 G6 = "CLOSE REPORT." The fix map's "G6: close-report-2e.md" refers to a plan goal that does not exist; the plan defines no close-report step, so A1/A8 artifacts may never be emitted.
- NEW-DEFECT (G0↔G3 circularity): charge G3 L68–70 lets "scout confirm the exact field names… BEFORE the manifest locks," but A9 forbids retrieval outside the manifest; field-name confirmation is itself a dataset query.
- NEW-DEFECT (A7 ambiguity): G1 L52 commits a census of *every* itemized donor under `tables/`, while A7's falsifier L154 rejects "bulk non-cited donor rows in any committed file." "Cited" is undefined (manifest source-ref vs. dossier-cited), so a correct run can be failed.
- NEW-CONFLICT (staging): PLAN L5–7 vs PLAN §5 L102–104, as in finding 2.
- MINOR numeric mismatch: charge L21 "42 data rows" (disk: 43 lines) vs PLAN §1 L24 "41 institutions."

Internal consistency otherwise holds: measured baseline (L191–194) matches disk (22/1,311/5,231 lines); no owner/applicant strings in R3/R5/R6/stage-8 (headers verified), supporting the NEW-retrieval G3 route; charge primary objective L39–41 agrees with PLAN §0.

BASIS
`reviews/judge-verdict-v1.md`; `reviews/v1-fix-map.md`; `PLAN-stage-2e-donor-dossier.md`; `CHARGE-2E-DONOR-DOSSIER-v2.md`; read-only disk checks of `verified/stage-5/`, `verified/stage-8` (absent), `tables/w44_{parcels_stage8,precinct_master,institutions}.csv`, headers of R3/R5/R6, line counts, and absence of `/home/greenknight/ward44-dossier`. v1 charge not re-reviewed.
