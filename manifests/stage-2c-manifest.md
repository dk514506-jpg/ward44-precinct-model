# STAGE 2c MANIFEST — 2026 ENR DetailExport fixed-width extraction (locked 2026-11-23)

## Input (pinned)
- E8-2026-detail-export.txt (verified/stage-2/, sha 0b438662db06ca6cfed17ebd7e31fd864771b3f0b385b7c6adcc4420d32b49af)
  73,931,339 bytes fixed-width. E8s summary (5289c87a15182b1601120d6ddf2a185aa9d8740e6d216eb3142819301a548bbc)
  for cross-checks. ALL OUTPUT UNOFFICIAL (proclamation not posted).

## Method
1. Determine column layout from head bytes + row-length regularity (record the
   layout spec in the census: field start/width per column). Stream the file;
   do NOT load whole file into memory.
2. Extract for these contest ids (scout mapping, from /elections/results/42 form):
   203 Cook County Millionaire Amendment for Property Tax Relief
   204 Restart Chicago Gunshot Detection
   205 Permanent Chicago Festival Space (off-brief but same file — extract, marked off-brief)
   206 Chicago Cost Recovery from Midway Blitz (ICE-cost compensation)
   207 ADVISORY QUESTION REGARDING MILLIONAIRES SURCHARGE
   208 ADVISORY QUESTION REGARDING CHICAGO LAND OWNERS (vacant-property charge)
   121 President, Board of Education
   122-141 Member, Board of Education subdistricts
   Plus turnout rows (registration/ballots per precinct).
3. CROSS-CHECK each question: per-precinct Yes+No summed citywide must equal the
   E8s SummaryExport citywide total for that contest; report any mismatch verbatim.
4. Outputs (tables/):
   - referenda_2026_precincts.csv: contest_id,contest_label,ward,precinct,ward_precinct,option,votes (+ per-question wide table)
   - schoolboard_2026_precincts.csv: contest_id,contest_label,ward,precinct,ward_precinct,candidate,party,votes
   - turnout_2026_precincts.csv: ward,precinct,ward_precinct,registered,ballots
   All wide referenda columns labeled: yes_<id>, no_<id>.
5. Precinct key: parse "Ward NN Precinct NN" -> ward_precinct = ward*1000+pct (5-digit).

## Acceptance
- 1291 precincts per Yes/No question (2582 rows / question at source)
- cross-checks vs E8s pass or reported verbatim
- census lists layout spec, row counts per output, sha256 of each CSV
- every output file header carries "# UNOFFICIAL until proclamation" comment line
- close marker: last line `S2C-OK`
