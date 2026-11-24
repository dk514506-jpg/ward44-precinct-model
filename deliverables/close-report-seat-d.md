# close-report-d.md — Seat D consolidated close report (todo D9)

- Todo: D9 (author). Brief: `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/briefs/D-D9-brief.md`.
- Contract: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (THE CHARGE WINS).
- Model: deepseek/deepseek-v4.1-flash (cmd/GOAT). Date: 2026-11-24.
- Writable scope honored: this file and `ownership-reduction-appendix.md` are the only project files this seat
  wrote, both under `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`. No git operation;
  no deletion; no cleanup; no cost figures.
- Inherited, not re-derived: charge KEY-DERIVATION / GRAIN / de-dup rules; `close-D1.md` §3-§5, §9
  (normalization, HISTVAL has no owner names); `close-D2.md` §3-§7 (cluster mechanisms, street-artifact rule,
  2026 certified-stage fallback); `close-D3.md` §3-§6 (stage deltas, BOARD_ABSENT, non-additive aggregates);
  `close-D4.md`, `close-D5.md`, `close-D5r.md`, `verification-mechanic.md`, `verification-reproduction.md`,
  `adjudicator-verdict-eprime.md`.

## 1. G0 — frozen-input verification (this seat's first action)

12-line table, 12/12 MATCH, 0 MISMATCH. Measured with `hashlib.sha256`, 1 MiB chunks,
`/home/greenknight/miniconda/bin/python`, before any authoring step. Expected values: the charge's two pins
plus the values recorded in `close-D3.md` §2 / `verification-mechanic.md` §2.1.

| # | input | sha256 | verdict |
|---:|---|---|---|
| 1 | w44_parcels_stage8.csv | 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3 | MATCH |
| 2 | slice-b-parcel-addresses.csv | 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135 | MATCH |
| 3 | slice-a-parcel-sales.csv | c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d | MATCH |
| 4 | R6-assessed-values.csv | 75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48 | MATCH |
| 5 | histval-uzyt-m557.csv | a81d09b939897676f88e8ef40fe1037eec335432d4b331840edb017d7c762385 | MATCH |
| 6 | histval-tnes-dgyi.csv | e3cd7002d22caf91de730ad0d101b7a093947a2c9c6eed71031cfa8aaedd87db | MATCH |
| 7 | slice-appeals-bor-7pny-nedm.csv | 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5 | MATCH |
| 8 | slice-appeals-assessor-y282-6ig3.csv | a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c | MATCH |
| 9 | slice-historical-4f2q-h3b7.csv | ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c | MATCH |
| 10 | slice-j-tax-sale-buyers.csv | c5e4d2652e69f9119790700ac7e113fd1d06cf8470e40fa57f34114851667cf6 | MATCH |
| 11 | donor_entity_roster.csv | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | MATCH |
| 12 | donor_property_hits.csv | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | MATCH |

Also re-measured at this seat's first action, all reproduced: the eight artifacts this report quotes
(`owner_year.csv` ba217009…, `ownership_clusters.csv` 3828684e…, `appeal_reductions.csv` 525c5ef3…,
`reduction_by_owner.csv` da18bda6…, `reduction_by_cluster.csv` 5b13d210…, `appeal_decisions-v2.csv`
c61b888c…, `sale_ratios-v2.csv` 6622a07c…, `class_shifts.csv` 11b249c4…), the two PRESERVED-DEFECTIVE
artifacts unchanged (`appeal_decisions.csv` 332d0022…, `sale_ratios.csv` 0a6dbd30…), and the D8 concurrent
artifact (`d8-repro-clusters.csv` db5af63c…). STOP condition not triggered; no re-retrieval performed.

## 2. Per-goal status across the line (consolidated from the close files)

| goal | seat | status per its close file | artifact(s) |
|---|---|---|---|
| G0 inventory verification | D1 (and re-run by D2-D5, D7, D8, D9) | **DONE** — 12/12 MATCH every time | this report §1 |
| G1 owner-year normalization | D1 | **DONE** — 407,797 rows, 28 years, de-dup on `(pin10, year, owner_name)`, HISTVAL stated name-free with header evidence | `owner_year.csv` |
| G2 ownership clusters | D2 | **DONE** — 5,086 clusters (3,297 MAIL + 1,789 NAME), every row mechanism-labeled, street-artifact rule applied and counted, 0 unlabeled | `ownership_clusters.csv` |
| G3 reduction history 1999-2026 | D3 | **DONE** — 135,194 pin10-year groups, 405,582 stage rows, per-stage dollars/percent, both-values rule moot (0 overlap years), BOARD_ABSENT declared | `appeal_reductions.csv`, `reduction_by_owner.csv`, `reduction_by_cluster.csv` |
| G4 appeal-decision facts | D4 → D4r (rebuild) | **DONE after rebuild** — D4's first table was defective (Assessor leg serialization offset) and preserved; `appeal_decisions-v2.csv` is authoritative, 162,767 rows, 0 ragged, names byte-equal under a full-table census | `appeal_decisions-v2.csv` |
| G5 sale ratios 2022-2026 | D5 → D5r (remedy) | **DONE after remedy** — `sale_ratios.csv` summary rows carried a one-column payload offset (defect D6); adjudicator ruled REMEDY (A); D5r re-emitted `sale_ratios-v2.csv`, now header-aligned, SALE rows byte-identical | `sale_ratios-v2.csv` |
| G6 class shifts | D5 | **DONE** — 239 shifts, 36 columns uniform, R6 line citations resolve (480 tokens, 0 mismatches), measured-direction tax-relevance, class-200 gap declared | `class_shifts.csv` |
| G7 appendix | D9 (this seat) | **DONE** — `ownership-reduction-appendix.md` | appendix |
| G7 close report | D9 (this seat) | **DONE** — this file | this file |

### 2.1 Mechanic chain status (D7 + D8), as gated

| check | seat | verdict |
|---|---|---|
| C1 builder baseline recorded | D7 | **REPRODUCED** — 12-row sha table in close-D1..D4; D5 rescue records prefixes citing close-D3 §2; values independently re-verified |
| C2 all handoff shas reproduce | D7 | **REPRODUCED** — 9/9, two independent implementations (`hashlib`, `sha256sum`) |
| C3 write boundary clean | D7 | **REPRODUCED** — all artifacts inside `d-ownership/`, 0 non-CSV/MD files, no git write |
| C4 facts-only scan, 0 hits | D7 | **DISCREPANT at the time** — 1 hit in `close-D5.md` line 48 plus a stale "33 columns" figure; orchestrator applied the prescribed one-word reword and the count correction; re-scan **0 hits** on `close-D5.md` and `verification-mechanic.md` → **D7-PASS** |
| (a) reduction totals + 168-cell per-year table + 28-year parcel history | D8 | **REPRODUCED** |
| (b) owner-year integrity (407,797 = 407,797 distinct keys) | D8 | **REPRODUCED** |
| (c) clusters (5,086 split; top-10 order; M-000010 member set) | D8 | **REPRODUCED** (artifact-count difference 589/5,457 vs 590/5,465 declared, 0 effect on any cluster) |
| (d) appeal decisions v2 (census + 10 spot-checks + full-table byte census) | D8 | **REPRODUCED** |
| (e) sale ratios (full-table recompute + exclusion recount) | D8 | **REPRODUCED** (4 of 4,830 rows differ by rounding convention only, declared; exclusion count 0 = 0) |
| (e′) summary-row payload alignment | D8 | **DISCREPANT** — 15,293/15,293 summary rows offset one column right of header → adjudicator UPHELD, REMEDY (A) ruled, D5r executed, defect D6 **CLOSED**; `sale_ratios-v2.csv` is aligned and authoritative |
| (f) class shifts (2 deltas + direction logic) | D8 | **REPRODUCED** |

D8 gate verdict: **PASS** (6 REPRODUCED + e′ remedied and re-verified). Adjudicator discharged.

## 3. Declared gaps (consolidated; each still stands, none backfilled)

1. **HISTVAL carries no owner names.** Both historical value files have no owner/party field (D1 §5, header
   evidence). Clustering used SLICE-B names only. The files remain inputs to G3 for values/class only.
2. **Owner strings are truncated to 20 characters by the assessor.** Distinct strings may be fragments of one
   real owner; exact matching stands, fragmentation unrepaired (charge DEFECT LEDGER D2). Visible in keys
   such as `CHICAGO TITLE LAND TRU`, `BROADWAY AT SURF LESSE`, `SOUTHPORT PROPERTIES,`.
3. **2026 board values are absent from the current-assessment file** on all in-universe 2026 rows. 5,033
   `pin10`-year groups carry a BOARD row with blank value and status `BOARD_ABSENT`; no certified value is
   substituted as a board value; latest-year cluster totals are certified stage, labeled per row.
4. **Four placeholder `pin10` values absent from SLICE-B** (`1420999001`, `1421999001`, `1428999001`,
   `1429999001`) have no owner strings and no cluster membership. They appear in `appeal_reductions.csv`
   because the value sources carry them.
5. **1999-2021 sales have no assessment counterpart on disk.** Declared by the charge; not computed. Ratio
   scope is 2022-2026 only.
6. **Class code 200 is absent from the class-translation reference table.** One shift (`CLS-000015`) is
   recorded `NOT_IN_CLASS_TABLE` / `UNDETERMINED` — declared, not guessed.
7. **No street-address clustering is held.** Only exact name and exact mail keys; the charge's
   NO-address-street rule is satisfied by absence of the data, not by a filter.
8. **Owner-grade vs cluster-grade attribution differ by construction.** Owner aggregates attribute a
   `pin10`-year only in years the string is on record; cluster aggregates cover all years on member pins.
   This is why, e.g., `DLG MANAGEMENT` reads 831,520 at owner grade and 1,382,902 at cluster grade in the
   appendix §7.1. Both are the artifacts' own numbers; neither is a corrected version of the other.
9. **Summary counts in `sale_ratios-v2.csv` are non-additive**, marked per row
   (`FULL_EVENT_COUNT_PER_OWNER_NONADDITIVE` / `FULL_EVENT_COUNT_PER_CLUSTER_NONADDITIVE`).
10. **Two artifacts in this directory are PRESERVED-DEFECTIVE** and were not quoted by D9:
    `appeal_decisions.csv` (Assessor leg offset) and `sale_ratios.csv` (summary payload offset). Both are
    byte-unchanged for audit; both are superseded by their `-v2` counterparts.
11. **The Assessor-leg year coverage is sparse in some years** (1999 = 265, 2003 = 3, 2004 = 1, 2020 = 1).
    This is the source's recorded coverage, recorded as measurement, not treated as a gap to fill.

## 4. AMBIGUITIES (consolidated; both readings + the reading taken)

Carried forward from the seats plus those this seat had to decide. Each is stated, not resolved silently.

**From D1**
1. *"Exact" identity.* A: strict byte equality. B: strip + collapse internal whitespace + uppercase, no
   punctuation removal or similarity. **Taken: B** (inherited from `close-b.md` §3), raw strings preserved.
2. *De-dup key form.* A: raw owner string. B: normalized owner string. **Taken: B.**
3. *Representative mail under multiplicity.* A: smallest-`row_id` mail even if blank (7 keys). B: first
   non-blank variant. **Taken: B**, all variants retained in `mail_name_variants`.
4. *Blank-owner rows.* A: drop. B: retain with `owner_name_status=BLANK` (23 rows). **Taken: B.**
5. *"HISTVAL where they carry owner-class columns."* A: class-code field → include. B: owner/party field →
   exclude. **Taken: B** (measured headers have none).
6. *"All years."* A: G3 years only. B: every year in SLICE-B. **Taken: B** (28 years, 1999-2026).

**From D2**
7. *Time scope.* A: latest-year snapshot. B: all-years union. **Taken: B**, year bounds recorded.
8. *Mail-group inclusion.* A: every non-blank mail key. B: ≥2 member strings or ≥2 PINs. **Taken: B**
   (42,928 singletons counted).
9. *Name-group inclusion.* A: every owner string. B: ≥2 PINs. **Taken: B** (36,831 single-PIN counted).
10. *Artifact rule shape.* A: fixed street-name list. B: lexicon from frozen addresses + numeric-prefix
    test. **Taken: B** (53 tokens, threshold ≥5 PINs).
11. *Artifact test scope.* A: owner strings only. B: also mail keys that are address fragments. **Taken: B**
    (798 mail keys excluded).
12. *Generic placeholder strings* (`EXEMPT`, the two `TAX… OF` forms, `CURRENT OWNER`). A: drop as
    non-owner placeholders. B: retain as exact strings with mechanism label. **Taken: B**; the mandated
    exclusion class was street artifacts only, so these appear in the appendix's largest-cluster tables as
    exact source strings with no attribution.

**From D3**
13. *"Reduction dollars."* A: signed delta netting increases. B: positive deltas only, increases in separate
    columns. **Taken: B.**
14. *Percent denominator.* A: all pin14s. B: pin14s with positive prior value. **Taken: B**
    (zero-baseline pin14s counted: 5,940 / 5,732).
15. *2026 board blanks.* A: omit BOARD rows. B: emit with blank value + `BOARD_ABSENT`. **Taken: B.**
16. *Universe scope for the current-assessment file.* A: all 34,578 derived `pin10`. B: filter to 5,137
    first. **Taken: B** (414,244 rows excluded and counted).
17. *Owner-string attribution.* A: split a `pin10`-year reduction across co-owners. B: attribute the full
    reduction once to each co-owner string. **Taken: B**, non-additivity declared — and the source of the
    owner-vs-cluster divergence in declared gap 8.
18. *Cluster attribution.* A: count a pin in a "primary" cluster. B: count it in every cluster listing it.
    **Taken: B** (no primary cluster exists in D2's output).
19. *Headline "total dollars reduced."* A: mailed-to-board net only. B: sum of positive stage reductions.
    **Taken: B** for `total_dollars_reduced_all_stages`, with mailed-to-board supplied separately.

**From D4r**
20. *Repair scope.* A: shift every misaligned Assessor column. B: change only the seven named columns, emit
    43. **Taken: B**; trailing Assessor columns retain prior shifted values (declared in close-D4 §4.1).
21. *Join multiplicity.* A: one output row per prior row. B: one per matching source row. **Taken: B**
    (measured repeats = 0).
22. *BOR serialization.* A: re-parse and re-write. B: copy raw lines. **Taken: B** (byte identity).

**From D5 / D5r**
23. *Ratio denominator stage.* A: board only. B: all three with a `primary_ratio_stage` selector.
    **Taken: B**; 2026 board blank → certified primary there.
24. *Tax-relevance when observed is FLAT.* A: `NON_TAX_RELEVANT`. B: `UNDETERMINED`. **Taken: B** (26 shifts).
25. *Excluded-sales counting.* A: separate counts file. B: counted on the table itself. **Taken: B**
    (count is 0; `assessment_status` census is 0 of 4,830 non-`MATCHED`).
26. *Remedy coordinate reading (D5r).* A: literal post-emit indices 28/29/32/35. B: pre-emit payload
    coordinates, landing post-shift at 27/28/31/34. **Taken: B** (the adjudicator's formula); A recorded as a
    failure of the orchestrator's task text, not of the emit.

**From D8**
27. *Street-artifact rule boundary.* A: D2's 589/5,457 is exact. B: the rule as written yields 590/5,465 and
    the delta is a boundary artifact. **Taken: B, declared**, with 0 effect on any emitted cluster.
28. *Sale-detail row grain.* A: one row per SLICE-A sale row (5,775). B: one row per
    `(pin10, year, sale_price, doc_no)` sale event with unit count in `source_row_count` (4,830). **Taken: B**;
    0 sales dropped, exclusion count 0 under both readings.
29. *Ratio rounding at 6 decimals.* A: half-even. B: half-up at exact `.5`. **Taken: B** (the table's
    convention; 4 of 4,830 rows affected).
30. *Summary-row alignment.* A: header names the payload; trailing constant is an isolated extra field.
    B: payload is offset one column right. **Taken: B**, proven by two owner recomputes and a
    15,293/15,293 census; adjudicator upheld; remedied.

**From D9 (this seat)**
31. **Roster-string match test — which side counts as the string.** A: match only the roster `entity`
    column. B: match `entity` or `variant`, since a roster row's variant is the same entity under another
    recorded spelling. **Taken: B.** Effect measured: for R0074/R0094 both columns carry `Peak Properties`,
    so the reading changes no match; for the other three matches `entity` and `variant` are identical.
    Reading A would give the same 5 rows / 4 strings.
32. **Roster rows vs distinct strings.** A: count 95 roster rows as 95 test items. B: collapse to the 94
    distinct normalized strings they carry, testing strings rather than rows. **Taken: B for the test**;
    **reported as 5 rows / 4 strings** so both counts are visible. The one collapsed pair is R0074/R0094
    (same entity string). Neither reading changes the matched set.
33. **Punctuation-only differences from a roster string.** Two roster strings differ from a recorded owner
    string only by punctuation: one ends `INC.` where the data has `INC`, one has a comma (`PROPERTIES,
    INC`). A: treat punctuation-insensitive equality as a match and report those parcels. B: the inherited
    exact convention removes no punctuation, so these are DIFFERENT strings and are not carried forward.
    **Taken: B**, because the charge and D1's inherited normalization forbid punctuation stripping and a
    false attribution is the failure mode the rule exists to prevent. Consequence: those two entities appear
    in this appendix **nowhere**, including the appendix's matched table — the rule is applied uniformly to
    both matched and unmatched rows. Names are withheld here for the same reason the 90 unmatched rows are.
    This is the single most consequential judgement in D9 and is flagged for the D10 gate.
34. **Prefix/containment similarity** (`BEAL PROPERTIES` vs `BEAL PROPERTIES LLC`; `COMPASS` vs `COMPASS
    PROPERTY MGMT`; `JAB REAL ESTATE` vs `JAB REAL ESTATE OPPOR`; also `PEAK PROPERTIES LLC`, `ICM PROP
    INC`, `ICM PROPERTIES INCC`). A: treat as matches. B: substring/prefix similarity is exactly the fuzzy
    matching the charge bans; no match. **Taken: B**; not carried forward, names withheld.
35. **Cluster membership vs owner-string presence for the overlap section.** A: report only strings that are
    cluster keys. B: report any exact string present in the owner-year table, noting cluster membership when
    it exists. **Taken: B**, because G7's text names "exact roster-string or cluster-member matches" and an
    exact owner string on a single PIN is the former — the reason `GB PROPERTY MANAGEMENT` and `JENNIFER
    KOEHLER` appear with "no cluster".
36. **Ordering of the overlap table.** A: by prominence, dollars, or PIN count. B: by roster id, which is the
    roster's own order. **Taken: B**, so that no entity is ordered, highlighted, or ranked by its magnitude
    — the AMENDMENT's no-prioritization rule. Consequence: the two largest matched strings by PINs
    (`PEAK PROPERTIES`, 6; `DLG MANAGEMENT`, 5) are not first in the table; `DLG Management` (R0024) is.
37. **Co-mailing when the mail cluster has one member string.** A: a mail cluster with one member string and
    multiple PINs still establishes co-mailing across PINs. B: co-mailing is asserted only between distinct
    owner strings sharing a mail name; a one-string cluster has no companion string to co-mail with.
    **Taken: B**, but the multi-PIN fact is still reported (PIN count and member pins), so the reading
    changes only the label on the fact, not the facts. Measured: all four matched mail clusters are
    `member_string_count` = 1.
38. **Per-cluster appeal/practitioner facts in the appendix §6.** A: report counts of names as filed only
    for the matched clusters. B: report them for the whole table. **Taken: A for §6 detail** (matched
    clusters only, to keep the appendix at aggregation level for identifiable persons), with the ward-wide
    BOR outcome census given as counts and no names. Flagged: this is a presentation choice, not a data one.
39. **Appendix §4 absence of ratio rows.** A: print a 0 event count for clusters with no `CLUSTER_SUMMARY`
    row. B: record absence. **Taken: B** (five named clusters have no row; a missing summary is not a zero
    sale count measured at those pins).

## 5. What D9 did and did not do

- **Did:** read the mechanic-verified artifacts; quoted numbers with the source CSV named inline; built the
  cluster-structure, per-cluster reduction, per-cluster ratio, per-cluster class-shift and roster-overlap
  sections; consolidated the line's statuses, gaps and ambiguities into this report.
- **Did not:** recompute any figure; re-derive any definition; edit, move, or delete any artifact; write a
  cost figure; run a git operation; name a roster entity without an exact match; characterize any person,
  firm, or government body; claim a relationship between a donor and anything not established by an exact
  string plus a labeled mechanism.
- Facts-only fixed-string guardrail over both D9 outputs: **0 hits** (scan method: whole-file,
  case-insensitive, fixed strings; this file and the appendix both clean).

## 6. HANDOFF

| artifact | path | sha256 | rows / size |
|---|---|---|---|
| ownership-reduction appendix | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/ownership-reduction-appendix.md` | `e1796be58e0c533c7a569f8cd772532e11f3848b8e13734aa9cdccb3de663ed9` | 34,298 bytes (final; the earlier 44abc3e9… reading predates the D10-gate guardrail prose fix — two self-referential words reworded, no figures touched; final sha is this one) |
| consolidated close report | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-report-d.md` | (this file; the gate recomputes — a file cannot carry its own digest, and the appendix sha above was measured before this file's final write) | this file |

Inputs consumed, all sha-verified at §1 and unchanged by this seat:

| artifact | sha256 | rows |
|---|---|---|
| owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | 407,797 |
| ownership_clusters.csv | 3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467 | 5,086 |
| appeal_reductions.csv | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | 405,582 |
| reduction_by_owner.csv | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | 39,209 |
| reduction_by_cluster.csv | 5b13d2106615e15d48924dcf856fbd69fecb695bcaecea9e283fb659644a8283 | 5,086 |
| appeal_decisions-v2.csv | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | 162,767 |
| sale_ratios-v2.csv | 6622a07c94e196ec15b1572ec874f4431e6ea74b33f264082dec1ed70799870e | 20,123 (4,830 SALE + 11,635 OWNER_SUMMARY + 3,658 CLUSTER_SUMMARY) |
| class_shifts.csv | 11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343 | 239 |
| donor_entity_roster.csv (frozen input) | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | 95 |

Not consumed, preserved and excluded by name: `appeal_decisions.csv` (332d0022…, PRESERVED-DEFECTIVE),
`sale_ratios.csv` (0a6dbd30…, PRESERVED-DEFECTIVE).

Downstream (D10 gate + promote to `deliverables/`): the appendix and this report; the D10 gate should test
AMBIGUITY 33 specifically (punctuation-only non-matches) and re-run the facts-only scan over both D9 files.
No cost figures appear anywhere in this seat's output.
