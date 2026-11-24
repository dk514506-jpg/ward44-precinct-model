DISPATCH — CHARGE-2E-SLICES-CENSUS-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-CENSUS-v1.md

Read it FIRST with an absolute path read. It is the full spec.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/slices/census/ . Any read outside
  /home/greenknight/ward44-model is auto-rejected; you may READ
  tables/acs_2024_blockgroups.csv (to derive the 23 tract GEOIDs) but never
  write outside slices/census/.
- CENSUS_API_KEY arrives as an environment variable. Read it INSIDE a script.
  NEVER on a command line, never echoed, never in a URL written to a file or
  log. If you catch yourself about to, stop and log the near-miss in the close
  report. A 200-but-HTML "Missing Key" response = unset key: STOP, report,
  write no data rows.
- Never run git. Never clean up — files on disk are the deliverable.
- "P3" is RACE in both decennial vintages — never captured as tenure.
- Manifest before API calls; small appends; every response artifact on disk.
- 23 distinct tract GEOIDs or STOP-and-report — never hand-tune the tract list.
- No Socrata captures here (other charges own those). No donor work.
- Close report path:
  /home/greenknight/ward44-model/dossier-2e/slices/census/close-report-census.md
