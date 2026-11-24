# close-D2.md — MICRO-SEAT D2 (G2)

- Todo: D2 (verbatim brief at `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/briefs/D-D2-brief.md`).
- Contract: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (THE CHARGE WINS).
- Model: tencent/hy4-flash (cmd/GOAT). Date: 2026-11-24.
- Writable scope: only `ownership_clusters.csv` and this file under `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`.
  No git write; no deletion; no cleanup; no cost figures.
- Inherited definitions: charge §FROZEN INPUTS (KEY-DERIVATION, GRAIN RULE, de-dup key) and
  `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D1.md` §2-§5, §9
  (normalized exact name = strip + collapse internal whitespace + uppercase; no punctuation removal,
  token reordering or similarity; key `(pin10, year, owner_name)`; HISTVAL carries no owner names).
  Nothing inherited was re-derived or altered.

## 1. Per-task status vs success criteria

| task | status | evidence |
|---|---|---|
| G0 INVENTORY VERIFICATION — all 12 frozen inputs verified as first action (A0) | **DONE** | §2: 12-line table, 12/12 MATCH, 0 MISMATCH. No build step preceded verification. |
| G2 EXACT-KEY CLUSTERS by `mail_address_name` and `owner_address_name` | **DONE** | §3: 5,086 clusters from 407,797 owner-year rows; both mechanisms implemented, no address-street or fuzzy key. |
| Mechanism label on every cluster (`CLUSTER-BY-MAIL` / `CLUSTER-BY-NAME`) | **DONE** | §4: 5,086/5,086 rows labeled; independent re-read found 0 unlabeled rows. |
| Street-artifact exclusion applied + counted (A2) | **DONE** | §5: rule applied to owner strings and mail keys; 589 owner strings / 5,457 rows / 798 mail keys excluded; 0 artifact strings in output. |
| Cluster count + top-10 by PIN count printed | **DONE** | §4, §6. |
| Assessed total (latest year) on every cluster | **DONE** | §7: 2026 R6, pin14-grain summed per pin10; board-first with certified fallback because 2026 board values are blank in R6. |
| Falsifier checks (no unlabeled cluster; members share exact key; no artifact in cluster) | **DONE** | §8: 0 failures on all three checks. |
| Facts-only grep (charge-inline fixed-string list, ZERO hits; list not requoted here) | **DONE** | §8: 0 hits in `ownership_clusters.csv`, 0 hits in this file. |
| G1, G3-G7 | **NOT ATTEMPTED** | Other seats' scope (D1, D3-D5, D9). |

## 2. G0 — 12-line frozen-input sha table (first action)

Expected values are the charge pins for R6 and the parcel universe and the shas inherited from
`close-D1.md` §2 (which read them from the producing manifests and seat handoffs). Measured with
hashlib.sha256, 1 MiB chunks, `/home/greenknight/miniconda/bin/python`.

| # | input | expected sha256 | measured sha256 | verdict |
|---:|---|---|---|---|
| 1 | w44_parcels_stage8.csv | 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3 | 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3 | MATCH |
| 2 | slice-b-parcel-addresses.csv | 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135 | 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135 | MATCH |
| 3 | slice-a-parcel-sales.csv | c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d | c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d | MATCH |
| 4 | R6-assessed-values.csv | 75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48 | 75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48 | MATCH |
| 5 | histval-uzyt-m557.csv | a81d09b939897676f88e8ef40fe1037eec335432d4b331840edb017d7c762385 | a81d09b939897676f88e8ef40fe1037eec335432d4b331840edb017d7c762385 | MATCH |
| 6 | histval-tnes-dgyi.csv | e3cd7002d22caf91de730ad0d101b7a093947a2c9c6eed71031cfa8aaedd87db | e3cd7002d22caf91de730ad0d101b7a093947a2c9c6eed71031cfa8aaedd87db | MATCH |
| 7 | slice-appeals-bor-7pny-nedm.csv | 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5 | 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5 | MATCH |
| 8 | slice-appeals-assessor-y282-6ig3.csv | a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c | a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c | MATCH |
| 9 | slice-historical-4f2q-h3b7.csv | ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c | ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c | MATCH |
| 10 | slice-j-tax-sale-buyers.csv | c5e4d2652e69f9119790700ac7e113fd1d06cf8470e40fa57f34114851667cf6 | c5e4d2652e69f9119790700ac7e113fd1d06cf8470e40fa57f34114851667cf6 | MATCH |
| 11 | donor_entity_roster.csv | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | MATCH |
| 12 | donor_property_hits.csv | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | MATCH |

12 inputs / 12 MATCH / 0 MISMATCH. STOP condition not triggered; no re-retrieval performed.

## 3. G2 method (measured)

- Name source: `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/owner_year.csv`
  (D1 output; 407,797 rows read, 0 source edits). No HISTVAL name source was used (D1 §5).
- Exact key: inherited normalized `owner_name` / `mail_name` (strip + collapse internal whitespace +
  uppercase, no punctuation removal, no token reorder, no similarity). Raw forms remain in the D1 table.
- `CLUSTER-BY-MAIL`: one exact `mail_name` string; member strings are all distinct exact `owner_name`
  strings appearing with that key across all years. 3,297 clusters emitted.
- `CLUSTER-BY-NAME`: one exact `owner_name` string spanning at least 2 distinct `pin10`; the single
  member string is that key. 1,789 clusters emitted.
- No street-address clustering, no fuzzy matching, no cross-key merging. PIN count is distinct `pin10`
  over all years in the cluster (1999-2026 across the output).
- Inclusion thresholds: mail groups with >=2 member strings OR >=2 PINs; 42,928 singleton groups skipped.
  Name groups with >=2 PINs; 36,831 single-PIN groups skipped. Raw groups: 46,225 mail, 38,620 name.

## 4. Cluster count and top-10 by PIN count

**5,086 clusters total** — 3,297 `CLUSTER-BY-MAIL`, 1,789 `CLUSTER-BY-NAME`.

| rank | cluster_id | mechanism | exact key | PIN count | member strings | assessed total (2026) |
|---:|---|---|---|---:|---:|---:|
| 1 | N-000001 | CLUSTER-BY-NAME | EXEMPT | 263 | 1 | 22,782,880 |
| 2 | M-000002 | CLUSTER-BY-MAIL | TAXPAYER OF | 241 | 18 | 198,326,908 |
| 3 | N-000003 | CLUSTER-BY-NAME | TAXPAYER OF | 236 | 1 | 202,770,373 |
| 4 | N-000004 | CLUSTER-BY-NAME | CHICAGO TRANSIT AUTHOR | 99 | 1 | 551,929 |
| 5 | M-000005 | CLUSTER-BY-MAIL | CHICAGO TITLE LAND TRU | 70 | 39 | 97,079,644 |
| 6 | N-000006 | CLUSTER-BY-NAME | CHICAGO TITLE LAND TRU | 44 | 1 | 59,856,452 |
| 7 | M-000007 | CLUSTER-BY-MAIL | TAX PAYER OF | 32 | 3 | 99,588,842 |
| 8 | M-000008 | CLUSTER-BY-MAIL | ADVOCATE HEALTH | 30 | 5 | 342,900 |
| 9 | N-000009 | CLUSTER-BY-NAME | TAX PAYER OF | 30 | 1 | 90,618,633 |
| 10 | M-000010 | CLUSTER-BY-MAIL | ICM PROPERTIES INC | 29 | 1 | 6,369,323 |

Rows are sorted by PIN count descending, then mechanism and exact key; cluster ids are stable under
that order. Generic placeholder strings in this table are exact source strings, retained under the
labeling rule (§9, ambiguity 8); no characterization is made.

## 5. Street-artifact exclusion rule (applied and counted)

Rule label: `EXCLUDED-STREET-ARTIFACT` (written verbatim in the `street_artifact_exclusion` column of
every output row). Deterministic test, applied to each normalized owner string and each normalized
mail key:

1. Street-token lexicon built from the frozen `property_address` field in the D1 owner-year table:
   a token immediately before a street-type word (`ST`, `AVE`, `DR`, `BLVD`, `RD`, `CT`, `PL`, `LN`,
   `PKY`, `TER`, `WAY` and long forms), present on >=5 distinct `pin10`. Directional and street-type
   words themselves are not lexicon tokens. Measured lexicon: **53 tokens**.
2. A string is excluded iff it begins with a 1-5 digit house number (optionally a second number)
   followed by whitespace AND contains at least one lexicon token as a whole word.
   This matches fragments of the form `<N> [direction] <street-name> [entity suffix]` such as
   `624 W SURF LLC`, and also shorter fragments ending in a street type or truncated suffix.

Measured effect: **589 distinct owner strings**, **5,457 owner-year rows**, and **798 mail keys**
excluded. Excluded strings were removed from mail membership and from name clusters; mail keys meeting
the test were not used as cluster keys. Independent re-read: **0** artifact strings in cluster keys,
**0** in member strings. Strings such as `7 ELEVEN INC` and `710 PARTNERS` do not meet the test
(no lexicon street token) and remain available.

## 6. Output schema

`ownership_clusters.csv` has 18 columns: `cluster_id`, `mechanism`, `cluster_key`, `member_strings`
(semicolon-separated, sorted), `member_string_count`, `pin_count`, `member_pins` (semicolon-separated,
sorted), `assessment_year`, `assessed_total`, `assessed_value_stage`, `mailed_total`, `certified_total`,
`board_total`, `pins_with_assessment`, `source_rows`, `first_year`, `last_year`,
`street_artifact_exclusion`. All 5,086 data rows were independently re-read and checked.

## 7. Assessed total (latest year) — measured and declared

- R6 (`verified/stage-5/R6-assessed-values.csv`) year set measured: 2022-2026; latest = **2026**.
  R6 total rows 503,941; 2026 rows 100,607. Derived `pin10 = pin[:10]` per the charge (R6 pins carry
  no dashes); filtered to the 5,137-pin universe: **5,033 pin10 in 2026**, 17,771 pin14 rows.
- GRAIN RULE inherited: values computed per pin14 and summed per pin10-year. 2026 R6 groups:
  21,515 pin10-year groups with >1 pin14, max 1,686 rows.
- Fallback measured and declared: `board_tot` is present as a column but **blank on all 100,607
  2026 rows** (2022-2025 are filled). `assessed_total` therefore uses certified value where board is
  absent; `assessed_value_stage` = `CERTIFIED` on 5,033 clusters and `NONE` on 53 clusters with no
  2026 R6 row. No averaging and no synthetic value was substituted. Totals are sums over the
  cluster's member PINs; 133 clusters have partial assessment coverage (some member PINs absent from
  2026 R6) and `pins_with_assessment` records the count.

## 8. Falsifier and guardrail checks

- Unlabeled clusters: **0** (all 5,086 rows carry one of the two mechanism labels).
- Exact-key membership: **0** failures. Every `CLUSTER-BY-MAIL` member string was re-checked against
  the owner-year row pairs for that exact mail key; every `CLUSTER-BY-NAME` member set is exactly its
  key and its PINs are re-checked against that exact owner string.
- Street-artifact cluster members: **0** (§5).
- Count columns: **0** mismatches between `member_string_count` / `pin_count` and the semicolon lists.
- Facts-only fixed-string list (charge-inline, not requoted here): **0** hits in the CSV and **0**
  hits in this file, case-insensitive.
- No source file was edited; no file outside the two named outputs was written; no git operation run.

## 9. AMBIGUITIES (both readings + reading taken)

1. **Exact identity.** Reading A: strict byte equality. Reading B: equality after trim + collapse
   internal whitespace + uppercase, no punctuation removal or similarity (inherited). Reading taken: B;
   raw forms remain in the D1 table for byte-level review.
2. **Time scope.** Reading A: latest-year snapshot only. Reading B: all-years union from the D1 table.
   Reading taken: B, per the charge's "all-years owner data"; `first_year` / `last_year` are recorded.
3. **Mail-group inclusion.** Reading A: every non-blank mail key, even a single owner on one PIN.
   Reading B: only groups with >=2 distinct owner strings or >=2 distinct PINs. Reading taken: B;
   42,928 singleton groups are counted, not silently merged.
4. **Name-group inclusion.** Reading A: every owner string, including single-PIN owners. Reading B:
   only owner strings spanning >=2 PINs. Reading taken: B; 36,831 single-PIN groups counted.
5. **Artifact rule shape.** Reading A: a fixed list of street names. Reading B: a lexicon derived from
   frozen property addresses plus a numeric-prefix test. Reading taken: B; threshold >=5 distinct PINs
   is declared, and both readings would miss street names absent from the local address field.
6. **Artifact test scope.** Reading A: apply only to owner strings (the charge's wording). Reading B:
   also apply to mail keys that are themselves address fragments. Reading taken: B, to satisfy the
   zero-false-positive acceptance check; 798 mail keys excluded on that basis.
7. **Latest-year assessed value.** Reading A: board value (final stage). Reading B: certified value
   when board is blank. Reading taken: B with a declared stage column; 2026 board is blank on every
   R6 row, so no board-only total could be computed for the latest year.
8. **Generic placeholder strings** (e.g. `EXEMPT`, the two `TAX... OF` forms). Reading A: drop as
   non-owner placeholders. Reading B: retain as exact strings with the mechanism label. Reading taken:
   B; this seat's mandated exclusion class is the street-artifact class only. Four such exact keys
   appear in the top-10; no attribution is made.
9. **Assessment coverage.** Reading A: carry each PIN's own latest year. Reading B: global latest year
   in R6 with absent PINs recorded as uncovered. Reading taken: B; 53 clusters have no covered PIN,
   133 are partial.
10. **pin10 derivation.** Reading A: derive from SLICE-B's `pin14`. Reading B: use D1's native `pin10`
    for owner-year rows and the charge's `pin[:10]` rule for R6. Reading taken: B (D1 verified
    `pin14[:10] == pin10` on all source rows).

## 10. Declared gaps / limits (not resolved silently)

1. Assessor owner strings are truncated to 20 characters (charge DEFECT LEDGER D2); exact-match
   clusters may hold fragments of one real owner. Not repaired.
2. No street-address clustering is held or attempted; only exact name and exact mail keys.
3. All-years union can pair an owner string with a PIN from different years; the output carries year
   bounds but not a year-by-year membership table.
4. 2026 board assessment values are absent from R6; assessed totals for the latest year are certified
   stage and labeled per row.
5. Four placeholder `pin10` values absent from SLICE-B (D1 §3) remain absent from these clusters.
6. HISTVAL carries no owner names (D1 §5) and was not used as a clustering source.

## 11. HANDOFF

| artifact | path | sha256 | rows |
|---|---|---|---|
| ownership clusters | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/ownership_clusters.csv` | 3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467 | 5,086 data rows (18 columns) |
| close file | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D2.md` | (this file; gate recomputes) | n/a |

Inherited input for downstream seats: `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/owner_year.csv`
(D1 handoff sha `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392`, 407,797 data rows).
Cluster keys join to D1's normalized `mail_name` / `owner_name`; member PINs are `pin10`.
No cost figures written by this seat.
