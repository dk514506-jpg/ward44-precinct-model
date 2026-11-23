# BRIEF — W44 STAGE 5 RETRIEVAL (execute manifest verbatim)

Read /home/greenknight/ward44-model/manifests/stage-5-manifest.md FIRST.
Download EXACTLY items R1-R7 into /home/greenknight/ward44-model/raw/stage-5/.

## Method
- Socrata CSV endpoints with $select (trim columns per manifest), $where filters,
  $limit/$offset paging at 50000 rows/page for R1/R2. Record page counts.
- Use the scout's confirmed resource ids from deliverables/S5-scout.md where the
  manifest says "per scout" (R1 311 id).
- After each: sha256, size, row count. R2 must equal 7684; R5 must equal 18003 —
  if either differs, report the measured value and STOP (do not "fix" by re-filtering
  differently than the manifest states).
- Deliverable: deliverables/S5-census.md, write-first skeleton, append per item,
  `S5-OK` last. Max ~60 turns. No cleanup. No off-manifest fetching.
