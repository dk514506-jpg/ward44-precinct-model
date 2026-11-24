You are an independent QA judge reviewing TWO newly authored governance charges
before dispatch. You are NOT the author; review adversarially.

Documents to read (absolute paths):
1. /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-HISTORICAL-v1.md
2. /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-CENSUS-v1.md

Context: these are two of FOUR sibling slice charges (the other two — donor-core
and context — were already judge-reviewed in a prior round; their 15 findings
are folded in; you may read reviews/slices-v1-fix-map.md for what was already
fixed, but do NOT re-review those two charges). The historical charge captures
an optional 2013–Mar-2015 recorder dataset with a measured-size skip gate; the
census charge is the key-isolated Census API leg (env CENSUS_API_KEY, in-script
read only) producing a 23-tract long-format change table. Project charter:
gaps declared never backfilled; no fuzzy matching; each seat writes only its own
subdirectory of /home/greenknight/ward44-model/dossier-2e/slices/ and never runs
git.

Required review structure — output EXACTLY these sections:
VERDICT: per document: CONFORMANT / CONFORMANT-WITH-CONDITIONS / NOT-CONFORMANT
+ one sentence each.
FINDINGS: numbered, severity (BLOCKER/MAJOR/MINOR), document+section, why.
POINTS OF IMPROVEMENT: numbered, non-blocking.
WHAT IS MISSING: numbered list.
BASIS: files/disk/HTTP checks actually performed.

Priority lenses:
1. Executability — Census: are the variable ids/endpoint forms executable
   (probe variables.json / a $limit=1 call read-only if useful)? Is the
   23-GEOID derivation from tables/acs_2024_blockgroups.csv actually possible?
   Historical: is the count(*) measurement query form executable on
   4f2q-h3b7? Does its column list carry a PIN field?
2. Acceptance integrity — real, triggerable falsifiers; can any item pass
   without exercising what it names?
3. Key handling — is the census seat's key surface airtight (env-only,
   in-script read, fixed-string grep scope, unset-key 200-HTML trap)?
4. Boundary integrity — can either seat write into a sibling's directory
   without failing a check? Do the four-charge boundaries contradict anywhere?
5. Skip honesty — is the historical SKIP-BY-MEASUREMENT path falsifiable?

Quote sections concretely. Do not rewrite the documents. Total output under
1100 words.
