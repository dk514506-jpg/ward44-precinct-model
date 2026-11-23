# BRIEF — W44 STAGE 1 RETRIEVAL (execute manifest verbatim)

You are a retrieval seat. Download EXACTLY the items in
/home/greenknight/ward44-model/manifests/stage-1-manifest.md (read it FIRST),
nothing more. Off-manifest resources: report the id + one line, never fetch.

## Workspace / outputs
- Downloads to /home/greenknight/ward44-model/raw/stage-1/ with names
  M1-precincts-2023-2024.zip, M2-precincts-2025.zip, M3-precincts-2013-2022-LEGACY.zip,
  M4-ward44-boundary.geojson, M5-census-blocks-2020.csv, M6-change-notice.json
- Deliverable: /home/greenknight/ward44-model/deliverables/S1-census.md

## Method
- curl -L for each item. For M5 (large CSV), use $limit/$offset paging in
  10000-row chunks and concatenate; report the final row count.
- After each download: sha256sum, file size, and for shapefile zips run
  `unzip -l` and (if ogrinfo exists on PATH) `ogrinfo -so` for feature count;
  else count features by unzipping and grepping the .dbf via
  ~/miniconda/bin/python (pandas + geopandas available — verify with a quick
  `import geopandas` before relying on it; if geopandas is missing, report
  that and use unzip -l + pyshp-free counting via the CSV tabular endpoint
  for counts: e.g. resource/6piy-vbxa.json?$select=count(*)&$where=ward='44').
- Batch shell work; keep under ~60 tool turns. No exploration beyond the
  manifest. Do not clean up.

## Deliverable format
Per item M1-M6: source URL, retrieval date, local filename, sha256, size,
feature/row count measured, and any anomaly. Then a manifest-conformance
section: exact list of files downloaded vs manifest. Gaps declared with trail.

Close: last line `S1-OK`.
