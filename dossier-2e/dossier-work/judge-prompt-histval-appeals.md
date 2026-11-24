You are an independent QA judge reviewing TWO staged governance charges before
they are dispatched to retrieval seats. You are NOT the author; review
adversarially.

Documents to read (absolute paths):
1. /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-HISTVAL-v1.md
   (historical assessed values, pre-2022, for the ward PIN universe)
2. /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-APPEALS-SCOUT-v1.md
   (appeals-filings dataset scout with capture-on-confirm, incl. practitioner layer)

Context: the two seats will run CONCURRENTLY (disjoint workspaces under
dossier-2e/dossier-work/{h-histval,i-appeals}/), both against Cook County /
Socrata endpoints. Method lessons from this campaign that the charges claim to
encode: the federated-catalog trap (catalog v1 searches all portals unless
domain-filtered; ids it54-y4c6/7qie-z5gv/6z8x-wfk4 were cross-portal
artifacts); dashed 18-char PIN formats requiring replace()-normalized slicing;
the 5,137-distinct-pin10 universe (5,230 rows, 93 dup rows); gaps declared
never backfilled; manifest-lock before captures; seats never run git; facts-
only. These are sibling charges to a completed retrieval campaign (slices)
whose established conventions you may read at
/home/greenknight/ward44-model/dossier-2e/GATES-2e.md.

Required review structure — output EXACTLY these sections:
VERDICT: per document: CONFORMANT / CONFORMANT-WITH-CONDITIONS / NOT-CONFORMANT
+ one sentence each.
FINDINGS: numbered, severity (BLOCKER/MAJOR/MINOR), document+section, why.
POINTS OF IMPROVEMENT: numbered, non-blocking.
WHAT IS MISSING: numbered list.
BASIS: files read / disk or HTTP checks performed.

Review lenses, in priority order:
1. Executability — could a headless seat execute start-to-finish without
   guessing? For HISTVAL: are the candidate datasets discoverable and
   probe-able as specified (you may probe the catalog read-only)? Is per-year
   capture well-defined if the source is one multi-year table vs per-year
   datasets? For APPEALS: does the scout verdict schema force the right
   observations (join key, practitioner fields) before capture?
2. Acceptance integrity — real, triggerable falsifiers; anything passable
   without exercising what it names?
3. Data-integrity traps — PIN normalization, chunk unions, duplicate keys,
   year-coverage completeness; can any silent gap hide?
4. Concurrency — do the two charges conflict anywhere (endpoints, catalog
   load, workspaces, manifest conventions)? Is the courtesy-delay rule
   sufficient given chunked captures from both seats?
5. Practitioner-layer safety — the appeals charge captures attorney names as
   filed: are the no-inference/no-characterization guardrails airtight at
   capture time, and does the census (fill rates) stay on the facts side?

You may verify dataset existence/schema via read-only HTTP probes ($limit=1,
variables-style metadata). Quote sections concretely. Do not rewrite the
documents. Total output under 1100 words.
