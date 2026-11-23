# BRIEF — W44 STAGE 1b DERIVATION (execute manifest verbatim)

Read /home/greenknight/ward44-model/manifests/stage-1b-manifest.md FIRST and
execute its Method section exactly. Inputs are pinned in verified/stage-1/ —
do not re-download anything; if a pinned file is missing, STOP and report.

## Outputs
- tables/crosswalk_legacy_to_2023.csv (the deliverable dataset)
- deliverables/S1b-census.md (method log, sanity-check results, sha256 of CSV)

## Discipline
- ~/miniconda/bin/python (geopandas 1.2.0, shapely, pandas available).
- Batch work; write-first: create S1b-census.md skeleton immediately, append
  sections as completed, close marker last. Max ~60 tool turns.
- Report every deviation from the manifest method explicitly in the census.
  Do not clean up scratch. No network access needed for this task — if you
  find yourself fetching anything, STOP and report instead.

Close: last line `S1B-OK`.
