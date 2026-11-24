DISPATCH — CHARGE-2E-SLICES-CONTEXT-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-CONTEXT-v1.md

Read it FIRST with an absolute path read. It is the full spec: goals G1-G5,
acceptance A1-A5, non-goals, defect ledger, measured baseline.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/slices/context/ . Any read outside
  /home/greenknight/ward44-model is auto-rejected; you may READ
  tables/w44_parcels_stage8.csv but never write outside slices/context/.
- Never run git. Never clean up — files on disk are the deliverable.
- CONTEXT-ONLY: captured, hashed, censused. Never joined to donors, never
  analyzed, never characterized. Do not capture parcel sales/addresses/PTAX —
  those belong to a separate charge already run.
- CENSUS_API_KEY arrives as an environment variable. NEVER write it into any
  file, URL log, or report. If you catch yourself about to, stop and record
  the near-miss in the close report.
- SLICE-H (aldermanic menu) is an EXPECTED declared gap: <= 3 bounded attempts
  to locate a machine-readable file, then EMPTY with the trail. No guess-URLs.
- Write the manifest BEFORE captures; small appends; keep every capture on disk
  as you go; record ambiguities, never resolve silently.
- Close report path:
  /home/greenknight/ward44-model/dossier-2e/slices/context/close-report-context.md
