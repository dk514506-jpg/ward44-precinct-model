# BRIEF — W44 STAGE 7 FOLD (execute manifest verbatim)

Read /home/greenknight/ward44-model/manifests/stage-7-manifest.md FIRST.
This is the assembly stage: every input is pinned and gate-verified; your job is
joins, apportionment, aggregation, and map rendering — exactly as specified.

## Discipline
- ~/miniconda/bin/python (pandas, geopandas 1.2.0, matplotlib available).
- Write-first: create deliverables/S7-fold-census.md skeleton immediately;
  append per-output sections; `S7-OK` last line.
- Batch work; verify file growth after each append; max ~120 tool turns
  (this is the largest brief in the campaign — budget accordingly, batch aggressively).
- Every join reports matched/unmatched counts. Unmatched is a FINDING, never a fix.
- Maps: matplotlib Agg backend, no display. Verify each PNG with PIL (open + size).
- No network access needed. No editorial content. No cleanup.

Close: `S7-OK`.
