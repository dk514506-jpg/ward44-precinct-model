You are an independent QA judge reviewing ONE staged governance charge before
it is dispatched to an analysis seat. You are NOT the author; review
adversarially. The principal specifically asked you to verify the charge
grants access to ALL the data it needs, ON DISK.

Document to read (absolute path):
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md

Context: this is an ANALYSIS charge (no new retrieval). It computes ownership
clusters, the 1999-2026 appeal-reduction history, appeal-decision facts with
a practitioner layer, sale ratios, class shifts, and a facts-only appendix
keyed to the donor dossier. All inputs are frozen captures from earlier
gated phases. The seat writes only inside
/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/.

Required review structure — output EXACTLY these sections:
VERDICT: CONFORMANT / CONFORMANT-WITH-CONDITIONS / NOT-CONFORMANT + one sentence.
DATA-ACCESS TABLE: for EVERY input in the charge's frozen-input table AND
every input the analysis implicitly needs — verify at disk: (a) the path
exists, (b) the row count / year coverage the charge claims, (c) the columns
the analysis needs are actually present (e.g. does HISTVAL carry owner names?
does SLICE-B carry mail_address_name? does the BOR capture carry the
attorney/appellant fields? does SLICE-A carry sale_price and a year-derivable
field? does R6 carry class?). Report PASS/FAIL per row with measured values.
FINDINGS: numbered, severity (BLOCKER/MAJOR/MINOR), document+section, why.
POINTS OF IMPROVEMENT: numbered, non-blocking.
WHAT IS MISSING: numbered list.
BASIS: files read / disk checks performed.

Review lenses, in priority order:
1. DATA ACCESS (the principal's explicit ask): is any analysis goal
   unexecutable because an input is missing, mispathed, or lacks the needed
   column? Path typos, role-table errors, sha-source mismatches — each is a
   finding. The G0 STOP rule means a wrong path kills the whole charge, so
   every path must be exact.
2. Analysis integrity — are the joins well-defined (keys, normalization,
   overlap handling HISTVAL-vs-R6)? Can any silent gap hide (dropped
   pin10-years, averaged conflicts, missing baselines)?
3. Acceptance integrity — real, triggerable falsifiers per item.
4. Facts-only/privacy — do the outputs stay at the stated aggregation level;
   is the mechanism-labeling airtight; grep-list applicability?
5. Executability — turn/compute realism (the BOR capture is 88MB; 457K-row
   SLICE-B; chunked-read guidance present?), workspace/writable-scope
   coherence, STOP-rule consequences.

You may verify every claim at disk (row counts, headers, shas) and re-derive
the baselines. Quote sections concretely. Do not rewrite the document.
Total output under 1300 words.
