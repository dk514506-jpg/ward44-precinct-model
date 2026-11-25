# CHARGE-ATTR-CAP-D2-EXTRACT-v1 — Close File (resumed under AMENDMENT-1)

Tool: `/usr/bin/pdftotext` version 24.02.0 (gate-verified present; prior "absent" claim was wrong).

STATUS: **D2-EXTRACT-CLEAN** — see Verdict at bottom.

Charge: D-2 donor-table extraction from the four gated ISBE PDFs (pure capture, local tool only).
This seat resumed under AMENDMENT-1 (cap 15 → 30). The extraction leg (pdftotext → raw text) was
already DONE by the first seat; per the resume contract I sha256-verified the four text files, did
not re-run extraction into the capture dir, then performed parse-spec quote → parser → per-PDF
reconciliation → census → committee-separated CSVs → close.

---

## A0 BASELINE (captured before any action this seat)

### git HEAD
```
0e7ae94d54effd03178ffbe5b7881e20d93bdac8
```

### git status --short (verbatim, full)
```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/analysis/portfolio-geography/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/captures/isbe-d2-close.md
?? attribution/captures/isbe-d2-text/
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
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-D2EXTRACTc.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```
(After A0, one permitted write occurred: the append to `attribution/captures/isbe-source-manifest.csv`
described below. That file will show as modified relative to this baseline.)

### Input sha256 verifications (vs charge A0 census de50bc0)
```
ba3d2589b6c497b3903de90f351015381f408c98f5d766a9fba08792de8ab033  attribution/captures/isbe-filings/38699-2026-04-01_2026-06-30-d2.pdf
da165f876553a0bc381dc6d486e83523bdd9b7249f4f63a62b72e3275d8f8ba0  attribution/captures/isbe-filings/38699-2026-07-01_2026-09-30-d2.pdf
7d6e44fb1e328aeababaa613bd957cc89c97a2a78a2b0cfa0275c6542202c9d7  attribution/captures/isbe-filings/18257-2026-04-01_2026-06-30-d2.pdf
d96376f29766af89907b6dde32d6c64e390a6bd9e8595f5d54a94b7c33aa678a  attribution/captures/isbe-filings/18257-2026-07-01_2026-09-30-d2.pdf
```
All four MATCH the charge prefixes: ba3d2589b6c4 ✓ | da165f876553 ✓ | 7d6e44fb1e32 ✓ | d96376f29766 ✓

### pdftotext availability
```
-rwxr-xr-x 1 root root 47640 Oct 16 06:28 /usr/bin/pdftotext
pdftotext version 24.02.0
```

### RESUME VERIFICATION — four text files sha256 + byte-match to fresh extraction
The first seat's text files were left on disk with no recorded sha baseline. I re-extracted each PDF to
the session scratchpad (verification only; capture-dir files untouched) and byte-compared. All four MATCH
(`cmp` clean), so the extraction leg is confirmed intact and was not re-run into the capture dir.

```
8ee92353ffbff900d2d9e4191b081edd9a9b9992c89ad4e07e47902e4ed36e2b  attribution/captures/isbe-d2-text/18257-2026-04-01_2026-06-30.txt   (match)
370c800754de2134d90481d4c897de72302310f296da2bfa32faf37b378c1203  attribution/captures/isbe-d2-text/18257-2026-07-01_2026-09-30.txt   (match)
b6a1116bd6fc4defeee961caa8d0c6a9b10e407a6d9cb37a374754c583136a5e  attribution/captures/isbe-d2-text/38699-2026-04-01_2026-06-30.txt   (match)
401d2262299a1f04ad5615b5173582895e464b00ff9579b1ca6c5dff46b3751c  attribution/captures/isbe-d2-text/38699-2026-07-01_2026-09-30.txt   (match)
```

---

## PARSE SPEC (quoted verbatim from the PDFs' own column headers, before any row was trusted)

Schedule A, Part 1 (Individual Contributions) header, verbatim from `38699-2026-04-01_2026-06-30.txt`
(lines 84–87; spacing/justification varies slightly page-to-page, wording identical):
```
                                          SCHEDULE A
                                    PART 1: INDIVIDUAL CONTRIBUTIONS
                                            DATE                    AMOUNT OF                AGGRAGATE AMOUNT
              ITEMIZED RECEIPTS           RECEIVED                 EACH RECEIPT           FOR THIS REPORTING PERIOD
```
Note the PDF's own spelling **"AGGRAGATE"** — reproduced here verbatim, not corrected.

Schedule A, Part 2 (Transfers In) header, verbatim (same file, lines 708–711) — recorded for
completeness but **NOT** parsed into the donor table (see rulings):
```
                                              SCHEDULE A
                                             PART 2: TRANSFERS IN
                                                DATE                   AMOUNT OF            AGGRAGATE AMOUNT
                ITEMIZED RECEIPTS             RECEIVED                EACH RECEIPT       FOR THIS REPORTING PERIOD
```

### Parse rulings (applied mechanically, no guessing)
1. **Scope of the donor table** = Schedule A **Part 1 individual contributions only**. Part 2 Transfers In
   are committee-to-committee transfers, not donor receipts; Schedule B expenditures and Schedule C debts
   are out of scope. Their printed totals are quoted below but not merged into any donor CSV.
2. **Blocks never split across pages** (pre-pinned fact, honored): parse per-page blocks directly.
3. A donor block = the non-receipt header lines above one or more receipt lines; a receipt line is
   `DATE  AMOUNT  AGGRAGATE` (regex `\d/\d/\d{4}  $\d[\d,]*.\d{2}  $\d[\d,]*.\d{2}`). Consecutive receipt
   lines under one header are separate rows sharing that donor's name/address/employer/occupation.
4. **Blank lines do not terminate a block.** Two filings (Marsalek, both quarters) place a blank line
   between the redacted address and the receipts; treating blank as a terminator orphaned 3 real rows.
   Blanks are ignored; a new *text* line after receipts starts a new block.
5. **Donor name = first non-employer/occupation header line.** Verified across every Part-1 block in both
   38699 files that donor names are single-line; the only non-address second lines are redactions
   (`Marsalek, Diann` → address `Redaction Requested`; `Gamrath, Rob` → address `One Unlisted`).
6. `Employer:` / `Occupation:` are extracted wherever they appear (often inline on the name/address lines)
   and removed from the name/address text.
7. **Verbatim fields.** Case, punctuation, spacing-within-text, and misspellings preserved as printed
   (e.g. `Restauranter`, `Sports Distrubutors`, `W W Grace St`, `José`). No normalization, no name cleaning.
   Address sub-lines are joined with a single space into `donor_address_verbatim`.
8. `raw_line` = the receipt line byte-for-byte as printed (leading layout spaces retained), newline removed.
9. `parse_ok=0` rows carry `raw_line` verbatim and are counted, never dropped or repaired. **Result: 0 such
   rows** (every receipt line had an identifiable donor block and both money columns).
10. `period` uses the ISO range from the PDF filename (`YYYY-MM-DD_YYYY-MM-DD`); `filer_name_verbatim` is
    the committee name as printed on the page header.

---

## PER-PDF CHECKPOINTS + RECONCILIATION (both figures verbatim, then delta)

### PDF 1 — 38699 / 2026-04-01_2026-06-30 (21 pages, Part 1 on pp. 2–12)
- pages parsed: 21 (Part 1 pages 11); rows: 98; parse_ok=0: 0; rows/page: 2:9;3:9;4:11;5:9;6:9;7:11;8:10;9:10;10:10;11:9;12:1
- parsed contributions sum: **$91,100.00**
- printed Section A line 1a, verbatim:
  ```
       a. Itemized (from Schedule A)                     $        91,100.00
  ```
- printed Part-1 total, verbatim:
  ```
                                                               TOTAL FOR THIS PART:                    $91,100.00
  ```
- delta (parsed − printed): **$0.00** vs 1a | **$0.00** vs Part-1 total → MATCH
- `usage-turns: 5 (self-counted) | usage-estimate: unmetered by host; cap 30 — no CAP-BREACH`

### PDF 2 — 38699 / 2026-07-01_2026-09-30 (19 pages, Part 1 on pp. 2–10)
- pages parsed: 19 (Part 1 pages 9); rows: 89; parse_ok=0: 0; rows/page: 2:10;3:11;4:13;5:10;6:12;7:10;8:10;9:12;10:1
- cumulative for 38699: rows 187; sum $148,600.00
- parsed contributions sum: **$57,500.00**
- printed Section A line 1a, verbatim:
  ```
       a. Itemized (from Schedule A)                     $      57,500.00
  ```
- printed Part-1 total, verbatim:
  ```
                                                              TOTAL FOR THIS PART:                    $57,500.00
  ```
- delta (parsed − printed): **$0.00** vs 1a | **$0.00** vs Part-1 total → MATCH
- `usage-turns: 7 (self-counted) | usage-estimate: unmetered by host; cap 30 — no CAP-BREACH`

### PDF 3 — 18257 / 2026-04-01_2026-06-30 (2 pages)
- pages parsed: 2 (Part 1 pages 0); rows: 0; parse_ok=0: 0
- printed Section A line 1a, verbatim:
  ```
       a. Itemized (from Schedule A)                      $             0.00
  ```
- No Schedule A / Part 1 section exists in this filing; there is no Part-1 total to quote.
- delta (parsed − printed): **$0.00** vs 1a → MATCH (empty table = printed zero)
- Reported, not acted on: the $9,000.00 in this filing is **Schedule C DEBTS AND OBLIGATIONS**
  (`TOTAL FOR THIS PART: $9,000.00`), not a contribution total; not compared, not extracted.
- `usage-turns: 8 (self-counted) | usage-estimate: unmetered by host; cap 30 — no CAP-BREACH`

### PDF 4 — 18257 / 2026-07-01_2026-09-30 (2 pages)
- pages parsed: 2 (Part 1 pages 0); rows: 0; parse_ok=0: 0
- printed Section A line 1a, verbatim:
  ```
       a. Itemized (from Schedule A)                      $             0.00
  ```
- No Schedule A / Part 1 section; no Part-1 total to quote.
- delta (parsed − printed): **$0.00** vs 1a → MATCH
- Same reported-not-acted note: $9,000.00 is Schedule C debt, not contributions.
- `usage-turns: 9 (self-counted) | usage-estimate: unmetered by host; cap 30 — no CAP-BREACH`

### For transparency — Part 2 / Part 8 totals NOT merged into donor CSVs
```
38699 Q2  Part 2 TRANSFERS IN total: $5,250.00   Part 8 EXPENDITURES total: $27,893.63
38699 Q3  Part 2 TRANSFERS IN total: $2,200.00   Part 8 EXPENDITURES total: $44,523.39
```

---

## CENSUS (see `isbe-d2-extract-census.csv` for the machine table)

| committee | period | pdf pages | part1 pages | rows | parse_ok=0 | sum_amount | printed 1a | printed P1 total | delta | distinct donors | distinct employers | employer blank/filled |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 38699 | 2026-04-01_2026-06-30 | 21 | 11 | 98 | 0 | 91100.00 | 91,100.00 | 91,100.00 | 0.00 | 89 | 30 | 56 / 42 |
| 38699 | 2026-07-01_2026-09-30 | 19 | 9 | 89 | 0 | 57500.00 | 57,500.00 | 57,500.00 | 0.00 | 71 | 16 | 67 / 22 |
| 18257 | 2026-04-01_2026-06-30 | 2 | 0 | 0 | 0 | 0.00 | 0.00 | (none) | 0.00 | 0 | 0 | 0 / 0 |
| 18257 | 2026-07-01_2026-09-30 | 2 | 0 | 0 | 0 | 0.00 | 0.00 | (none) | 0.00 | 0 | 0 | 0 / 0 |

38699 combined: 187 contribution rows, $148,600.00, 150 distinct donor-name strings across the two quarters
(89 + 71 per-quarter distinct counts; a name can recur across quarters). 18257: zero contribution rows.

**Committee separation:** `isbe-d2-38699-contributors.csv` contains only committee 38699
("Friends of Bennett Lawson", Chicago); `isbe-d2-18257-contributors.csv` contains only 18257
("Friends for Lawson", Huntley IL — a different Lawson, gate-flagged). Verified: no donor-name overlap;
every row's `committee_id` matches its file. **Unmixed.**

---

## DELIVERABLES + SHA256

```
2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645  attribution/captures/isbe-d2-38699-contributors.csv   (187 data rows + header)
d6f5c28b7f0e3b688d082f2e22554a50db19e0f0760704af89dce2c81b01f7aa  attribution/captures/isbe-d2-18257-contributors.csv   (header only: 0 data rows)
2a43af4e3eefc3431a4db113884329a96eb4aa7f2ad59a1a7c1adce947a7791c  attribution/captures/isbe-d2-extract-census.csv        (4 rows)
8ee92353ffbff900d2d9e4191b081edd9a9b9992c89ad4e07e47902e4ed36e2b  attribution/captures/isbe-d2-text/18257-2026-04-01_2026-06-30.txt
370c800754de2134d90481d4c897de72302310f296da2bfa32faf37b378c1203  attribution/captures/isbe-d2-text/18257-2026-07-01_2026-09-30.txt
b6a1116bd6fc4defeee961caa8d0c6a9b10e407a6d9cb37a374754c583136a5e  attribution/captures/isbe-d2-text/38699-2026-04-01_2026-06-30.txt
401d2262299a1f04ad5615b5173582895e464b00ff9579b1ca6c5dff46b3751c  attribution/captures/isbe-d2-text/38699-2026-07-01_2026-09-30.txt
```
CSV schema (exact, both committee files):
`committee_id,period,filer_name_verbatim,donor_name_verbatim,donor_address_verbatim,employer_verbatim,occupation_verbatim,amount,date_received,aggregate_by_donor,page_no,parse_ok,raw_line`

Fidelity check run this seat: **187/187** 38699 `raw_line` values are exact substrings of their source
text; 187/187 `parse_ok=1`; 0 cross-committee rows. 18257 file is header-only, as the filings contain
no Part-1 receipts.

---

## SOURCE-MANIFEST APPEND (the one permitted write outside the deliverable set)
Appended one row to `attribution/captures/isbe-source-manifest.csv`:
`D2-EXTRACT | SBE-DISCLOSURE-D2 | isbe-d2-contributors | local /usr/bin/pdftotext -layout on 4 gated D-2
PDFs (no network) | Schedule A Part 1 Individual Contributions; per-page blocks; fields verbatim | …fields… |
4 | 2026-11-25T17:59:44Z | isbe-d2-38699-contributors.csv; isbe-d2-18257-contributors.csv;
isbe-d2-extract-census.csv; isbe-d2-text/ (4 .txt) | <csv+census+text shas> | 187`
Existing rows untouched.

---

## SCOPE LIMITS (held)
No donor analysis, no name normalization, no cleaning, no geocoding, no characterization. No join to the
owner universe (later staged analysis). No network probes. No git commits. No deletions. Nothing tidied
outside `attribution/captures/` except the permitted manifest append. Off-manifest finding (18257 = no
Schedule A; $9,000 is Schedule C debt) REPORTED, not acted on.

---

## VERDICT

**D2-EXTRACT-CLEAN.** All four PDFs text-extracted (extraction leg verified byte-identical, not re-run);
PARSE SPEC quoted verbatim from the PDFs' own headers (including "AGGRAGATE"); per-PDF reconciliation
shows parsed sum equal to both printed 1a and the Part-1 total with delta $0.00 (and 0 vs printed zero
for the two zero-contribution 18257 filings); parse_ok=0 rows carried (0 encountered); censuses complete;
committee files unmixed.
