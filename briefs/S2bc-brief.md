# BRIEF — W44 STAGE 2b/2c EXTRACTION SEATS

Two seats run from this template; each reads its own manifest FIRST:
- 2b: manifests/stage-2b-manifest.md  -> brief deliverable deliverables/S2b-census.md, close `S2B-OK`
- 2c: manifests/stage-2c-manifest.md  -> brief deliverable deliverables/S2c-census.md, close `S2C-OK`

## Common discipline
- Inputs are pinned in verified/stage-2/ — do NOT re-download. If missing, STOP.
- ~/miniconda/bin/python (pandas available; geopandas installed).
- Write-first: census skeleton immediately, append sections as completed,
  marker last. Cross-checks are mandatory; a mismatch is REPORTED, never tuned.
- 2c: stream E8 (74MB), never load fully into memory. Record the fixed-width
  layout spec in the census before trusting any parse.
- No network access needed; if fetching anything, STOP and report.
- Max ~60 tool turns (2b) / ~70 (2c). No cleanup.
