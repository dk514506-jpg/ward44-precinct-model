# BRIEF — W44 STAGE 2 SCOUT (READ-ONLY, DOWNLOADS NOTHING)

You are a discovery scout for precinct-level ELECTION RETURNS. Locate and
verify candidate sources; download no data files. Write only to
/home/greenknight/ward44-model/deliverables/S2-scout.md.

## Context you must honor
- Ward 44 = 21 precincts (keys 44001-44021) under the 2023-2024 geometry
  (6piy-vbxa); 41 legacy precincts (44001-44041) under 2013-2022 geometry.
  Chicago precinct-level results are keyed ward+precinct.
- We need PRECINCT-level returns for Ward 44 (and enough of the surrounding
  structure to validate). Report for each: exact URL/endpoint, file format,
  whether precinct-level for Chicago (not just ward or county totals),
  which elections it covers, and probe evidence ($limit=2 style probes only).

## Elections to scout (each separately)
1. Feb 28 2023 municipal general: 44th ward aldermanic (Lawson unopposed) + mayoral.
2. Apr 4 2023 mayoral runoff, precinct-level.
3. Mar 19 2024: presidential primary + Bring Chicago Home referendum + any
   income-tax advisory question on the ballot — precinct-level.
4. Nov 5 2024 general, precinct-level (Cook County Clerk).
5. Nov 3 2026 general: the five 2026 advisory/ballot measures named in
   manifests/ — precinct-level Yes/No. (Vacant-property charge; ICE-cost
   compensation; gunshot technology; millionaire surcharge to fund schools;
   IL millionaire surcharge advisory.)
6. 2019 municipal (Tunney races) — legacy geography; note file format.
7. Nov 2026 school board elections (if on the same ballot file, say so).

## Sources to probe (verify, don't assume)
- Cook County Clerk results database: cookcountyclerkil.gov/elections/...
  (look for the results export/CSV endpoints — find the actual query URLs)
- Chicago Board of Elections: chicagoelections.gov (note: HTML pages 403 to
  curl; static /sites/default/files/... paths and cboeprod.blob.core... work)
- Illinois State Board of Elections: elections.il.gov precinct results
- Cook County Treasurer referendum portal (precinct-level 2024 referendum maps)
- Chicago Data Portal election datasets (catalog API)

## Deliverable
Per election: CONFIRMED (exact working URL + format + probe evidence) or GAP
(full search trail). Also report: how precinct keys appear (format of ward and
precinct fields), and any turnout/registration files at precinct level you find
off-list (id + one line, do NOT fetch data).

Close: last line `S2-SCOUT-OK`. Max ~70 tool turns. No cleanup.
