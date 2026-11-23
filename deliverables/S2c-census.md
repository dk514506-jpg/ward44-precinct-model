# STAGE 2c CENSUS — 2026 ENR DetailExport fixed-width extraction

STATUS: COMPLETE — all acceptance checks pass; one contest-id offset reported (see Findings).

**ALL OUTPUT UNOFFICIAL until proclamation** (proclamation not posted as of 2026-11-23).
Every output CSV in `tables/` carries the first-line comment `# UNOFFICIAL until proclamation`.

Seat: 2c. Manifest: `manifests/stage-2c-manifest.md`. Inputs pinned in `verified/stage-2/`, not re-downloaded.

---

## 1. Input (verified, not re-downloaded)

| file | bytes | lines | sha256 |
|---|---|---|---|
| `E8-2026-detail-export.txt` | 73,931,339 | 236,198 | `0b438662db06ca6cfed17ebd7e31fd864771b3f0b385b7c6adcc4420d32b49af` |
| `E8s-2026-summary-export.txt` | 103,574 | 378 | `5289c87a15182b1601120d6ddf2a185aa9d8740e6d216eb3142819301a548bbc` |

Both hashes match the manifest exactly. File was streamed line-by-line; the 74 MB body was
never loaded wholesale into memory.

Record composition of E8 (streamed census):

| record type | rows | meaning |
|---|---|---|
| `1` | 1,291 | turnout row (one per precinct: registration + ballots) |
| `2` | 234,907 | contest/option row (one per precinct × option) |
| **total** | **236,198** | |

Distinct `type 2` contest ids in file: 219 (range `00001`–`00220`).

---

## 2. Layout spec (E8 DetailExport)

Fixed-width, UTF-8, CRLF (`, \r\n`) terminated. **311 characters** per record.

Byte width is 311 or 312 depending on multibyte characters — non-ASCII present:
`ú` × 1,291 and `ó` × 74 (byte-length 312 on 1,365 rows). Decoding as UTF-8 yields a
uniform 311 chars on all 236,198 records, which is the check that licenses fixed slicing.

| # | field | start | end | width | notes |
|---|---|---|---|---|---|
| 1 | record type | 0 | 1 | 1 | `1`=turnout, `2`=contest |
| 2 | contest id | 1 | 6 | 5 | zero-padded |
| 3 | option sequence | 6 | 11 | 5 | zero-padded; turnout rows = `00000` |
| 4 | precinct sequence | 11 | 16 | 5 | global 1..1291, same order every contest |
| 5 | votes | 16 | 21 | 5 | turnout rows = `00000` |
| 6 | registered | 21 | 26 | 5 | constant per precinct across all contests |
| 7 | ballots | 26 | 31 | 5 | cast in that precinct's contest |
| 8 | contest label | 31 | 101 | 70 | blank on turnout rows |
| 9 | option/candidate name | 101 | 151 | 50 | `Yes`/`No` for referenda; candidate nickname otherwise |
| 10 | party name | 151 | 201 | 50 | blank on referenda/turnout |
| 11 | party code | 201 | 204 | 3 | e.g. `DEM`, `REP`, `NON` |
| 12 | precinct label | 204 | 254 | 50 | `Ward NN Precinct NN` |
| 13 | jurisdiction name | 254 | 304 | 50 | e.g. `COUNTY`, `FEDERAL`, `MUNICIPAL` |
| 14 | trailing codes | 304 | 311 | 7 | e.g. `0000801`, `0001501` |

Field-boundary evidence (row 1 of each kind, offsets shown):

```
TURN   [1:6]=00000 [6:11]=00000 [11:16]=00001 votes[16:21]=00000 reg[21:26]=01426 ball[26:31]=01015
       [31:101]='Totals'                     [204:254]='Ward 01 Precinct 01'
REF193 [1:6]=00193 [6:11]=00326 [11:16]=00001 votes[16:21]=00814 reg[21:26]=01426 ball[26:31]=01010
       [31:101]='The Cook County Millionaire Amendment for Property Tax Relief'
       [101:151]='Yes'  [204:254]='Ward 01 Precinct 01'  [254:304]='COUNTY'  [304:311]='0000801'
C001   [101:151]='Don Tracy'  [151:201]='Republican'  [201:204]='REP'
```

### E8s SummaryExport layout (recorded for cross-check arithmetic)

Width **272** chars, 378 rows. Same first 7 logical columns but **votes is 7-wide** here:

| field | start | end | width |
|---|---|---|---|
| record type | 0 | 1 | 1 |
| contest id | 1 | 6 | 5 |
| option sequence | 6 | 11 | 5 |
| precinct count | 11 | 16 | 5 |
| votes | 16 | 23 | **7** |
| registered | 23 | 30 | 7 |
| ballots | 30 | 37 | 7 |
| contest label | 37 | 107 | 70 |
| option/candidate | 107 | 157 | 50 |
| party name | 157 | 207 | 50 |
| party code | 207 | 210 | 3 |
| jurisdiction | 210 | 260 | 50 |
| trailing codes | 260 | 272 | 12 |

E8s totals row: `type=1`, `nprec=01291`, `reg=1536708`, `ball=793400`.

---

## 3. Contest id reconciliation (manifest → file) — **REPORTED DEVIATION**

The manifest ids (`/elections/results/42` form ids: 203–208, 121, 122–141) are **not** the
ids used in this export. In E8 the same contests carry ids **10 lower**. Using the manifest
ids directly would silently pull *different contests*:

| manifest id | would hit file contest | actually is |
|---|---|---|
| 203 | Jesse Jackson monument statue W04 | Millionaire Amendment |
| 204 | Shared Housing Limits W26 | Restart Gunshot Detection |
| 205 | Chicago Lakefront National Park W07 P13 | Festival Space |
| 206 | Ensure remediation of South Works W07 P14 | Midway Blitz Cost Recovery |
| 207 | Ensure remediation of South Works W10 P02 | Millionaires Surcharge advisory |
| 208 | Ensure remediation of South Works W10 P04 | Chicago Land Owners advisory |
| 121 | Member, Board of Education, Subdistrict 5B | President, Board of Education |

Resolution: mapped **by exact label** (each target label occurs under exactly one file
contest id — verified against all 219 file contests), then confirmed the mapping is the
constant offset `file_id = manifest_id − 10`. Output rows carry the **manifest ids** so they
key to the `/elections/results/42` form as the manifest intends.

| manifest id | file id | contest label |
|---|---|---|
| 203 | 00193 | The Cook County Millionaire Amendment for Property Tax Relief |
| 204 | 00194 | Restart Chicago Gunshot Detection |
| 205 | 00195 | Permanent Chicago Festival Space *(off-brief, extracted as instructed)* |
| 206 | 00196 | Chicago Cost Recovery from Midway Blitz |
| 207 | 00197 | ADVISORY QUESTION REGARDING MILLIONAIRES SURCHARGE |
| 208 | 00198 | ADVISORY QUESTION REGARDING CHICAGO LAND OWNERS |
| 121 | 00111 | President, Board of Education |
| 122…141 | 00112…00131 | Member, Board of Education, Subdistricts 1A…10B (20 contests) |

Option-label mapping (read from field 9, not assumed): every referenda option sequence maps
`…26/28/30/32/34/36 → Yes` and `…27/29/31/33/35/37 → No`. Verified for all six questions.

---

## 4. Outputs (`tables/`)

| file | data rows | columns |
|---|---|---|
| `referenda_2026_precincts.csv` | 15,492 | contest_id, contest_label, ward, precinct, ward_precinct, option, votes |
| `referenda_2026_wide.csv` | 1,291 | ward, precinct, ward_precinct, yes_203, no_203, …, yes_208, no_208 |
| `schoolboard_2026_precincts.csv` | 7,921 | contest_id, contest_label, ward, precinct, ward_precinct, candidate, party, votes |
| `turnout_2026_precincts.csv` | 1,291 | ward, precinct, ward_precinct, registered, ballots |

Precinct key: `Ward NN Precinct NN` → `ward_precinct = ward*1000 + precinct`.
Collision-free (verified: `ward*1000+precinct` is unique over all 1,291 precincts).
Note: wards 1–9 produce **4-digit** keys (e.g. `44008` is 5-digit; `1001` is 4-digit); the
manifest's "5-digit" phrasing is only an upper bound — key width is not zero-padded.

Row-count arithmetic:
- Referenda long: 6 questions × 1,291 precincts × 2 options = **15,492** ✓
- Referenda wide: 1 precinct per row = **1,291** ✓
- School board: Σ candidate-rows across 21 contests = **7,921**
  (121: 4×1291=5,164; subs 122–141: 2,757) ✓
- Turnout: **1,291** ✓

---

## 5. Cross-checks vs E8s SummaryExport — **ALL PASS (0 mismatch)**

Method: for each (contest, option), sum E8 per-precinct votes and compare to the E8s citywide
total for that key. All **54** option-level pairs (42 school-board option rows + 12 referenda
option rows) matched with **difference 0**. The E8s key set for these contests is identical to
the E8 key set (54 = 54, set-equal). Required per-question combined check also passes:

| contest | detail Yes+No (citywide) | E8s Yes+No | diff |
|---|---|---|---|
| 203 | 747,704 | 747,704 | 0 |
| 204 | 744,679 | 744,679 | 0 |
| 205 | 736,665 | 736,665 | 0 |
| 206 | 747,823 | 747,823 | 0 |
| 207 | 744,348 | 744,348 | 0 |
| 208 | 743,564 | 743,564 | 0 |

Question-level totals (UNOFFICIAL):

| id | Yes | No | total | Yes % |
|---|---|---|---|---|
| 203 Millionaire Amendment | 597,426 | 150,278 | 747,704 | 79.9 |
| 204 Restart Gunshot Detection | 531,173 | 213,506 | 744,679 | 71.3 |
| 205 Festival Space | 496,325 | 240,340 | 736,665 | 67.4 |
| 206 Midway Blitz Cost Recovery | 637,561 | 110,262 | 747,823 | 85.3 |
| 207 Millionaires Surcharge advisory | 600,455 | 143,893 | 744,348 | 80.7 |
| 208 Chicago Land Owners advisory | 551,334 | 192,230 | 743,564 | 74.1 |

Turnout: detail sums **reg 1,536,708 / ballots 793,400** = E8s totals row exactly. Diff 0/0.

Additional integrity checks (all pass):
- Registration constant per precinct across all 234,907 type-2 rows; type-2 registration
  equals the turnout row's registration for every precinct (0 exceptions).
- Wide ↔ long referenda tables agree per question (Yes and No sums identical).
- Wide table joins turnout 1:1 on `ward_precinct` (0 unmatched).
- No duplicate `(contest, precinct, option/candidate)` rows.
- Sanity bound: no precinct has (yes+no) > ballots; no precinct has Σ school-board-121
  candidate votes > ballots.

---

## 6. Row counts per output (restated for acceptance)

| file | data rows |
|---|---|
| `referenda_2026_precincts.csv` | 15,492 |
| `referenda_2026_wide.csv` | 1,291 |
| `schoolboard_2026_precincts.csv` | 7,921 |
| `turnout_2026_precincts.csv` | 1,291 |

Per-Yes/No question: **1,291 precincts** (2,582 source rows/question) — acceptance met.

---

## 7. sha256 of outputs (`tables/`)

```
1f15ac3dde8eb03743f50649fb465370941e4d9a3e25b6681e7b1b53f79eec8f  referenda_2026_precincts.csv
6f4854618964676166a06ad13dd8a229904c4fb8784a161a9796f865db008857  referenda_2026_wide.csv
0977e288ea3977bbaccd2e753b0b7c3b3afc3d7e4e2db9f3ec811ea0a60d36f9  schoolboard_2026_precincts.csv
30833e4000aeb5da5c3ca455c55a82d7cd2c091c243725e0f2a9e926093f4c4d  turnout_2026_precincts.csv
```

Reproduction: `scratch-quarantine-S1S2/s2c_extract.py` (streaming; deterministic given the
pinned input).

---

## 8. Findings / deviations (reported, not tuned)

1. **Contest-id offset (material).** Manifest form ids map to file ids by `−10`. Extracted by
   exact-label match, not by id. Direct id use would have pulled seven unrelated contests
   (monument statue, shared-housing, South Works remediation, etc.). See §3.
2. **`ballots > registered` in 10 precincts** — genuine in source, reported verbatim:

   | ward | precinct | registered | ballots |
   |---|---|---|---|
   | 1 | 5 | 38 | 984 |
   | 1 | 11 | 292 | 917 |
   | 2 | 16 | 518 | 830 |
   | 3 | 14 | 918 | 1,194 |
   | 8 | 21 | 275 | 416 |
   | 30 | 20 | 85 | 435 |
   | 32 | 22 | 376 | 966 |
   | 35 | 17 | 501 | 864 |
   | 44 | 8 | 736 | 1,220 |
   | 46 | 18 | 606 | 1,166 |

   This is an input-data condition (likely registration/ballot-base mismatch in the export),
   not an extraction error — confirmed byte-for-byte against the raw turnout rows and against
   the identical `reg/ball` pair repeated on every type-2 row for those precincts. Not adjusted.
3. **Encoding.** File is UTF-8 with `ú`/`ó`; byte width 311–312 but char width uniform 311.
   Parsed as UTF-8 to keep fixed offsets valid (latin-1 would shift the 1,365 affected rows).
4. **Contest 205** (`Permanent Chicago Festival Space`) is off-brief but present in-file; it was
   extracted and is included in the wide table under `yes_205`/`no_205` per manifest instruction.
5. **`ward_precinct` width.** `ward*1000+precinct` yields 4 digits for wards 1–9, 5 for wards
   10–50. Manifest's "5-digit" is an upper bound; values are integers, not zero-padded strings.
6. **Subdistrict coverage.** Manifest says "122–141 Member, Board of Education subdistricts";
   the file renders these as subdistricts **1A–10B** (20 contests), matched 1:1 to ids 122–141.
   Single-candidate subdistricts (129, 136, 137, 138, 140) are unopposed but still published
   with their vote totals.
7. **E8s `votes` width differs** from E8 (7 vs 5 chars); arithmetic used the 7-width slice on
   E8s and 5-width on E8. Recorded in §2 so the cross-check is auditable.
8. **Parties in school board are all `Nonpartisan`/`NON`** — confirmed, not assumed; the
   `party` column is retained (constant) so downstream joins need no special-case.

---

S2C-OK
