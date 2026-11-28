# P1 rule declaration — construction/renovation value series (ward 44 axis)

Charge: `attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md`, sha256
`a70c5252dab0ce4e4d1f6aeadf8415f6b2e9b2be100f3972b8946f004e7fc9ad`
(sha16 pin `a70c5252dab0ce4e` verified FIRST ACTION — MATCH).

This rule declaration is written BEFORE any counted deliverable and is
byte-stable thereafter. The mapping table, join rule, year rule and cost
rule below are applied as written and are never re-tuned.

## 1. Permit-class mapping table (declared, exact-string, exhaustive)

Matching is exact-string on `permit_type`; the en-dash variant is a
distinct string and is matched verbatim. Each of the 9 measured values
maps to EXACTLY ONE class. No value is inferred from `work_description`.

| permit_type (exact string) | class | measured n (charge) |
|---|---|---:|
| `PERMIT - NEW CONSTRUCTION` | NEW-CONSTRUCTION | 975 |
| `PERMIT - RENOVATION/ALTERATION` | ALTERATION | 3,786 |
| `PERMIT - WRECKING/DEMOLITION` | DEMOLITION-ADJACENT | 653 |
| `PERMIT – EXPRESS PERMIT PROGRAM` (EN-DASH U+2013) | OTHER-CHANNEL | 5,456 |
| `PERMIT - EASY PERMIT PROCESS` | OTHER-CHANNEL | 4,395 |
| `PERMIT - SIGNS` | OTHER-WORK | 1,945 |
| `PERMIT - ELEVATOR EQUIPMENT` | OTHER-WORK | 630 |
| `PERMIT - SCAFFOLDING` | OTHER-WORK | 364 |
| `PERMIT - REINSTATE REVOKED PMT` | OTHER-WORK | 132 |

EXPRESS and EASY are process CHANNELS (OTHER-CHANNEL), never reclassified
as construction/alteration from `work_description`. Any `permit_type`
string not in the table is carried UNMAPPED, counted, never forced.

## 2. Year rule

`YEAR = year(issue_date)` (prefix of `issue_date`), never
`application_start_date`. No issue_date is defaulted. A permit with blank
or unparseable issue_date is carried in `UNASSIGNED-NO-ISSUE-DATE`, not
dropped and not backfilled. Measured: 0 blank issue_dates on 18,336 rows;
years 2006=307 … 2026=619.

## 3. Corridor join + PIN identity rule

`CORRIDOR = axis class` (frozen input 2). `street` from the axis is carried
ONLY as a declared secondary split column, never as a grouping key.
PIN identity: `pin10 = digits(pin)[:10]` (strip non-digits, first 10 digits).

- blank `pin_list` → `UNASSIGNED-NO-PIN`;
- single-pin list on-axis → that axis `class`;
- single-pin list off-axis (incl. non-digit placeholder) → `UNASSIGNED-NO-PIN`;
- multi-pin list (pins separated by `' | '`) where EVERY pin is on-axis AND
  every pin maps to the SAME axis class → that class;
- any other multi-pin list → `UNASSIGNED-MULTI`.

A permit is counted EXACTLY ONCE. UNASSIGNED-* values are first-class
corridor values, never dropped, never backfilled. Measured structure:
blank 8,901 / single 9,263 / multi 172; single on-axis 7,561; single
off-axis 1,702; multi all-on-axis-same-class 119; multi otherwise 53.

## 4. Cost / declared-value rule

`reported_cost` is applicant-declared, never imputed. Blank stays blank
(never 0). A present literal `0` is present-but-zero, as-published. Each
cell carries `cost_present_n` (non-blank count = denominator of the mean),
`cost_blank_n`, `cost_zero_n` (present literal zero), `cost_sum` (sum of
present values as recorded), and `cost_mean` (`cost_sum / cost_present_n`;
blank when `cost_present_n = 0`). All arithmetic uses `Decimal`, never
binary float. Measured: blank 752 / present 17,584 / present-zero 453.

## 5. Conservation rule

Every one of the 18,336 e5 rows lands in exactly one
(year × corridor × permit_class) cell. For each year, the sum of
`permit_n` over all corridor and class buckets (including UNASSIGNED-* and
UNMAPPED) equals that year's e5 row count. `permit_status` is never a
basis for inclusion.

## 6. Scope walls

Facts only (R-B3). No cost-truth claim; no narrative; no cross-corpus
joins beyond the n2 axis. Demolition-band figures are counts only from
the two year-dimensioned t13 artifacts. The axis year-of-address caveat
(class = 2026-situs, not year-of-permit) is inherited in every
corridor-year statement.

Declared before any counted deliverable; applied as written, never re-tuned.
