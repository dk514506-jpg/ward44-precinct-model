VERDICT:
- CHARGE-2E-HISTVAL-v1 — CONFORMANT-WITH-CONDITIONS. The real source (uzyt-m557, live-probed at 1999–2026 with mailed/certified/board fields) is discoverable and the census/falsifier design is sound, but the year-field probe, manifest filename, and source framing need tightening before dispatch.
- CHARGE-2E-APPEALS-SCOUT-v1 — NOT-CONFORMANT. Its prescribed $limit=1 schema probe can silently declare the practitioner layer absent (Socrata omits null columnVERDICT:
- **CHARGE-2E-HISTVAL-v1 — CONFORMANT-WITH-CONDITIONS.** The real source (uzyt-m557, live-probed at 1999–2026 with mailed/certified/board fields) is discoverable and the census/falsifier design is sound, but the year-field probe, manifest filename, and source framing need tightening before dispatch.
- **CHARGE-2E-APPEALS-SCOUT-v1 — NOT-CONFORMANT.** Its prescribed `$limit=1` schema probe can silently declare the practitioner layer absent (Socrata omits null columns), and A2 checks a manifest no goal ever creates.

FINDINGS:
1. **BLOCKER — APPEALS G0/G1/A2.** Live probe: a `$limit=1` row of y282-6ig3 returned no `agent_name`/`agent_code` keys (null on row 1); 7pny-nedm returned no `PIN10`/`PIN_dash`/`Attorney_*` keys — though `/api/views` lists them and aggregates show 1,601,772 `agent_name` rows / 5,907,146 `Attorney_LastName` rows. G0 says "probe with `$limit=1` schema reads," G1 wants "schema (full column list)" and "practitioner fields present (Y/N with field names)"; a seat obeying that literally records "N" and loses the charge's central deliverable. Full columns must come from `/api/views/<id>.json` (already mandated for host verification), not the sample row.
2. **MAJOR — APPEALS A2 vs G0–G4.** A2 requires practitioner fields "named in the manifest's fields column," but no goal creates a manifest, no filename, no manifest-lock step (contrast HISTVAL G1). Gate has no artifact to sha-check.
3. **MAJOR — APPEALS courtesy line / concurrency.** The ≥2s rule appears only in APPEALS; HISTVAL has none, and a per-seat delay does not coordinate two concurrent ~11-chunk captures on the same host. No shared rate budget or staggered catalog searches.
4. **MAJOR — HISTVAL G0/D3.** Live probe: "Assessor - Parcel Universe (Historical)" = nj4t-kc8j carries pin/pin10/year/class/geography only — NO assessed-value columns. D3's "may carry assessed values only for certain years" is factually wrong; `stage-5-manifest.md` names the actual source (uzyt-m557). Over-weighting a dead candidate under a 100-turn cap wastes budget.
5. **MAJOR — HISTVAL G0 year-coverage probe.** "min/max year via a bounded aggregate query" never names the field: metadata labels it `tax_year` but the live resource column is `year`; `min(tax_year)` returned "no such column." Probe fails or is skipped unless the seat discovers `year`.
6. **MINOR — HISTVAL G1/A1.** Manifest columns specified, filename not; A1 checks "sha in the manifest" with no path to locate it.
7. **MINOR — HISTVAL A4.** "Universe exactly once per captured year" can be misread as requiring all 5,137 PINs in every year's output; source can legitimately omit PIN-years. Distinguish chunk input set from rows present.
8. **MINOR — APPEALS A1.** No falsifier for skipping a named G0 family (notably Board of Review 7pny-nedm, the only rich practitioner source). Probing one dataset passes vacuously.

POINTS OF IMPROVEMENT:
1. Name uzyt-m557 with field `year`, 14-char pin → first-10 rule, `$where year<2022 AND pin10 IN (chunk)`; its single multi-year table makes per-year datasets the unlikely case.
2. Add a manifest-locked `source_manifest_appeals.csv` goal before capture.
3. Put one shared ≥2s catalog/endpoint delay in both charges, with an orchestrator-side budget.
4. Require evidence rows for every named candidate family in the verdict table.
5. State that Attorney_FirstName/LastName/FirmName/Code, Appellant, agent_name/code are captured as separate filed fields — never merged or parsed.
6. Give the orchestrator expected artifact names and sha-reproduction commands.

WHAT IS MISSING:
1. HISTVAL capture-file and manifest filenames.
2. APPEALS manifest artifact, lock step, A2 linkage.
3. Cross-seat courtesy-delay convention.
4. HISTVAL note that uzyt-m557 pin is plain 14-char, not the dashed-18 form in G2.
5. APPEALS rule that practitioner verdicts come from `/api/views` metadata, with an explicit field checklist.
6. Gate-check recipes (paths + sha commands) for both workspaces.

BASIS:
Read both charges, GATES-2e.md, PLAN-seatD-ownership.md, `manifests/stage-5-manifest.md`, judge prompt. Disk: h-histval/i-appeals empty; parcels CSV = 5,230 rows / 5,137 distinct pin10 / 93 dup rows / 49 dup PINs; R6 = 2022–2026 only. Read-only HTTP: catalog v1 domain-filtered searches; `/api/views` for uzyt-m557, nj4t-kc8j, y282-6ig3, 7pny-nedm; resource `$limit=1`; uzyt-m557 year group-by 1999–2026; it54-y4c6/7qie-z5gv/6z8x-wfk4 all HTTP 404 on Cook County host; practitioner fill counts via `count()` aggregates.
