DISPATCH — CHARGE-2E-SLICES-CONTEXT-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-CONTEXT-v1.md

Read it FIRST with an absolute path read. It is the full spec.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/slices/context/ . Any read outside
  /home/greenknight/ward44-model is auto-rejected; you may READ
  tables/w44_parcels_stage8.csv but never write outside slices/context/.
- Never run git. Never clean up — files on disk are the deliverable.
- CONTEXT-ONLY: captured, hashed, censused. Never joined to donors, never
  analyzed, never characterized.
- SLICE-F (evictions) and possibly SLICE-H (aldermanic menu) are EXPECTED
  declared gaps — do not probe them beyond what the charge says.
- NO Census API calls: no key is provided to this seat; the census leg lives in
  a separate charge.
- Do not capture parcel sales/addresses/PTAX or the historical recorder set —
  separate charges.
- Field names for SLICE-E (latitude/longitude, pin_list) and SLICE-G are
  pre-verified in the charge; do not re-derive them.
- Manifest before captures; small appends; keep every capture on disk as you
  go; record ambiguities, never resolve silently.
- Close report path:
  /home/greenknight/ward44-model/dossier-2e/slices/context/close-report-context.md
