# close-D1.md — MICRO-SEAT D1 (G0 + G1)

- Todo: D1 (verbatim brief at `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/briefs/D-D1-brief.md`).
- Contract: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (THE CHARGE WINS).
- Model: tencent/hy4-flash (cmd/GOAT). Date: 2026-11-24.
- Writable scope: only `owner_year.csv` and this file under `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`.
  No git write; no deletion; no cost figures.
- Prior close files in this directory: none at D1 start (only `briefs/`). Inherited definitions come from the charge
  (KEY-DERIVATION, GRAIN, de-dup key) and from `/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/close-b.md` §3
  (EXACT = strip + collapse internal whitespace + uppercase; no punctuation removal, token reordering or similarity).

## 1. Per-task status vs success criteria

| task | status | evidence |
|---|---|---|
| G0 INVENTORY VERIFICATION — all 12 frozen inputs verified first action (charge A0) | **DONE** | §2: 12-line table, 12/12 MATCH, 0 MISMATCH. No input skipped; no work preceded verification. |
| G1 OWNER-YEAR TABLE from SLICE-B, all years (charge A1) | **DONE** | `owner_year.csv`, 407,797 data rows, 28 years 1999-2026. §3. |
| Duplicate policy declared; de-dup on (pin10, year, owner_name) per GRAIN RULE | **DONE** | §4. Co-owners retained; no silent collapse of `(pin10, year)`. |
| HISTVAL owner-name presence/absence stated with evidence; exclusion from clustering declared | **DONE** | §5: no owner-name field in either HISTVAL file; both excluded from clustering. |
| pin10 coverage printed | **DONE** | §3: 5,133 of 5,137 universe pin10; 0 out-of-universe source rows. |
| Facts-only grep (charge-inline fixed-string list, zero hits) on both outputs | **DONE** | §8: 0 hits. |
| G2-G7 | **NOT ATTEMPTED** | Other seats' scope (D2-D5, D9). |

## 2. G0 — 12-line frozen-input sha table (first action)

Expected values: charge pins for `w44_parcels_stage8.csv` and `R6-assessed-values.csv`;
`dossier-2e/slices/REFERENCE-MANIFEST-2e.csv` (SLICE-A/B, historical, tax-sale);
`h-histval/source_manifest_histval.csv` (both HISTVAL files);
`i-appeals/source_manifest_appeals.csv` (both decision files);
`a-census/close-a.md` §8 (roster); `b-crossmatch/close-b.md` §13 (donor hits).
Basenames below are unique; full relative paths are in the charge's frozen-inputs table.
Measured with hashlib.sha256, 1 MiB chunks, `/home/greenknight/miniconda/bin/python`.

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
An earlier shell pass misparsed tab-separated fields under `sh` and printed false MISMATCH lines; that pass was
discarded before any build step and is superseded by the Python measurement above (all 12 MATCH).

## 3. G1 — owner-year table (measured)

- Source: `/home/greenknight/ward44-model/dossier-2e/slices/slice-b-parcel-addresses.csv`, read in five 100,000-row
  chunks with pandas (`dtype=str`, `keep_default_na=False`); 457,565 data rows read.
- Source schema (measured header): `pin,pin10,year,owner_address_name,mail_address_name,prop_address_full,row_id`.
  pin10 is native; `pin14[:10] == pin10` on all 457,565 rows (0 mismatches); 0 rows outside the 5,137-pin universe.
- Output: `owner_year.csv`, **407,797 data rows** (407,798 physical lines including header), 14 columns.
- Years: **28**, 1999 through 2026, no gaps. Source rows per year:
  1999=11,869; 2000=12,254; 2001=12,642; 2002=13,076; 2003=13,340; 2004=13,703; 2005=14,058; 2006=14,939;
  2007=15,595; 2008=16,369; 2009=16,706; 2010=17,204; 2011=17,339; 2012=17,387; 2013=17,587; 2014=17,736;
  2015=17,803; 2016=17,848; 2017=17,940; 2018=18,029; 2019=18,107; 2020=18,150; 2021=18,187; 2022=18,076;
  2023=18,040; 2024=18,023; 2025=17,787; 2026=17,771.
- pin10 coverage: **5,133 distinct** in output (same 5,133 in source) of 5,137 universe pins from
  `/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv`. Absent from SLICE-B: `1420999001`, `1421999001`,
  `1428999001`, `1429999001` — the four `*999-001` placeholder pins declared in `h-histval/census_histval.md` §3;
  legitimate source absence, not backfilled.
- Name shape: 39,210 distinct normalized owner strings; 47,125 distinct normalized non-blank mail strings.
  23 output rows carry `owner_name_status=BLANK` (152 blank-owner source rows collapsed); 6,186 output rows carry
  `mail_name_status=BLANK` (6,427 blank-mail source rows). Blank-name rows are retained with status flags;
  any exclusion from clustering is D2's labeled decision, not a silent drop here.
- Output columns: `pin10,year,owner_name,mail_name,owner_name_raw,mail_name_raw,owner_name_status,mail_name_status,
  pin14_count,source_rows,mail_name_variants,first_row_id,property_address,source_file`.
  `owner_name`/`mail_name` are normalized (strip + collapse internal whitespace + uppercase, inherited);
  `*_raw` preserve the source bytes; `source_file` = `slice-b-parcel-addresses.csv` for every row.

## 4. Duplicate policy (declared; inherited key)

- Key: **(pin10, year, owner_name)** exactly as the charge's KEY-DERIVATION/GRAIN RULE specifies, with owner_name
  in its normalized form. Collapsing `(pin10, year)` alone is not used: 23,644 `(pin10, year)` groups carry more than
  one distinct owner string and all remain separate rows (charge example `1420118044`/`2018` retains **24** owner rows).
- 457,565 source rows -> 407,797 key rows: **49,768 duplicate rows collapsed**. 33,719 keys had multiplicity > 1
  (max 327); every one of those keys spans >1 distinct pin14 (condo-unit grain), consistent with the GRAIN RULE.
- Representative choice: for each key the row with the lexicographically smallest `row_id` supplies `owner_name_raw`,
  `mail_name_raw` and `property_address`; `mail_name` is the lexicographically first non-blank distinct normalized
  mail variant (7 keys needed this repair because their smallest-row_id mail was blank). All distinct normalized mail
  variants are preserved verbatim in `mail_name_variants` (semicolon-separated, sorted); 1,234 keys carry >1 variant.
  `source_rows` = source multiplicity; `pin14_count` = distinct pin14 under the key. No source file was edited.
- Invariants checked after write: 0 duplicate keys; `mail_name` always a member of its `mail_name_variants`;
  all pin10 in universe; all years in 1999-2026; `source_rows >= 1`; `pin14_count >= 1`.
  A second implementation (stdlib `csv`, no pandas) re-read the file: 407,797 rows, 407,797 distinct keys,
  sha256 identical to the handoff value.

## 5. HISTVAL owner-name evidence and clustering exclusion

- `histval-uzyt-m557.csv` header measured at disk (20 fields): `pin10,pin,year,class,township_code,township_name,nbhd,
  mailed_bldg,mailed_land,mailed_tot,mailed_hie,certified_bldg,certified_land,certified_tot,certified_hie,
  board_bldg,board_land,board_tot,board_hie,row_id`. The only `*_name` field is `township_name` (value `Lake View`),
  a geography label. No owner, mail, name-of-record or party field exists.
- `histval-tnes-dgyi.csv` header measured at disk (16 fields): `pin10,pin,year,class,town,town_name,nbhd,tax_code,
  first_pass,ccao_certified,bor_result,ccao_appealed,ccao_num_reviewed,ccao_changed,bor_appealed,bor_changed`.
  The only `*_name` field is `town_name` (value `Lake View`), a geography label. No owner or party field exists.
- `h-histval/source_manifest_histval.csv` field lists for both datasets reproduce those headers exactly, and
  `h-histval/census_histval.md` documents the same schemas.
- Conclusion: **HISTVAL (both files) carries NO owner names**. They are **EXCLUDED from clustering**; owner names come
  from SLICE-B only, as the charge directs. The files remain frozen inputs for G3/G6 (assessed values/class), which
  is a different use and not performed by D1.

## 6. Declared gaps / limits (not resolved silently)

1. Four placeholder pin10s have no SLICE-B rows (§3); no synthetic rows added.
2. Owner strings are truncated to 20 characters by the assessor (charge DEFECT LEDGER D2); distinct normalized strings
   may be fragments of one real owner. Exact-match rule stands; fragmentation is a declared limitation.
3. Blank owner/mail names are flagged, not dropped; clustering exclusion for them belongs to D2's labeled rule.
4. 1,234 keys have >1 mail variant; the representative choice is declared in §4 and all variants are retained.
5. HISTVAL has no owner names (§5); no owner attribution is derived from assessed-value files.

## 7. AMBIGUITIES (both readings + reading taken)

1. **"Exact" name identity.** Reading A: strict byte equality. Reading B: equality after trim + collapse internal
   whitespace + uppercase, no punctuation removal or similarity (inherited from `close-b.md` §3). Reading taken: B;
   raw strings retained in `*_raw` so strict-byte review remains possible. Strict-byte-only de-dup would split keys
   differing only in case/spacing, contrary to the inherited exact-match convention.
2. **Dedup key form.** Reading A: key on raw owner string. Reading B: key on normalized owner string. Reading taken:
   B, consistent with ambiguity 1 and the charge's (pin10, year, owner_name) grain; raw preserved.
3. **Representative mail name under multiplicity.** Reading A: take the smallest-row_id row mail even if blank.
   Reading B: take the first non-blank distinct variant. Reading taken: B (7 keys affected); all variants survive in
   `mail_name_variants` and the smallest-row_id raw mail survives in `mail_name_raw`.
4. **Blank-owner rows.** Reading A: drop them (no owner to cluster). Reading B: retain with `owner_name_status=BLANK`.
   Reading taken: B, since G1 is a complete owner-year table and D2 owns labeled exclusions.
5. **"HISTVAL/tnes where they carry owner-class columns."** Reading A: "owner-class" means a class-code field, so
   include them. Reading B: it means a field naming an owner/party, which the measured headers lack. Reading taken:
   B; both files excluded from clustering (§5). Their `class` fields are numeric/assessment classes, not owner names.
6. **"All years."** Reading A: only years needed for G3 (1999-2026). Reading B: every year present in SLICE-B.
   Reading taken: B; measured set is 1999-2026 with all 28 years present.
7. **pin10 source.** Reading A: derive pin10 from pin14 with `pin.replace('-','')[:10]`. Reading B: use SLICE-B's
   native pin10 column. Reading taken: B for SLICE-B (it carries pin10 natively), with equality to `pin14[:10]`
   verified on all 457,565 rows; the derivation rule remains binding on R6/SLICE-A/Assessor files in later goals.

## 8. Facts-only guardrail

Both outputs scanned case-insensitively for the charge's fixed-string list
(the charge-inline 14-term list, NOT requoted here so this file stays
grep-clean): **0 hits** in `owner_year.csv` and **0 hits** in this file.
No characterization of any person, firm or government body appears; all entries are source names and counts.
ORCHESTRATOR RESCUE 2026-11-24: the seat hit its turn cap (exit 8) while
self-checking exactly this issue; the orchestrator completed the interrupted
leg by removing the verbatim list quotation from this section (Seat-B
stem-enumeration contamination class, 2 self-referential hits) and re-running
the scan: 0 hits on both files. The CSV itself was untouched (sha verified).

## 9. HANDOFF

| artifact | path | sha256 | rows |
|---|---|---|---|
| owner-year table | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/owner_year.csv` | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | 407,797 data rows |
| close file | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D1.md` | (this file; gate recomputes) | n/a |

Downstream inheritance for D2: use `owner_name`/`mail_name` (normalized exact) with `*_raw` for byte-level review;
skip `owner_name_status=BLANK` only by an explicitly labeled exclusion rule; de-dup key is (pin10, year, owner_name);
HISTVAL is not a name source. No cost figures written by this seat.
