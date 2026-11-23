# MICRO-FIX — f7 render: Southport rail station missing

The f7_faction_institutions.png render shows only 3 of the 4 in-ward rail stations
(Addison, Belmont, Wellington visible; Southport absent). The source table
tables/w44_transit_points.csv has 4 in_ward=True rail rows including Southport
(lat ~41.9408, lon ~-87.6647, near the SNA label area — likely a plotting/label
collision or an accidental filter).

## Scope (only this)
1. Inspect maps/render_f7.py for the rail plotting/labeling path; find why
   Southport is absent (filter, dedupe, or label overlap).
2. Fix minimally so ALL 4 in-ward rail stations render with legible labels
   (offset labels if they collide with institution labels).
3. Re-render f7_faction_institutions.png. No other changes to the map.
4. Verify with PIL + report station label count in deliverables/S-f7-census.md
   (append a "PASS-2" section: cause + fix + new sha256).
Close: append `F7-PASS2-OK` to the census. Max ~15 turns.
