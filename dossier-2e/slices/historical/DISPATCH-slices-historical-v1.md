DISPATCH — CHARGE-2E-SLICES-HISTORICAL-v1 (OPTIONAL)

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-HISTORICAL-v1.md

Read it FIRST with an absolute path read. It is the full spec.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/slices/historical/ . Any read
  outside /home/greenknight/ward44-model is auto-rejected; you may READ
  tables/w44_parcels_stage8.csv but never write outside slices/historical/.
- Never run git. Never clean up — files on disk are the deliverable.
- G2 SIZE GATE COMES FIRST: measure county-wide count + PIN field, print both.
  An honest SKIP-BY-MEASUREMENT is a VALID close; an unmeasured skip is not.
- This is the 2013–March 2015 recorder set only. No donor joins, no analysis.
  Do not capture the donor-core slices (parcel sales/addresses/PTAX) or the
  context layers — separate charges.
- Manifest before captures; small appends; keep every chunk on disk as you go.
- Close report path:
  /home/greenknight/ward44-model/dossier-2e/slices/historical/close-report-historical.md
