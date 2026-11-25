# A0 — baseline (first action)

git HEAD: `e373ef16f48d117fabf2d9e5ab988436542dabfe`

Full `git status --short` at first action:

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E16.log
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
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

Input verification at A0 (all named inputs present; no hunt):

| input | rows | sha256 | pinned prefix/suffix |
|---|---|---|---|
| `attribution/analysis/portfolio-geography/practitioner_geography.csv` | 528 data rows | `ee8361283590b80fd7903d885728c7128dc75e3b6a94d023a5bb7af4a2601ede` | no pin in charge; row count verified |
| `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | 405,582 data rows | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | `525c5ef3…e691` MATCH |
| `dossier-2e/dossier-work/d-ownership/owner_year.csv` | 407,797 data rows | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | `ba217009…3392` MATCH |
| `attribution/behavior/practitioner_by_owner.csv` | 96,901 data rows | `51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180` | `51239c05…` MATCH |

Interpreter: `~/miniconda/bin/python` (numpy 2.5.1 available). No commits, no deletions, no writes outside the named deliverable directory and the pinned wave-manifest path.

# Method notes

## Join keys and units

- Appeal event = distinct `(pin10, year, source)` carrying exactly one `stage=CERTIFIED` row. 405,582 rows = 135,194 events × 3 stages (MAILED, CERTIFIED, BOARD). No duplicate CERTIFIED key; a duplicate would have stopped the run.
- Certified reduction dollars = `reduction_dollars` on the CERTIFIED row, blank read as `0`, summed in `Decimal`. `n` beside a dollar figure = number of CERTIFIED events contributing to that figure.
- Owner linkage = `owner_year(pin10, year)` → verbatim `owner_name`, excluding `owner_name_status=BLANK` and empty strings. 15 of 135,194 events have no usable owner string; they are absent from all three tables.
- Practitioner-of-record = exact verbatim join `owner_name` in `owner_year` to `owner_name` in `practitioner_by_owner` → `practitioner_key`. 96,901 rows, 27,818 distinct owner strings, 529 distinct keys. A practitioner is credited once per distinct appeal event through each mapped owner string. Dollars, pins and events are therefore nonadditive across co-owned pin-years and across keys mapped to the same owner string.
- Outcome (AMENDMENT-1 A2), per appeal event on the CERTIFIED row: `certified_value_sum < mailed_value_sum` = WIN; equal = FLAT; greater = LOSS. No external outcome-label column was used; `appeal_reductions.csv` has none.
- Client-form attribution: each event is attributed once to each distinct form present among its verbatim owner strings; form counts and sums are nonadditive across forms (154,503 form-event credits across 135,194 events).
- Repeat pair = `(practitioner_key, owner_name)`, qualified by >=2 distinct years AND >=2 distinct pins among its CERTIFIED events. 6,543 qualified pairs. Top 20 ranked by distinct years desc, then distinct pins desc, then events desc, then dollars desc, then practitioner key asc, then owner string asc.
- Shares: top 1/5/10/20 dollar shares use the sum of CERTIFIED reduction dollars across all 529 practitioner rows as denominator; pin shares use the sum of practitioner distinct-pin counts as denominator. HHI = sum of squared practitioner dollar shares over 529 practitioners, printed as a fraction and as ×10,000 points.
- Rounding: dollars to 2 decimals, ratios to 8 decimals, HHI points to 2 decimals; Decimal arithmetic throughout, no float accumulation.
- Empty cells: counts print `0`; undefined mean/median print `EMPTY` with `n=0`. No form had zero events in this run.

## Exact client-form classification rules (verbatim owner-string pattern only)

Applied to `owner_name` exactly as stored; no case folding, trimming, normalization, name inference, or external lookup. Precedence: trust, then LLC-family, then individual, then other.

1. `trust`: regex `\bTRUST\b|\bTRUSTS\b|\bTRUSTEE\b` matches anywhere.
2. `LLC-family`: regex `\bLLC\b|\bLLC\.|\bL\.L\.C\.?\b|\bL L C\b` matches anywhere (only evaluated when rule 1 did not match).
3. `individual`: full-string regex `^[A-Z][A-Z'\-]*(?: [A-Z][A-Z'\-]*){1,3}$` (2–4 tokens, capitals, apostrophes and hyphens only, no digits) AND no whitespace-delimited token equal to a member of the fixed marker set below.
4. `other`: everything else, including blank-excluded owner strings only if they were absent from the join (no blank rows were classified).

Marker set (verbatim uppercase tokens): `TRUST TRUSTS TRUSTEE LLC INC INCORPORATED CORP CORPORATION CO COMPANY LTD LP LLP PARTNER PARTNERS PARTNERSHIPS ASSN ASSOCIATION ASSOCIATES FOUNDATION AUTHORITY AUTH DEPT DEPARTMENT CITY CHICAGO COUNTY STATE UNITED USA U S BANK BK SAVINGS MORTGAGE REALTY PROPERTIES PROPERTY HOLDINGS HOLDING ENTERPRISES ENTERPRISE DEVELOPMENT DEV GROUP MANAGEMENT MGMT SERVICES SERVICE INVESTMENTS INVESTMENT FUNDS FUND CAPITAL VENTURES VENTURE EXEMPT TAXPAYER TAX PAYER CURRENT OWNER UNIT LAND TITLE TRADING SYSTEMS CENTER CENTRE CLUB HOSPITAL HEALTH UNIVERSITY COLLEGE SCHOOL CHURCH INSURANCE UNION AGENCY OFFICE BOARD COMMISSION PARK PARKING STORES STORE MARKET HOTEL RESTAURANT TRUSTCO`.

These are pattern labels, not assertions about any person or entity. Owner strings are reproduced verbatim in `e16-repeat-pairs.csv`.

## Figures (each with n)

| figure | value | n |
|---|---|---|
| distinct appeal events | 135,194 | 135,194 CERTIFIED rows |
| events linked to >=1 owner string | 135,179 | 135,194 events |
| events with no owner string | 15 | 135,194 events |
| practitioner rows printed | 529 | 529 distinct keys with >=1 linked event |
| practitioner-event credits | 1,886,720 | 135,179 linked events (nonadditive) |
| sum of certified reduction dollars, practitioner basis | $89,241,343,109.00 | 1,886,720 credits |
| top 1 dollar share | 0.10876352 | 1 practitioner |
| top 5 dollar share | 0.32454292 | 5 practitioners |
| top 10 dollar share | 0.48733878 | 10 practitioners |
| top 20 dollar share | 0.70275634 | 20 practitioners |
| top 1 pin share | 0.02981096 | 1 practitioner |
| top 5 pin share | 0.10812789 | 5 practitioners |
| top 10 pin share | 0.14640648 | 10 practitioners |
| top 20 pin share | 0.22158725 | 20 practitioners |
| HHI on dollar shares | 0.03707320 | 529 practitioners |
| HHI on dollar shares (×10,000 points) | 370.73 | 529 practitioners |
| qualified repeat pairs | 6,543 | 27,818 mapped owner strings |
| repeat pairs printed | 20 | 6,543 qualified pairs |

Client-form gradient (full rows in `e16-client-form-gradient.csv`): trust events 2,031; LLC-family 12,676; individual 90,013; other 49,783. Wins/flats/losses: trust 362/1,667/2; LLC-family 2,274/10,346/56; individual 10,915/79,050/48; other 5,921/43,774/88. Every outcome count carries n equal to its form's event count.

## Determinism

`build_reduction_market.py` (sha `fa598f9d6ad30e7b830020b0859aa52fb48c2268dc68fe04344953092c6747be`) is the sole generator. It reads only the four named inputs, uses sorted ordering and Decimal arithmetic, writes LF line endings, and appends the manifest row only if `slice_id=E16-REDUCT` is absent (idempotent). Two consecutive in-place runs and a clean-directory re-run in an isolated scratchpad tree (symlinked named inputs, empty output directory) produced byte-identical outputs:

| output | sha256 | rows |
|---|---|---|
| `e16-concentration.csv` | `5d61832033b5f729faba7eff6b1d224744b33558b6f60f1ca97b28b468ba808c` | 529 + header |
| `e16-client-form-gradient.csv` | `6a0f9b484e545b763962cfb23d66555268536422257edfeb9d3d6832490f6a6e` | 4 + header |
| `e16-repeat-pairs.csv` | `3641f14c6ccdf328e10814a62a81ff37c8a790a3aad3203e9dbc0440383348a1` | 20 + header |
| `attribution/analysis/wave-manifest.csv` | `649ec9c8ac868417c8710ef6443a16ca074917099872b3cfe774f4f188914fab` | 1 + header |

`attribution/analysis/wave-manifest.csv` did not exist; it was created with the exact column schema of `dossier-2e/slices/source_manifest.csv` and one `E16-REDUCT` row. Its `sha256`/`row_count` cells describe the concentration CSV (the primary table); the other three output shas are recorded above.

## Off-manifest findings (reported, not acted on)

- `practitioner_by_owner.csv` contains 529 distinct `practitioner_key` values, one of which is the empty string; `practitioner_geography.csv` contains 528 (no empty key). The empty key is retained verbatim in the concentration and repeat-pair tables; it ranks first by certified dollars. No key was merged, renamed, or dropped.
- 15 of 135,194 appeal events have no nonblank owner string in `owner_year.csv` and therefore no practitioner or client-form attribution.
- Practitioner-event credits (1,886,720) exceed linked events (135,179); the owner string `TAXPAYER OF` alone yields 2,229 events across 236 distinct pins and 28 years and is credited to many practitioner keys. This is a property of the verbatim join, not a reclassification.
- The 27,818 distinct owner strings in `practitioner_by_owner.csv` match the count quoted in the portfolio-geography close; the 85,487 `owner_row_count` total in the geography rollup is owner-row based, not the distinct-string count quoted in the charge.

## Acceptance

ANALYSIS-CLEAN — all four deliverables written, all figures reproducible from the named sha-verified inputs by the recorded script, re-run byte-identical. INPUT-MISSING-STOP not triggered. ANAL-BREACH-STOP not triggered. Boundary wall observed: parcel-and-firm-level appeal data only; no elected official's personal record was touched.
