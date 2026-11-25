# close-scout-C.md — CHARGE-ATTR-SCOUT-v1, seat SCOUT-C

status note: the seat cap-hit (15 turns) after writing
manifest-candidates-C.md in full; the close file was the only missing
deliverable. Authored as a LABELED ORCHESTRATOR RESCUE CLOSE (D5/D9/packaging
precedent) from the seat's own persisted manifest — no re-probing performed.

## Per-item status (from the seat's manifest, verified present)
- E9 ITEM VERDICT: PROBED (composite) — E9(a) IL SOS: SCOUT-BLOCKED (3 x
  HTTP 504 upstream timeout + 3 x web_search 502; the on-disk 403
  declaration cited, NOT re-confirmed — a 504 is not a measured 403);
  E9(b) OpenCorporates: PROBED (API key required; documented free-tier
  defaults 200 requests/month + 50/day; officers/controlling_entity/UBO
  schema capability established from the reference doc; per-record IL LLC
  officer coverage UNMEASURED — mirror rule, no entity query issued);
  E9(c) BACP proxy: PROBED (uupf-x98q verified on data.cityofchicago.org,
  HTTP 200; NO officer/manager/agent columns — metadata-measured; ~52,998
  rows per metadata cachedContents).
- E11 ITEM VERDICT: PROBED (composite) — Block Club Chicago PROBED (RSS 2.0,
  hourly, fresh); Sun-Times PROBED (Atom 1.0, fresh); Connect CRE PROBED
  (RSS 2.0, national feed); Crain's chicagobusiness.com SCOUT-BLOCKED
  (3 x 404 on canonical feed paths; search discovery unavailable — web_search
  502s). No Crain's feed URL established; recorded as a bounded blocker,
  not a negative finding.

## Gate-value notes for the manifest assembly
- E9(b) rate budget (200/month free) means OpenCorporates is a TARGETED
  lookup source, not a bulk capture source — sized for a short entity list,
  not the full LLC universe.
- E9(c) NO officer columns settles the registry-proxy question: BACP links
  individuals to entities at addresses, but cannot name LLC principals.

## AMBIGUITIES
- A-C1: E9(a)'s on-disk 403 declaration was cited but not re-measured (the
  seat's blocker was 504). Reading taken: keep IL SOS status DECLARED-GAP
  pending one re-probe from a different network path; do not overwrite the
  403 record with the 504 observation.
- A-C2: E9(c) cross-reference to Scout-A's E3 field work was unavailable at
  probe time; Scout-A's E3 manifest section appeared during the seat's
  write pass and is cited in the manifest header with sha. No contradiction:
  the seat measured absence-of-officer-columns from metadata, independent
  of Scout-A's field enumeration.
- A-C3: OpenCorporates `us_il` jurisdiction code is pattern-derived from
  the documented `us_<ISO 3166-2>` form, not separately verified.

## HANDOFF
- attribution/scout/manifest-candidates-C.md — sha256 2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d (159 lines;
  E9+E11 verdicts complete, none silent)
- close-scout-C.md — this file (rescue)
- Seat C line: COMPLETE pending orchestrator gate (gate runs after A+B exit).
