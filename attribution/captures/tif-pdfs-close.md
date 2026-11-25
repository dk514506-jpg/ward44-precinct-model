# CLOSE — CHARGE-ATTR-CAP-TIF-PDFS-v1 (targeted TIF attachment PDF capture + text)

Seat executed 2026-11-25. Working dir `/home/greenknight/ward44-model`. Pure capture,
download lane. No git commits; no deletions; no writes outside `attribution/captures/`
(plus the source-manifest append).

---

## 1. SELECTED-RECORD LIST + DERIVATION (first, per charge)

Selection rule (MECHANICAL, reproduced from the charge): from `dealings_map.csv`
take rows where `address_parse_ok` is true AND the extracted address triple matches a
cluster address (triple match against `cluster_portfolio.csv` address keys parsed to the
same triple shape, per LAWSON-RECORD R2's normalization map). For each matched
`recordNumber`, download attachments listed for it in `e6-attachment-links.csv`.

R2 normalization was reproduced verbatim from
`attribution/analysis/lawson-record/build_lawson_record.py` (R2_SUFFIX_MAP, R2_DIR_MAP,
R2_RE, `r2_triples`/`r2_first_triple`). Cluster address triples were parsed from the
street segment (text before the first `|`) of each `address_key`.

Printed derivation:

| stage | count |
|---|---|
| dealings_map rows (total) | 367 |
| `address_parse_ok == 1` | 18 |
| distinct cluster address triples (of 4,042 cluster rows) | 2,605 |
| **STAGE 1** — parse_ok AND cluster-triple match | **1** |
| **STAGE 2** — that record has rows in `e6-attachment-links.csv` | **0** |
| **FINAL SELECTED PDF TARGETS** | **0** |

Stage-1 matched record:
- `O2024-0009328` — "Loading/Standing/Tow Zone(s) at 1050 W Waveland Ave" —
  extracted_address `1050 W WAVELAND AVE` → triple `('1050','W','waveland','AVE')`.
  Cluster evidence: `cluster_portfolio.csv` row
  `1050 W WAVELAND AVE|CHICAGO|60613` (owners: 1120 NEWPORT LLC; LAWRENCE ROSENBLUM;
  ROSS GOODWIN; pin10_count 1; first 1999, last 2026; street_pattern_flag STREET).
- Stage 2: `O2024-0009328` is ABSENT from `e6-attachment-links.csv`
  (grep -c "O2024-0009328" = 0). No attachment rows → nothing to download for it.

All 18 `address_parse_ok` recordNumbers printed for audit (none appear in the
318 distinct E6 attachment recordNumbers; `dealings_map.attachment_link_count` = 0
for every one of them, consistent with the source link file):

```
O2023-0001690  3737 N CLARK ST       ('3737','N','clark','ST')        nomatch
O2023-2074     3737 N CLARK ST       ('3737','N','clark','ST')        nomatch
O2024-0008697  438 W DIVERSEY PKWY   ('438','W','diversey','PKWY')    nomatch
O2024-0009328  1050 W WAVELAND AVE   ('1050','W','waveland','AVE')    MATCH (0 attachments)
O2024-0009813  3602 N LAKEWOOD AVE   ('3602','N','lakewood','AVE')     nomatch
O2024-0010382  1100 W EDDY ST        ('1100','W','eddy','ST')         nomatch
O2024-0010481  1100 W CORNELIA AVE   ('1100','W','cornelia','AVE')    nomatch
O2024-0011384  644 W DIVERSEY PKWY   ('644','W','diversey','PKWY')    nomatch
O2024-0011972  2808 N HALSTED ST     ('2808','N','halsted','ST')      nomatch
O2024-0012127  534 W STRATFORD PL    ('534','W','stratford','PL')     nomatch
O2024-0012128  535 W CORNELIA AVE    ('535','W','cornelia','AVE')     nomatch
O2024-0013834  3110 N SHEFFIELD AVE  ('3110','N','sheffield','AVE')   nomatch
O2026-0027774  835 W ADDISON ST      ('835','W','addison','ST')       nomatch
Or2024-0008870 2845 N SHERIDAN RD    ('2845','N','sheridan','RD')     nomatch
Or2024-0008999 2845 N SHERIDAN RD    ('2845','N','sheridan','RD')     nomatch
Or2024-0009006 900 W NELSON ST       ('900','W','nelson','ST')        nomatch
Or2024-0009007 900 W NELSON ST       ('900','W','nelson','ST')        nomatch
Or2024-0013692 3101 N CLARK ST       ('3101','N','clark','ST')        nomatch
```

**Selected record list = empty. 0 PDF targets.** No download was issued because the
selection produced no `(recordNumber, e6 attachment)` pairs.

---

## 2. A0 BASELINE

### Precondition verification (hard)
- File: `attribution/analysis/lawson-record/dealings_map.csv` — EXISTS.
- sha256 = `dfe432ed09bc043a6b42ecd9adc8b7f44bb56d129e27f9bbe98efecb192ba5f4`.
- Gated close `close-lawson-record.md` line 13 records the same value
  `dfe432ed09bc043a6b42ecd9adc8b7f44bb56d129e27f9bbe98efecb192ba5f4`.
- **PRECONDITION SATISFIED** (exists AND sha matches).

### git HEAD
```
0554b184ab47432abf828128f3cfbb115c2b2546
```

### git status --short (at A0)
```
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-TIFPDF.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

---

## 3. CAPTURE EXECUTION

- Downloads attempted: 0 (selection empty).
- Files written to `attribution/captures/tif-pdfs/`: 0.
- `%PDF` verification: n/a (no bytes fetched).
- Retry ladder (15s / 60s): not exercised (0 attempts).
- Text extraction: 0 files to extract → `attribution/captures/tif-pdfs-text/` empty (0 files).
- PDF tooling check (informational, gates nothing at 0 files): `pdftotext` NOT FOUND;
  `pypdf` NOT INSTALLED. With 0 PDFs there were 0 extraction attempts, so no
  kind=NOTOOL records and no online-service substitution (per spec 6). Flagging the
  tooling absence for any future run that does select PDFs.
- PIN census: 0 rows (see §4).

---

## 4. CENSUS

- PIN census file: `attribution/captures/tif-pdfs-pins.csv`
  - sha256 = `0b0374e27e1bb34d530eed95348e07465c29fc5597129662c68bf313c27f0018`
  - rows (excluding header) = 0.
- Text dir `attribution/captures/tif-pdfs-text/` aggregate:
  - file_count = 0, total_bytes = 0
  - aggregate sha (sha256 over sorted "<sha256>  <relpath>" lines; empty input) =
    `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- PDF count by kind: OK = 0, BADRESPONSE = 0, FAILED = 0.
- PIN match counts by pattern: `\d{2}-\d{2}-\d{3}-\d{3}` = 0; bare `\d{14}` = 0.
- Distinct normalized_pin14 (informational) = 0.
- Cap: 100 PDFs; used 0. Cap respected.

Source manifest row appended: `attribution/captures/tifpdfs-source-manifest.csv`
(slice_id `TIFPDF-CAP`, scope `ELMS-ATTACHMENTS`).

---

## 5. MEASURED FINDING (reported, not acted on)

The mechanical selection connects zero recordNumbers to E6 attachment rows. The 18
`address_parse_ok` matters are Lawson's local sponsored matters (loading/standing/tow
zones and signboard permits at addresses such as 3737 N Clark, 438 W Diversey, 835 W
Addison); the only one landing inside the cluster portfolio (`O2024-0009328`, 1050 W
Waveland) has no attachment rows in `e6-attachment-links.csv`. None of the 18
`address_parse_ok` recordNumbers is among the 318 distinct E6 redevelopment-agreement
recordNumbers. This is the same structural non-overlap recorded by the LAWSON-RECORD
gate (E6∩E7-sponsored recordNumber intersection = 0), now measured on the attachment
side. No PDF bytes have been fetched by this seat; no attachments were available to
fetch for the selected population.

---

## 6. CHECKPOINT BLOCKS

Checkpoints are specified every 20 PDFs. Downloaded = 0, so no 20-PDF checkpoint block
was reached. T1 lines: `usage-turns:` and `usage-estimate:` are recorded in the lane log
(`logs/CAP-TIFPDF.log`). Burn-rate CAP-BREACH-STOP not triggered (0 downloads ≪ 100).

---

## 7. ACCEPTANCE VERDICT

**DECLARED-GAP**

The capture machinery executed cleanly over an empty target set (0 selected → 0
downloaded → 0 BADRESPONSE/FAILED → empty PIN census → cap respected), but the
charge's pinned expectation (downloadable blob PDF attachments for Lawson-address-
matched records) is unmet because the mechanical selection yields no
`(recordNumber, e6 attachment)` pairs. Declared as a gap, not a defect: the selection
rule was executed verbatim and the empty result is a measured finding (§5), consistent
with the LAWSON-RECORD gate's E6∩Lawson-sponsored intersection = 0.

CLOSE-tif-pdfs DECLARED-GAP 2026-11-25.
