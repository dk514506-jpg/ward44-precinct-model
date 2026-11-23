# BRIEF — W44 STAGE 8 PROTOTYPE (execute manifest verbatim)

Read /home/greenknight/ward44-model/manifests/stage-8-manifest.md FIRST.

## Discipline
- ~/miniconda/bin/python (pandas, geopandas, matplotlib, folium 1.0.0 installed).
- Fetch once (P1-P7), spatial-clip to M4, save raws under raw/stage-8/, then render.
- Statics: maps/p8_<precinct>_static.png (x4). Interactive: maps/prototype_interactive.html.
- Assessed-value encodings: render BOTH the class-fill and a value treatment in the
  prototype round (per manifest) so the principal can pick.
- Parcel popups: PIN10, property class, assessed value, condo unit count if applicable.
- Vintage footnotes on every map: parcels 2021, parks 2016, UNOFFICIAL 2026 n/a here.
- No polling overlay (ruled out 2026-11-23).
- Census write-first, `S8-OK` last. Max ~90 turns. No cleanup. Batch aggressively.
