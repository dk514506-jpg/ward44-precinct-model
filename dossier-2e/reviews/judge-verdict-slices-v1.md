I'll review this governance document adversarially. Let me start by reading it thoroughly.
Let me verify the document's claims against disk reality and probe some dataset specifics in parallel.
Disk reveals a key discrepancy (5,230 rows but 5,137 distinct pin10s). Now let me run read-only HTTP probes on the datasets to test executability.
Critical executability issues emerging. Let me verify HTTP statuses, metadata, crash lat/lon, and TIF datasets.
VERDICT: NOT-CONFORMANT — SLICE-C's donor source IDs are unresolvable and SLICE-A's documented query names a nonexistent column, so the primary objective cannot be met as written, and several acceptance items have no real falsifier.

FINDINGS:
1. BLOCKER — G2 SLICE-C / PRIMARY OBJECTIVE: `it54-y4c6`+`dwt7-rycp` return HTTP 404 "Cannot find view with id" on `datacatalog.cookcountyil.gov`, and Socrata catalog search returns 0 hits. Because the objective says donor captures "not sliced to the ward PIN universe fails this charge," the only permitted outcome (G2's declared EMPTY) guarantees self-failure.
2. BLOCKER — G2 SLICE-A: `$where pin10 IN (...)` returns `query.soql.no-such-column; No such column: pin10`; `wvhk-k5uv` has only `pin` (14-digit pin14). The seat must invent a `substring(pin,1,10) in (...)` form — violating "without guessing." (I verified a 500-value substring query works, HTTP 200.)
3. MAJOR — G4 SLICE-F/J: `6z8x-wfk4` and `7qie-z5gv` also 404/catalog 0; their "updated 2026-11-24" provenance claims are unverifiable, so two context slots can only be EMPTY.
4. MAJOR — G4 SLICE-E/G: `ydr8-5enu` and `85ca-t3if` expose `latitude`/`longitude`/`location`, not `lat`/`lon`; the documented `$where ... lat/lon` fails. Permits also carry `pin_list` (multi-PIN) and `ward`, unaddressed by the charge.
5. MAJOR — G4 bbox: SLICE-E/G/I say "within the ward bbox" but give no coordinates or path. The actual bounds live in `deliverables/S7c-census.md:38`; the seat must hunt, and DISPATCH's read rule ("you may READ tables/w44_parcels_stage8.csv") is ambiguous about other files.
6. MAJOR — G5 decennial: "P1/P3 ... total population and tenure" is factually wrong. 2010 SF1 uses `P001001`/`H003001` (P3 is race); 2020 PL has `P1_001N`/`P3_001N` (P3 is race) and no tenure — tenure exists only in `dec/dhc` as `H3_001N`. A seat taking "P3" literally silently captures race as tenure.
7. MAJOR — A4 + G1: the manifest schema has no field-list column, yet A4's falsifier is "a manifest field absent from the capture header, or a capture header field absent from the manifest." Untriggerable item — passable without comparing anything.
8. MAJOR — A8 + G1: no CONTEXT/scope column exists, so "labeled CONTEXT in the manifest" has no structural home, and "any context field or row outside slices/context/" has no field allow-list detector. Context columns could leak into donor CSVs or donor `query_template` entries without failing a check.
9. MAJOR — A2/A3 + MEASURED BASELINE: `w44_parcels_stage8.csv` has 5,230 rows but only 5,137 distinct pin10s (93 duplicate rows). "pin10 universe = 5,230 values ... deduplicated" is false; "all 5,230 pin10s" demands 93 nonexistent PINs. The hedges still leave acceptance keyed to a wrong constant.
10. MAJOR — A9 + D7: scope conflict (A9 "repo redaction grep" vs D7 "any file under slices/"); no pattern/escaping defined; `key=$CENSUS_API_KEY` in argv expands into command strings captured in the session ledger; and an unset key yields HTTP 200 "Missing Key" HTML. Gate can false-FAIL, false-PASS, and ingest non-data.
11. MAJOR — A9: "a tract count other than 23 (or the measured count you derive, with the difference reported)" makes the tract-count falsifier vacuous — any count passes if reported.
12. MAJOR — cost/turns: ~55 donor chunk queries + ~20 context + census vintages + 11 pre-lock probes, plus DISPATCH's "small appends," against `--max-turns 200`; `slices/seat-run.log` shows `SEAT_EXIT=143` (prior termination). SLICE-D's skip is not free — measuring size costs calls.
13. MINOR — D4/SLICE-D: `4f2q-h3b7` is "2013 through March 27, 2015," not the "2011-2015 sets."
14. MINOR — G5 output contract: "renter share (B25003)" is a count table (`B25003_003E`/`B25003_001E`) with no derivation or CSV column schema given.
15. MINOR — A2: "every capture's pin10 set is a subset" is unqualified; bbox-sliced context slices may hold out-of-universe PINs with no stated exemption.

POINTS OF IMPROVEMENT:
1. Put full base URLs per dataset (Cook vs Chicago domains) inline, not only for SLICE-A/B.
2. Embed the 23-tract list and bbox literals from S4/S7c so no external hunt is needed.
3. Add `scope` and `fields` columns to the manifest; then A4/A8 become checkable.
4. Specify a key preflight that reads the key inside a script (never argv/echo) and a fixed-string, slices-scoped grep.
5. State a deterministic fallback if a chunk query fails; empirically 500 values work here (~9.6 KB URL).

WHAT IS MISSING:
1. Resolvable IDs/hosts for SLICE-C, F, J.
2. The pin10-derivation rule for SLICE-A's `pin`.
3. Bbox coordinates and the 23 GEOIDs in the charge.
4. Manifest field/scope columns; a census CSV column schema.
5. An A2 exemption for geospatial context slices.
6. A valid-vs-key-missing HTTP discriminator for Census.

BASIS:
- Read the charge (190 lines), DISPATCH, `seat-run.log`, donor-v2 G3, S4-scout §2b, S7c-census.
- Disk: stage8 = 5,231 lines/5,230 rows/5,137 distinct pin10; 49 PINs duplicated (93 extra rows); TIF dates confirmed (jkpc 2026-09-29, v3a3 2026-11-17).
- HTTP probes: field lists for wvhk-k5uv, 3723-97qp, 4f2q-h3b7, 85ca-t3if, ydr8-5enu; `pin10` query error; 500-value `pin`/`substring` queries HTTP 200; 404s + catalog 0 for four Cook IDs; Census `variables.json` checks; Census key-missing HTML at HTTP 200; ACS B25064/B19013/B25003 present in 2014 and 2024.
