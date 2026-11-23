# STAGE 2 RETRIEVAL MANIFEST (locked 2026-11-23)
# Sources verified by S2-scout (deliverables/S2-scout.md, gate PASS — orchestrator
# re-probed archive CSVs 241/57 + 210/56 line counts and ISBE 66 header, all reproduced).
# Seat downloads EXACTLY these items to raw/stage-2/. Off-manifest = report, never fetch.
# KEY DISCIPLINE: normalize all precinct keys to ward_precinct (44001-44021 current;
# 44001-44041 legacy via crosswalk). ISBE/BoE keys arrive as "Ward NN Precinct NN".
# 2019 = LEGACY, never joined to current keys except through the Stage 1b crosswalk.

E1  2023-02-28 ALDERMANIC W44  CSV  archive election 241 race 57
    https://chicago-elections-archive.us-east-1.linodeobjects.com/results/241/57.csv
    expect: 22 lines (21 W44 precincts + header); columns id,ward,precinct,registered,ballots,total,<candidates>
    NOTE: Lawson unopposed — total==ballots==Lawson votes; registered/ballots empty in sample rows, record as-is
E1p PROCLAMATION PDF (provenance for E1)
    https://app.chicagoelections.gov/documents/proclamations/Proc-2023-02-28.pdf

E2  2023-04-04 MAYORAL RUNOFF  CSV  archive election 242 race 11
    https://chicago-elections-archive.us-east-1.linodeobjects.com/results/242/11.csv
    expect: 1292 lines (1291 + header); archive label "4/3/23" is a display typo
E2p PROCLAMATION PDF
    https://app.chicagoelections.gov/documents/proclamations/Proc-2023-04-04.pdf

E3  2024-03-19 PRIMARY  CSV  ISBE election id 65, jurisdiction 105
    https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/65/65-105-CITY%20OF%20CHICAGO-COOK-2024GP.csv
    expect: 12-col schema; PrecinctName "Ward NN Precinct NN"; includes Registration
    NOTE: does NOT contain BCH or any referenda — offices only

E4  2024-11-05 GENERAL  CSV  ISBE election id 66, jurisdiction 105
    https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/66/66-105-CITY%20OF%20CHICAGO-COOK-2024GE.csv
    expect: same 12-col schema
E4p PROCLAMATION PDF
    https://cboeprod.blob.core.usgovcloudapi.net/prod/2024-11/Proc-2024-11-05.pdf

E5  2024-03-19 BRING CHICAGO HOME  PDF  official canvass (precinct tabulation)
    https://cboeprod.blob.core.usgovcloudapi.net/prod/2024-04/Proc-2024-03-19_0.pdf
    expect: ~30 pages, "Amending the Real Estate Transfer Tax", 1291/1291 precincts,
    Yes 169,492 (47.83%) / No 184,890 (52.17%) citywide
    Precinct-level machine extraction of this PDF is a Stage 2b task, NOT this seat.

E6  2019-02-26 ALDERMANIC W44 (LEGACY)  CSV  archive election 210 race 56
    https://chicago-elections-archive.us-east-1.linodeobjects.com/results/210/56.csv
    expect: 42 lines (41 legacy precincts + header)
E7  2019-02-26 MAYOR (LEGACY)  CSV  archive election 210 race 9
    https://chicago-elections-archive.us-east-1.linodeobjects.com/results/210/9.csv
    expect: precinct-level, legacy keys
E6p PROCLAMATION PDF
    https://app.chicagoelections.gov/documents/proclamations/Proc-2019-02-26.pdf

E8  2026-11-03 GENERAL — ALL CONTESTS  fixed-width text  (UNOFFICIAL as of 2026-11-23)
    https://results.chicagoelections.gov/results/DetailExport.txt
    expect: 73,931,339 bytes fixed-width; contains the five city/CPS advisory
    questions (ids 203-208 per scout mapping) + school board (121, 122-141)
    + turnout rows (registration/ballots per precinct), 1291 precincts
E8s SUMMARY (citywide check values, not precinct)
    https://results.chicagoelections.gov/results/SummaryExport.txt
    expect: 103,574 bytes
    NOTE: label every 2026 figure UNOFFICIAL until proclamation posts (gap declared by scout).

## Deferred / NOT in this manifest
- 2024 income-tax advisory: scout found NO such question on the 2024 Chicago ballot
  (canvass lists BCH + ward questions only). AWAITING PRINCIPAL RULING — item withdrawn
  from retrieval until resolved; do not substitute the 2026 surcharge advisory silently.
- 2026 official proclamation PDF: not yet posted (404s probed); re-check at Stage 3 gate.
- BCH machine-readable per-precinct CSV: none public; PDF extraction = Stage 2b.
- Cook County Clerk canvasses: explicitly suburban; do NOT use for W44.
- ISBE 2026 general: not posted; DetailExport.txt is the 2026 source.

## Acceptance (gate)
- raw/stage-2/ contains exactly E1,E1p,E2,E2p,E3,E4,E4p,E5,E6,E7,E6p,E8,E8s (13 files, named E*.csv/.pdf/.txt)
- deliverables/S2-census.md: per item URL, retrieval date, sha256, size, line/byte count
- spot-checkable: E1 22 lines; E6 42 lines; E8 byte size within 1% of 73,931,339
- gaps declared with trail; no estimation; 2026 marked UNOFFICIAL
