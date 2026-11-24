DISPATCH — SCOUT-A (Socrata metadata probes; hy4-flash, cap 25)

YOUR ITEMS (from attribution/RETRIEVAL-SCOUT-TODO.md; cite its context, never
re-derive):
- E1 MAILING-ADDRESS SUPPLEMENT — dataset 3723-97qp (Assessor Parcel
  Addresses): /api/views/<id>.json on data.msg.galaxy or the host that serves
  it — FIRST establish the host, then the FULL field list. THE question:
  does it carry full mailing STREET ADDRESS fields (street/city/state/zip
  columns distinct from the *_name fields)? Name every address-like field.
  Also count(*) and the PIN key form.
- E2 LOBBYIST GIFTS — p9p7-vfqc: host verify, field list (expect
  employer/recipient/amount/date-type fields), count(*), any ward or
  committee filter path.
- E3 BUSINESS LICENSES — candidate id uupf-x98q (Chicago BACP licenses):
  VERIFY the id on the data.cityofchicago.org host; field list (legal
  entity, license-holder individual, address columns, license status);
  count(*); ward filter path. If the id is wrong on that host, use the
  catalog search RESTRICTED to data.cityofchicago.org (Socrata catalog
  search is federated across portals unless domain-filtered) and name the
  correct id.
- E4 ZONING DOCKETS — candidate datasets: Zoning Board of Appeals cases and
  zoning change requests; ids UNKNOWN — discover via domain-filtered catalog
  search on data.cityofchicago.org; verify each candidate on-host; field
  list (petitioner/applicant fields, PIN/address fields, status/outcome);
  count(*).
- E5 BUILDING PERMITS (full) — candidate permits dataset(s): discover
  on-host; field list MUST be checked for permittee/applicant/owner name
  columns (we hold the WRECKING/DEMOLITION slice only); count(*) and a
  size-gate estimate (county-wide row count).
Output: attribution/scout/manifest-candidates-A.md (per-item verdict
PROBED/BLOCKED/GAP + the measured facts) then attribution/scout/
close-scout-A.md (per-item status, AMBIGUITIES, HANDOFF: paths+shas+item
census). Incremental writes: append each item's verdict as it completes.
