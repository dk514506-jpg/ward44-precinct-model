# JUDGE VERDICT — CHARGE-ATTR-CAP-E13E14-CHAR-v1 + CHARGE-ATTR-SCOUT-VIOL-v1 (combined pre-dispatch judge)

Date: 2026-11-25. Disk-only, no network. Judge: independent pre-dispatch seat.

## Hash pin (judge-time)
- `attribution/captures/CHARGE-ATTR-CAP-E13E14-CHAR-v1.md` sha256
  `fa591d0c540cf109a325091af630878889523b22c343659e471d901a137f3fb8`
- `attribution/scout/briefs/CHARGE-ATTR-SCOUT-VIOL-v1.md` sha256
  `85323461ff49094a6c052a3dafaa7c03e2201ecb521603f2183cf7d34f49be03`
- NOTE: the launcher log that printed these hashes was NOT found on disk
  (searched `logs/`, `attribution/`, top-level docs, scratchpad — no file
  contains either hash prefix; `logs/JUDGE-CHARVIOL.log` exists but is
  empty). The hashes above were computed directly from the file bytes at
  judge time and are the dispatch reference; re-verify against them at
  launch. Staging commit cb01b63 confirms the combined-judge launch.

## Method
Both charge files read in full. Five spot-verifies used (budget respected):
1. `dossier-2e/slices/work/universe.json` figures + chunk partition.
2. `CHARGE-ATTR-CAP-E1-MAILING-v2.md` (the cited precedent) + E5 v1
   (SIZE-GATE wording) + T1-metering census across all staged capture
   charges.
3. `verified/stage-5/R1-311.csv` row count + full sr_type census.
4. Repo-wide `*viol*` artifact search.
5. `attribution/analysis/clark-characteristics/meta-x54s-btds.json`,
   `meta-csik-bsws.json`, `query_census.txt` (format-trap evidence), plus a
   bounded search for the pinned skill-record filename.

## L1 — Executability
**E13E14 capture.** Chunk mechanics are sound and precedent-grounded:
universe.json carries an explicit `chunks` array (11 chunks: 10×500 + 137,
verified); the seat reads it verbatim and does not re-derive the partition.
Pagination template carries `$order=:id` (the load-bearing clause E1's judge
amendment established), `$limit=50000`, offset-until-short-page — identical
to the SLICE-B/E1 pattern that captured 457,565 rows CAPTURE-CLEAN. Per-chunk
count queries recorded BEFORE capture is the right shape and matches the
author's "per-chunk count sums as EXPECTED". Retry ladder 15s/60s with
third-failure = FAILED in the chunk log matches E1 v2 §9. Turn cap 35 is
feasible with batched shell per turn (E1 did more under 45). Format probe
FIRST with mismatch = STOP is present and correctly ordered before any
filter is written.

Defects:
- **(A-KEYPIN, blocking-amendment) The E14 composed filter names the wrong
  column.** Spec §2 says `substring(replace(pin,'-',''),1,10) IN (...)`.
  csik-bsws has NO `pin` column — the pin field is `keypin` (text, dashed
  17-char), with a secondary `pins` column (verified in
  `meta-csik-bsws.json`; the working historical query in
  `query_census.txt` is `keypin IN ('14-20-104-006-0000',...)`). The charge's
  own discovery basis names `keypin`/`pins` — the spec contradicts it. As
  written, the first E14 count query fails with an unknown-column error and
  the seat is left to improvise an off-spec fix. Correct filter:
  `substring(replace(keypin,'-',''),1,10) IN (<chunk pin10s>)`.
- **(A-SIZEGATE) No SIZE-GATE-STOP.** E5 v1 (and the author fact) establish
  the pattern: a runaway count means the pin filter is not binding (e.g. the
  dashed-trap firing wrong → full-corpus counts). Structural maxima: E13
  chunk ≈ 500 pins × 28 tax years ≈ 14k rows (multi-card pins can exceed
  1 row/pin-year, so band it: >20,000 per chunk = filter not binding); E14
  chunk ≈ 500 × 6 years = 3k (>5,000 = not binding). Add the token with
  those bands: stop at the count stage, report both figures, capture
  nothing.
- **(A-T1) Missing T1 metering.** All eleven other staged capture charges
  (E1v2, E2, E3, E5, E6E7, E8, E11, ISBE, LOB, TIF-PDFS, GEOCACHE,
  D2-EXTRACT) carry `usage-turns:`/`usage-estimate:` checkpoint metering
  with the burn-rate CAP-BREACH-STOP rule; E13E14 is the only one without
  it — and it is the largest expected capture in the wave (>100k rows).
  Its SHARED RULES say "Write-first cadence after every chunk" without
  naming the file or the fields. Add the E1/E5 checkpoint block (chunks
  done, cumulative rows, HTTP statuses, retries, target line count, usage
  lines) appended to `e13e14-close.md` every chunk, with the burn-rate
  projection rule against cap 35.
- **(A-UNIV, cosmetic) Universe figure mislabeled.** The charge (and the
  author fact) call the universe "5,133 distinct pin10s". The universe file
  carries **5,137** distinct pin10 (5,230 rows); 5,133 is the E1/SLICE-B
  *source-observed* distinct count (4 pin10 known-absent from 3723-97qp).
  For E13/E14 the observed counts will differ again. The EXPECTED flow is
  per-chunk measured sums, so nothing breaks — but correct the figure so
  the seat doesn't doubt its input file, and note "11 chunks of 500" is
  10×500 + 137.
- **(A-SCHEMA, cosmetic) Discovery-basis field names are misattributed.**
  The charge describes x54s-btds fields as `char_*` (char_bldg_sf,
  char_apts, char_yrblt …) with "vacancy-on-pin flags". The dataset's
  actual 44 columns (meta-x54s-btds.json) are unprefixed legacy names —
  `tax_year, year_built, building_sqft, num_apartments, repair_condition,
  site_desirability, construction_quality, renovation, …` — and contain no
  vacancy field. Capture is `$select=*` so nothing breaks and the
  header-verbatim census is the real field record; fix the description so
  the census isn't second-guessed.

**Scout.** Executable and bounded. The 311-id recovery instruction has a
grounded fallback (stage-5 manifest line 6 names "6mkv or scout id"; scout
records exist on disk). Ward-filter feasibility triage (ward column vs
lat/lon vs address-only + geocode flag) is the right discovery output. Cap
20 is feasible with batching (A0 + id recovery + a handful of probes +
catalog search + manifest + close ≈ 10–14 turns; sibling scouts ran 15–36).
One wording defect: **(A-READONLY)** SHARED RULES say "count/limit-1 probes
only" while scope §1 requires an sr_type class enumeration (a group-by
count) and §2 requires catalog metadata search. Broaden to: "read-only
probes only — count(*), group-by counts, $limit=1 shape rows, catalog
metadata reads" so the seat isn't torn between its scope and its rules.

## L2 — Acceptance integrity
**E13E14.** The core mechanism is two-sided and falsifiable: EXPECTED-COUNT =
sum of the 11 per-chunk count queries per dataset, each chunk's count
recorded in `e13e14-chunk-log.csv` BEFORE capture, paginated rows must equal
each chunk's count exactly with delta verbatim. CAPTURE-CLEAN requires
counts == per-chunk EXPECTED sums exactly, probes quoted, chunk log
complete, no FAILED chunks — real falsifiers, not vibes. Two precedented
rules present and correct:
- **chunk-count-0-is-a-result**: "A count of 0 for a chunk is a measured
  result … recorded, never retried differently" — exactly right for the
  commercial-only-pins-absent-from-residential case, and symmetric with the
  E1 judge's no-re-filtering law.
- **year-coverage as deliverable**: per-pin10 years-with-rows table,
  "structural absence … never interpolated" — this converts the dataset's
  coverage cliff (parcels leaving residential classes) into a deliverable
  instead of a silent gap. Correct per the skill-record fact.
Weakness: ROW-DELTA-STOP appears in the vocabulary line but is never
defined (E1/E5 define it: pagination total ≠ recorded count → stop, both
figures verbatim, deliver nothing else, end). Fold the definition in with
A-SIZEGATE so the vocabulary is fully specified. Minor: the year-coverage
table's destination is the close-file census (deliverables list) — fine.

**Scout.** Vocabulary is stable and two-sided: SCOUT-CLEAN (every candidate
probe-evidenced; manifest separates VERIFIED / REJECTED; no unverified id
entered), SCOUT-EMPTY (a probe family yielding nothing is a measured
result, reported), CAP-BREACH-STOP. The REJECTED-with-evidence rule is the
strongest clause here — it directly prevents the A3-class failure the
attr-scout judge caught in the previous wave (a seeded id that 404s). The
proposed retrieval-manifest sketch is correctly addressed to the
orchestrator to lock, keeping discovery separated from retrieval.

## L3 — Attribution / data safety
Format traps: both pinned in the charge text itself (plain-14 `pin` for
x54s-btds; dashed-17 `keypin` for csik-bsws, bare-14 silently returns zero),
with the probe-FIRST rule ($limit=1, row quoted verbatim, mismatch = STOP)
correctly sequenced before any filter. The traps are independently
evidenced on disk: `query_census.txt` contains both the bare-14 keypin
query and the dashed keypin query (the trap experiment), and both meta
JSONs confirm the field names/types. However — see A-KEYPIN: the trap is
pinned correctly in prose and then violated in the spec's own composed
filter. **(A-SKILREF, cosmetic)** The citation anchor
`references/chicago-assessment-ownership-data.md` (lines ~342-352) does not
exist anywhere on accessible disk (repo, `~/.commandcode`,
`~/.agents`, `~/.local/share` searched; no journal mention). The charge is
self-contained (traps restated in prose; SHARED RULES say cite-don't-probe),
so nothing stalls — but repoint the citation to the on-disk evidence
(`attribution/analysis/clark-characteristics/` metas + query_census.txt) so
the audit trail is resolvable.

Person-adjacent scan (as instructed): both datasets are property data.
x54s-btds: 44 columns, all building/parcel characteristics — no owner,
mailing, or agent fields. csik-bsws: 76 columns — property, valuation, and
property-financial fields (`avgdailyrate`, `adj_rent/sf`, `caprate`,
`address` = property address); no person-name fields. Neither capture
repeats E1's person-adjacent owner/mailing surface. One residency-adjacent
note, not a defect: characteristic fields (condition, desirability,
renovation, vacancy-adjacent signals) describe occupant behavior only
implicitly; the L4 boundary below covers them. No person-adjacent field is
captured by either charge.

## L4 — Boundary (facts only)
E13E14 spec §6: "No joining, no filtering beyond the pin chunks, no
interpretation" — the operative law, and the census is counts + verbatim
headers + empty-field counts. The sensitive characteristic fields
(repair_condition, site_desirability, construction_quality, renovation,
cdu) are captured as data and never interpreted by any spec step; the
year-coverage table is presence/absence, explicitly "never interpolated".
Nothing in the charge asks the seat to characterize condition, occupancy,
or renovation state. Clean.

Scout: outputs are counts, field lists, granularity, filter feasibility,
cadence — facts only. The manifest's VERIFIED/REJECTED split with recorded
evidence is an evidentiary boundary, and the brief picks nothing to
retrieve (retrieval manifest is a *sketch* for the orchestrator to lock).
Clean.

## L5 — Coordination
- **Disjoint outputs**: verified on disk. The capture writes only
  `attribution/captures/e13-*`, `e14-*`, `e13e14-chunk-log.csv`,
  `e13e14-close.md` + an append to its own `e13e14-source-manifest.csv`
  (the sibling-suite convention; none of these files exist yet — no
  collision). The scout writes `attribution/scout/manifest-candidates-VIOL.md`
  and `close-scout-VIOL.md` — no collision with the existing
  A/B/C scout outputs or `MANIFEST-CANDIDATES.md`. No shared writable file
  between the two seats.
- **GOAT lanes / session**: both charges carry the identical cost-gate
  block — GOAT-billed cmd lane, session persisted, `--no-session`
  prohibited — matching every sibling charge.
- **Non-`---` first bytes**: both files begin with `# CHARGE…` — no
  frontmatter-trap risk when passed as seat prompt bodies.
- **Scout read-only**: "No data download. No CSV capture." + probes-only
  SHARED RULES + nothing-to-tidy. Holds (modulo A-READONLY wording).
- **Both**: no git commits, no deletions, off-manifest findings reported
  never acted on, checkpoints as resume surface — consistent with the
  suite.
- **Hash chain**: launcher log absent from disk (see Hash pin above) — the
  two judge-time hashes above are the dispatch reference. Procedural note,
  not a charge defect.

## Author-fact verification (5 spot-verifies, results)
1. Universe 5,133/11-chunks — **PARTIALLY FALSE**: universe.json = 5,137
   distinct pin10, 5,230 rows, 11 chunks (10×500 + 137). 5,133 is the E1
   source-observed count (A-UNIV).
2. E1 precedent (chunk-log + resume surface, 457,565-row CAPTURE-CLEAN) —
   **TRUE** (e1-chunk-log.csv: 11 chunks, all HTTP 200; e1-close.md census).
3. R1-311 stage-5 29,470 rows — **TRUE** (verified/stage-5/R1-311.csv:
   29,470 data rows). But "top SR types carry NO building violation class"
   — **FALSE**: `sr_type = "Building Violation"` = **652 rows** (rank 11 of
   29,470). See A-311BASE.
4. No violations artifact anywhere on disk — **TRUE** (repo-wide `*viol*`
   search: only the scout brief, the judge prompt, and this judge's log).
   The scout remains justified: no *pinned* violations source exists.
5. Skill record pins both datasets + traps — **SUBSTANCE TRUE, CITATION
   DANGLING**: the named skill-record file is not on accessible disk, but
   both dataset ids, field names, and the bare-14-vs-dashed trap are
   evidenced in `attribution/analysis/clark-characteristics/` (A-SKILREF).

## Amendments (fold before dispatch)
- **A-KEYPIN (capture; required)** — E14 spec §2 filter column `pin` →
  `keypin`: `substring(replace(keypin,'-',''),1,10) IN (<chunk pin10s>)`.
  As written, the first E14 count query errors on an unknown column.
- **A-T1 (capture; required)** — add T1 usage metering + explicit
  checkpoint block (per chunk, to `e13e14-close.md`: chunks done,
  cumulative rows, HTTP statuses, retries, target line count,
  `usage-turns:`, `usage-estimate:`) + burn-rate CAP-BREACH-STOP rule
  against cap 35. 11/11 sibling capture charges have it; this is the
  largest capture in the wave.
- **A-SIZEGATE (capture; required)** — add SIZE-GATE-STOP with bands:
  any per-chunk count > 20,000 (E13) or > 5,000 (E14) means the pin filter
  is not binding → stop at the count stage, report both figures, capture
  nothing. Also define ROW-DELTA-STOP's trigger while editing (pagination
  total ≠ recorded per-chunk count → stop, both figures verbatim, deliver
  nothing else, end).
- **A-311BASE (scout; required correction)** — correct the justification
  narrative: R1-311 stage-5 DOES contain a Building Violation SR class
  (652 ward-44 rows, 24 months). The scout's Purpose ("no *pinned*
  violations source") still holds and its scope question stands, but the
  known 652-row 311 baseline must be acknowledged so the manifest ranks
  Buildings-department candidates against it instead of "discovering"
  the 311 class as novel.
- **A-UNIV (capture; cosmetic)** — 5,133 → 5,137 distinct pin10 universe
  (5,230 rows; 11 chunks = 10×500 + 137); note 5,133 was E1/SLICE-B
  source-observed; E13/E14 observed counts will differ.
- **A-SCHEMA (capture; cosmetic)** — replace the `char_*`/vacancy field
  description with the actual x54s-btds columns (per
  meta-x54s-btds.json); `$select=*` + header-verbatim census unaffected.
- **A-SKILREF (both; cosmetic)** — repoint the skill-record citation to the
  on-disk evidence (`attribution/analysis/clark-characteristics/` metas +
  `query_census.txt`), or pin the skill-record file's sha if it exists
  outside this workspace.
- **A-READONLY (scout; minor)** — broaden "count/limit-1 probes only" to
  include group-by counts and catalog metadata reads (read-only), matching
  the brief's own scope §1–§2.

## Verdict
Architecture sound: chunked universe mechanics precedent-proven, per-chunk
EXPECTED sums with count-before-capture, chunk-0-is-a-result and
year-coverage-as-deliverable both present, format probes first, REJECTED-
with-evidence discipline in the scout, outputs disjoint, gates consistent
with the suite. The defects are surgical and foldable: one wrong column in
the E14 composed filter (A-KEYPIN), a missing safety pattern every sibling
carries (A-T1, A-SIZEGATE), a false author-fact to correct in the scout's
framing (A-311BASE), and four cosmetic/citation fixes. No re-authoring
needed — fold the eight amendments and dispatch on the principal's order.

DISPATCH-READY-WITH-AMENDMENTS

