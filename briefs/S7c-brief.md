# BRIEF — W44 STAGE 7c (OSM transit overlay)

Read /home/greenknight/ward44-model/manifests/stage-7c-manifest.md FIRST and execute
exactly. Network access ALLOWED only to the two Overpass endpoints named there.

## Discipline
- ~/miniconda/bin/python; reuse maps/render_map.py base conventions for the render.
- Honor the backoff ladder; record every retry in the census. A 502 storm is a GAP,
  not a reason to hammer.
- deliverables/S7c-census.md write-first, `S7C-OK` last. Max ~40 turns. No cleanup.
