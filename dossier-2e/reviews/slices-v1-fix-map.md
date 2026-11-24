# Judge verdict consolidation — slice charge (combined v1 review, 2026-11-24)
Judge: tencent/hy4-flash. Verdict NOT-CONFORMANT, 15 findings. The reviewed
document (CHARGE-2E-PARCEL-SLICES-v1, combined) was superseded by the principal-
directed SPLIT before the verdict landed; every finding was machine-verified by
the orchestrator and folded into the successor charges below. The judge's own
HTTP/disk probes were reused as pre-computed inputs where valid.

| # | Sev | Verification | Disposition |
|---|-----|--------------|-------------|
| 1 | BLOCKER | CONFIRMED (it54-y4c6/dwt7-rycp 404 on cook domain) | FIXED in SLICES-DONOR: SLICE-C host corrected to illinois-edp.data.socrata.com; full field list probed and embedded (line_1_primary_pin dashed, step_4 names, line_11 consideration) |
| 2 | BLOCKER | CONFIRMED (wvhk-k5uv has pin14 only; 500-value substring query 200) | FIXED: SLICE-A query form substring(pin,1,10) IN (...) written verbatim; pin10 derivation rule stated; chunk-failure fallback (retry at 250) added |
| 3 | MAJOR | CONFIRMED (6z8x-wfk4/7qie-z5gv 404; federated-catalog artifact) | FIXED: SLICE-F = pre-measured declared gap (no Cook-domain eviction data); SLICE-J replaced by 55ju-2fs9 Treasurer Annual Tax Sale (verified on-domain, buyer_name) |
| 4 | MAJOR | CONFIRMED (latitude/longitude/location columns) | FIXED in SLICE-E/G: exact field names embedded; pin_list captured verbatim, never parsed |
| 5 | MAJOR | CONFIRMED (bbox lives in S7c; DISPATCH read rule ambiguous) | FIXED: bbox literal 41.92,-87.67→41.97,-87.63 embedded in the charge |
| 6 | MAJOR | CONFIRMED (P3 = race, not tenure; 2020 tenure in DHC) | FIXED: G3 census variables rewritten (P001001/P1_001N; SF1 H004; DHC H3) with the never-capture-race-as-tenure rule |
| 7 | MAJOR | CONFIRMED (manifest lacked fields column) | FIXED: manifest schema gains fields + scope columns; A4 now checkable |
| 8 | MAJOR | CONFIRMED (no CONTEXT label column) | FIXED: scope=CONTEXT column + A3 falsifier extended to query_templates naming donor datasets |
| 9 | MAJOR | CONFIRMED (5,137 distinct pin10; 93 dup rows/49 dup PINs) | FIXED: donor baseline corrected to 5,137 distinct; A2/A3 key to it |
| 10 | MAJOR | CONFIRMED (grep scope conflict; argv exposure; 200-HTML unset-key trap) | FIXED: key read inside script, never argv; fixed-string grep scoped to slices/context/; 200-HTML = FAIL |
| 11 | MAJOR | CONFIRMED (vacuous tract falsifier) | FIXED: != 23 is a hard FAIL with STOP-and-report, no pass-with-report |
| 12 | MAJOR | MOOT/SPLIT (principal split the combined charge before the verdict; 2 x 120-turn charges) | SPLIT ALREADY DONE; SLICE-D further-split decision pending with principal |
| 13 | MINOR | CONFIRMED (2013–Mar 2015, not 2011–2015) | FIXED in D4 |
| 14 | MINOR | CONFIRMED (B25003 is counts) | FIXED: long-format CSV schema + derived renter-share column labeled derived |
| 15 | MINOR | CONFIRMED | FIXED: D10 geospatial exemption — pin-subset falsifier applies only to PIN-sliced captures |

Also recorded: the federated-catalog trap that produced the wrong dataset ids
(Socrata catalog v1 searches across ALL portals unless domain-filtered) —
standing lesson for every future source verification in this campaign.
