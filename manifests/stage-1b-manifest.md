# STAGE 1b MANIFEST — legacy→current precinct crosswalk derivation (locked 2026-11-23)

## Inputs (pinned, from verified/stage-1/)
- M3-precincts-2013-2022-LEGACY.zip  (sha 6059cfda3bd8…, legacy geography, 41 W44 precincts, key full_text)
- M1-precincts-2023-2024.zip         (sha 989f6930ae4f…, current geography, 21 W44 precincts, key ward_precinct)
- M5-census-blocks-2020.csv          (sha fe280065fec3…, block substrate w/ ward field)

## Method (seat executes as specified; deviations reported, never silent)
1. Unzip M1 and M3 into a scratch dir under /home/greenknight/ward44-model/raw/stage-1b-scratch/.
2. Load both with geopandas (~/miniconda/bin/python, geopandas 1.2.0 installed).
   Verify CRS identical (likely EPSG:4326); if not, reproject M3 to M1's CRS and record it.
3. Clip both to Ward 44 (filter ward==44 / full_text startswith '44').
4. Compute pairwise area-intersection weights between each legacy precinct and each
   current precinct (geographic area in an equal-area CRS, e.g. EPSG:32616 — reproject,
   compute, report). Keep pairs with weight > 0.001 (0.1% of legacy precinct area);
   report dropped mass total.
5. Normalize weights per legacy precinct (sum to 1.0 ± 0.001; report max deviation).
6. Sanity checks:
   a. every legacy precinct assigns ≥99% of its area;
   b. every current precinct receives ≥ some mass from ≥1 legacy precinct;
   c. block-level cross-check: using M5 blocks with ward field, confirm each legacy
      precinct's dominant new-precinct assignment is consistent with block counts
      (report agreement %, do not tune to it).
7. Output: /home/greenknight/ward44-model/tables/crosswalk_legacy_to_2023.csv
   columns: legacy_full_text, new_ward_precinct, overlap_area_m2, weight, rank

## Acceptance (gate)
- columns exactly as above; 41 legacy precincts each present with weights summing to ~1
- sanity outputs (a),(b),(c) printed in the census
- deliverable /home/greenknight/ward44-model/deliverables/S1b-census.md with method,
  deviations, and sha256 of the output CSV
- close marker: last line `S1B-OK`
