DISPATCH — CHARGE-2E-SLICES-DONOR-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-DONOR-v1.md

Read it FIRST with an absolute path read. It is the full spec: goals G1-G4,
acceptance A1-A6, non-goals, defect ledger, measured baseline.

Hard operating rules:
- Your ONLY writable workspace is /home/greenknight/ward44-model/dossier-2e/slices/ .
  Any read outside /home/greenknight/ward44-model is auto-rejected; you may READ
  tables/w44_parcels_stage8.csv (the PIN universe) but never write outside slices/.
- Never run git. Never clean up — files on disk are the deliverable.
- The pin10 universe is pre-measured in the charge; re-derive it once from the
  table, print the count, and do not tune to match if it differs.
- Socrata field names for SLICE-A/B are pre-verified in the charge; do not
  re-derive them. SLICE-C's PIN field name is genuinely unknown — that is what
  the one PRE-LOCK-PROBE is for.
- Do NOT capture the context layers (demolitions, evictions, crashes, TIF,
  delinquent taxes, census) — they belong to a separate charge. Do not write
  into slices/context/.
- Batch captures; write the manifest BEFORE captures; write files in small
  appends; keep every capture chunk on disk as you go.
- Record ambiguities in the close report; never resolve silently. If a dataset
  cannot be sliced by PIN, declare EMPTY with the named blocker.
- Close report path: /home/greenknight/ward44-model/dossier-2e/slices/close-report-slices.md
