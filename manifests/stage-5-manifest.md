# STAGE 5 RETRIEVAL MANIFEST (locked 2026-11-23)
# Sources verified by S5-scout (gate PASS: orchestrator reproduced 18,003 parcel count
# and 7,684 24-month crime count exactly). Seat downloads EXACTLY these items to
# raw/stage-5/. Off-manifest = report, never fetch.

R1  311 Service Requests, 24 months, ward 44   CSV   311 resource per scout (6mkv or scout id)
    endpoint + $where + paging per scout evidence; expect thousands of rows
    keep columns: created_date, ward, lat/lon or community area, service_request_type
R2  Crimes, 24 months, ward 44   CSV   ijzp-q8t2
    $where=ward=44 AND date>'2024-11-23'; expect 7684 rows (gate-verified)
    keep: date, ward, primary_type, description, lat/lon, community_area
R3  Building permits, 24 months, ward 44   CSV   ydr8-5enu
    expect ~1310 rows; keep: issue date, permit type, ward, lat/lon
R4  Bike routes (geometry)   GeoJSON   hvv9-38ut   (ward filter n/a; within_box ward-44 bbox)
R5  Assessor parcel universe, ward 44   CSV   pabr-t5kh
    $where=ward_num='44'; expect 18003 rows (gate-verified)
    keep: pin, property_class, assessed value cols, township (Lake View=73), year cols
R6  Assessor assessed values, township 73 recent years   CSV   uzyt-m557
    filter per scout; Lake View only
R7  Affordable rental housing, CA 6   CSV   s6ha-ppgi   ($where=community_area='6')

## Acceptance
- raw/stage-5/ has exactly R1-R7 (named R*.csv / R4.geojson)
- deliverables/S5-census.md: URL, date, sha256, size, row count per item; row counts
  for R2/R5 must match the gate-verified values (7684 / 18003) or discrepancy reported
- deliverable columns trimmed as specified (don't pull 40-column wide raw dumps where
  a $select keeps it lean — bandwidth is cost)
- gaps declared; no estimation. Close: last line `S5-OK`.
