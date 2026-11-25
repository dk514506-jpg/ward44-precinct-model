# CHARGE-ATTR-CLUSTER-PORTFOLIO-v1 — cluster-collapsed portfolio table (compute-only over frozen captures)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Discovery basis (pinned)
- E1 capture (gated PASS, aa64bbf): `attribution/captures/e1-mailing-address-supplement.csv`
  sha256 e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af,
  457,565 rows, distinct pin10 = 5,133, years 1999–2026.
- Owner-year table: `dossier-2e/dossier-work/d-ownership/owner_year.csv`
  sha256 ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392,
  407,797 data rows (columns include `pin10`, `year`, `owner_name`,
  `owner_name_status` — status BLANK rows carry no owner).
- Reduction series: `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv`
  sha256 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691,
  405,582 data rows, columns include `pin10`, `year`, `stage`,
  `reduction_dollars`, `reduction_events`.
- R0 artifact register (gated PASS, b91fedc):
  `attribution/analysis/top20-reductions-v2/artifact-register.csv` sha256
  f355e8b9edaefd688951c969ec63eca52e2854f908a4828e5b1247ebf74df805 —
  7 artifact pin10-year rows (both Clark 2023 pins, VICTORIAN PL TH ASSOC
  2024, EDDY HOMEOWNERS ASSN 2026, BROADWAY AND HARBOR LL 2022, DM REAL
  ESTATE HOLDING 2024, WELLINGTON MANOR CONDO 2024).
- FIRST ACTION: verify all four input sha256 at disk and record them in the
  close file. A sha mismatch is STOP-and-report — never a silent re-read
  from another file.

## DATA-ACCESS TABLE (verify at disk before building; print measured values)
| input | expected sha | expected rows | columns needed |
|---|---|---|---|
| e1-mailing-address-supplement.csv | e1269fca… | 457,565 | pin10, year, mail_address_full, mail_address_city_name, mail_address_zipcode_1, owner_address_full |
| owner_year.csv | ba217009… | 407,797 | pin10, year, owner_name, owner_name_status |
| appeal_reductions.csv | 525c5ef3… | 405,582 | pin10, year, stage, reduction_dollars, reduction_events |
| artifact-register.csv | f355e8b9… | 7 | pin10, year |

## MECHANICAL RULES (printed; the artifacts ship UNFILTERED with these flags)
R1 ADDRESS CLUSTER KEY: a pin10's address is taken from its LATEST-year row
   in the E1 capture (exact string match; no normalization, no trimming
   beyond whitespace, no case folding). Cluster key = byte-exact
   concatenation of mail_address_full + '|' + mail_address_city_name + '|'
   + mail_address_zipcode_1.
R2 CLASSES: every pin10 in owner_year.csv is classified exactly once:
   CLUSTERED (its key matches >=1 other pin10's key) / SOLO-ADDRESS (unique
   key, non-empty) / NO-ADDRESS (all its E1 rows have empty
   mail_address_full). Zero unclassified rows permitted; the census must
   sum classes to the distinct-pin10 count of the E1 capture (5,133).
R3 MULTI-ADDRESS FLAG: a pin10 whose E1 rows carry >1 distinct address key
   across years ships with `multi_address_flag=MULTI` and
   `address_key_count=n`; its cluster assignment uses the latest-year key
   and the alternates are REPORTED in a companion file — never silently
   dropped.
R4 OWNER STRINGS: cluster members' owners come from owner_year.csv
   `owner_name` where `owner_name_status` != 'BLANK', exact strings,
   deduplicated WITHIN a cluster, sorted. An owner string may appear in
   several clusters — that is a fact of the data, reported, never resolved.
R5 REDUCTION FIGURES: certified-stage reduction per pin10-year = the
   `reduction_dollars` of the row where `stage == 'CERTIFIED'` (one such
   row per pin10-year; if multiple, STOP-and-report). The 7 artifact
   register pin10-years are EXCLUDED from all sums (excluded_pin_years
   column records the count per row, 0 or more). Cluster reduction total =
   sum over member pin10-years. No board/mailed-stage figures in this
   deliverable.
R6 ADDRESS-DERIVED OWNER SCREEN (false-positive control): owner strings
   matching the pattern `^\d+ [NSEW ]` (e.g. '624 W SURF LLC'-style street
   addresses in owner fields) are flagged `street_pattern_flag=STREET` in
   the portfolio table; the census prints the value_counts of flagged vs
   unflagged strings. They are NOT excluded, NOT merged — flagged and
   ranked alongside, so the reader sees the mechanism.
R7 NO interpretation, no characterization, no beneficial-owner inference,
   no deduplication of owner variants across clusters. The juxtaposition
   speaks; the editorial layer is the principal's.

## Deliverables (all under attribution/analysis/cluster-portfolio/)
1. `pin10_cluster_map.csv` — one row per pin10 in the E1 capture:
   `pin10,cluster_id,address_key,multi_address_flag,address_key_count`
2. `cluster_portfolio.csv` — one row per cluster (all sizes, unfiltered):
   `cluster_id,address_key,pin10_count,owner_name_count,owner_names,
   reduction_certified_dollars,excluded_pin_years,first_year,last_year,
   street_pattern_flag`
   (street_pattern_flag = STREET if ANY owner_names member matches R6's
   pattern, else NONE)
3. `multi_address_register.csv` — one row per (pin10, alternate key) beyond
   the latest-year key
4. `no_address_register.csv` — one row per NO-ADDRESS pin10
5. `build_cluster_portfolio.py` — the script, deterministic, no network
6. Census + close appended to `attribution/analysis/cluster-portfolio/close-cluster-portfolio.md`

## Determinism check
Re-execute build_cluster_portfolio.py from a clean working copy of the
inputs; all output files must be byte-identical on the second run (record
both sha sets in the close file).

## First action (A0 baseline)
Record in the close file as your FIRST file action: current git HEAD (full
sha) and full `git status --short`.

## Checkpoint blocks (write-first; append after each deliverable and at end)
Each append carries: deliverable done, row counts, plus T1 metering lines:
`usage-turns: <count>` and `usage-estimate: <tokens so far>`.
Burn-rate rule: if projected usage exceeds your turn cap, STOP at the next
deliverable boundary, append `projected-cap-breach: true` with the resume
point, and end.

## Census (appended to close-cluster-portfolio.md)
- sha256 of every deliverable.
- Class census: CLUSTERED / SOLO-ADDRESS / NO-ADDRESS counts summing to
  5,133; zero unclassified.
- Cluster count; distribution of pin10_count (top 10 printed with owner
  counts — numbers only, no characterization).
- R6 screen: value_counts of STREET vs NONE across clusters; count of
  flagged owner strings.
- Reduction-figures reconciliation: sum of cluster
  reduction_certified_dollars == independently recomputed
  citywide-ward-universe CERTIFIED sum minus artifact-register rows (print
  both and the delta, expected delta 0).
- Source-manifest note appended to the close file listing all four input
  shas as consumed (no new retrieval occurred).

## Acceptance (verdict vocabulary — use exactly these tokens)
- CLUSTERS-CLEAN: all four sha pins verified; class census sums to 5,133
  with zero unclassified; reduction reconciliation delta 0; deterministic
  re-run byte-identical; manifest complete.
- RECONCILIATION-DELTA-STOP: the R5 reconciliation delta != 0 → stop,
  write both figures verbatim, end.
- SHA-MISMATCH-STOP: any input sha differs from the pinned value → stop
  and report.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop at the next
  deliverable boundary with the resume point recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after each deliverable.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files.
- Do not clean, tidy, or modify any input file. Other seats may be live in
  this repo; their workspaces are snapshots, never tidied.
- No git commits. No deletions. No network access.
- Off-manifest findings are REPORTED in the close file, never acted on.
- The checkpoints are your resume surface — keep them current.

## Cost gate
Compute-only over frozen captures, GOAT-billed cmd lane, session persisted
(--no-session prohibited). Turn cap: 35.

## AMENDMENT-1 (judge folds A1–A3, 2026-11-25)
A1 (R1 tiebreak — cluster_id uniquely determined): the E1 capture carries
multiple rows per pin10-year. Selection algorithm: (i) latest year = max
`year` among the pin's E1 rows; (ii) address key = the MODAL key among that
year's rows (most frequent); (iii) ties broken lexicographically ascending.
This algorithm is the only cluster_id determinant — no implementation choice.
A2 (R2/R3 class precedence + empty-key handling):
  (a) class precedence: NO-ADDRESS first (ALL of the pin's E1 rows have
  empty mail_address_full → NO-ADDRESS; cluster_id = 'NO-ADDRESS', and
  these pins are carried in the reconciliation as their own group — never
  dropped);
  (b) a pin whose latest year is entirely empty-keyed falls back to the
  modal key of its latest NON-EMPTY year (the 56 latest-empty-but-not-all
  pins the judge measured are handled here); an empty key is NEVER rendered
  as a street-address cluster;
  (c) multi_address_flag counts DISTINCT keys across ALL of the pin's E1
  rows (any year), count printed as address_key_count;
  (d) every pin — including NO-ADDRESS — receives a cluster_id, so no
  certified dollars fall out of the reconciliation.
A3 (R5 exclusion granularity, reaffirmed): artifact exclusion is per
pin10-YEAR — exactly the 7 named pin-year rows (253,569,119.00 total).
Excluding whole pins instead injects a 1,095,189.00 error and a false
RECONCILIATION-DELTA-STOP. Exclusion is never whole-pin.
