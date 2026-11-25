CONTINUATION BRIEF — CHARGE-ATTR-TARGETED-CLARK-v1, Lane 3 only

CONTEXT: the original seat (targeted-clark-v1) completed Lane 1 (CRS) —
all raw captures are at attribution/analysis/targeted-clark/ and are FROZEN:
do not redo, re-fetch, or move them. Lane 2 (OpenCorporates) is pre-set
OPENCORP-NO-KEY by the principal (no token exists) — do nothing for it.
YOUR SCOPE IS LANE 3 ONLY, exactly as specified in the charge
(attribution/CHARGE-ATTR-TARGETED-CLARK-v1.md — read its LANE 3 section):
- 3a ZBA MINUTES: capture the Chicago ZBA minutes PDFs for cases 463-19-Z
  (Sept 2019) and 239-21-S / 240-21-Z (June 2021) from
  chicago.gov/content/depts/zlup/Administrative_Reviews_and_Approvals
  (ZBA_<Month>_<Year>_Minutes.pdf naming pattern); extract verbatim every
  line naming the applicant/owner/agent/attorney for the Clark Apartments
  cases. Save as zba-sep2019-minutes.pdf / zba-jun2021-minutes.pdf plus
  extracted .txt.
- 3b LEGISTAR/eLMS: bounded check (3 attempts max) via the City Clerk eLMS
  Legislation API for legislation naming Clark Apartments; save raw
  responses.
- 3c PERMIT CONTACTS: Socrata ydr8-5enu @ data.cityofchicago.org, the two
  mechanical queries printed in the charge (15-slot contact-name search for
  CLARK APARTMENTS; ward=44 + street_number IN (3833,3839,3841) +
  street_name='CLARK ST'). Capture permit_, permit_type, issue_date,
  work_description, and every contact_N_type/contact_N_name +
  city/zip for N=1..15. Save as permits-contacts.csv and
  permits-parcels.csv with a query_census.txt recording each URL verbatim
  and row counts.

RULES (verbatim from the charge): facts only; agent/attorney names are
PRINCIPAL LEADS labeled ZBA-AGENT or PERMIT-INDIVIDUAL-CONTACT — never
conclusions; every claim cites a retained raw file; checkpoint cadence —
append your section of entity-resolution-clark.md after each sub-lane
(EDIT ONLY the LANE 3 sections of that file; Lanes 1-2 belong to the
orchestrator's rescue close and must be left untouched); close marker
"LANE-3 CONTINUATION COMPLETE" appended as the file's last line (the prior
marker line moves above yours). 15-turn budget.
