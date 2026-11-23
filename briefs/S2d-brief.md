# BRIEF — W44 STAGE 2d (BCH precinct POST retrieval)

Read /home/greenknight/ward44-model/manifests/stage-2d-manifest.md FIRST and execute.
You are the only seat in this run. curl-based HTTP only; record every request recipe.

## Outputs
- tables/bch_2024_w44_post.csv
- deliverables/S2d-census.md (write-first skeleton, append, `S2D-OK` last)

## Discipline
- Do not re-download any verified/stage-* artifact. Network use is ALLOWED here
  (the manifest requires live POST probes) — but only to the hosts the manifest names.
- Record the exact working recipe (URL, method, headers, field encoding) — it is a
  deliverable, not a footnote.
- Max ~60 tool turns. No cleanup. Mismatches reported, never tuned.
