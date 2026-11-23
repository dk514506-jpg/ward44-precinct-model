# BRIEF — F7 FACTION x INSTITUTIONS OVERLAY MAP (with transit)

## Objective
Produce maps/f7_faction_institutions.png: Ward 44 precincts colored by the six
Layer C factions (A-F), with institution coverage outlines labeled, and the
transit overlay (bus stops + 4 labeled rail stations) on top.

## Step 1 — Export faction assignments to data (currently prose)
- Source: deliverables/layer-C-strawman.md §1.2 table (verbatim faction member lists).
- Write tables/w44_factions.csv: ward_precinct, faction_id (A-F), faction_label.
- 21 rows, each precinct exactly once. VERIFY: the exported precinct sets match
  the strawman §1.2 table exactly (diff-check; any mismatch = STOP and report).

## Step 2 — Render
- Faction color: six distinct, colorblind-safe colors; legend maps color ->
  faction_id + label (e.g. "B — East Lakeview dense-renter core").
- Institution outlines: from tables/w44_institutions.csv, draw the LIVE residential
  associations only (ELVN, SELVN, CLVN, SNA, WLVN; exclude dissolved G-status rows
  and zero-overlap rows like Hamlin Park/SLN but LIST them in the census as excluded)
  as labeled boundary lines/arrows in a distinct stroke style. Label with short
  names (ELVN, SELVN, CLVN, SNA, WLVN) placed at their centroid; add a note in the
  legend that boundaries are street-grid ESTIMATES from verbatim descriptions.
- Chambers: include Northalsted + Lakeview East + Lakeview Roscoe Village as point
  markers (star) at their commercial-corridor locations (from institution rows),
  different marker class from rail stations.
- Transit: bus stops (small dots) + 4 labeled rail stations (distinct marker),
  exactly the f5f convention.
- ward_precinct labels on precincts for readability.
- Title: "Ward 44 — Layer C factions x institution coverage"; footnote STRAWMAN
  faction labels are analytical, ESTIMATE mapping method, UNOFFICIAL 2026 data.

## Acceptance
- tables/w44_factions.csv verified against strawman (exact match)
- render PIL-verified; all six factions present in legend; >=4 institution outlines
  drawn; transit overlay present
- deliverables/S-f7-census.md: method, verification, sha256s. Close `F7-OK`.
- Max ~45 turns. No cleanup. ~/miniconda/bin/python.
