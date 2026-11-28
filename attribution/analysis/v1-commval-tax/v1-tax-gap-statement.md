# V1 — commercial value and property-tax basis: gap statement

## Lane / billing (verbatim, as directed)

This seat runs on the opencode lane via OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

## What the frozen data CAN say

- Leg A: e14 assessor-model `finalmarketvalue` at two assessment snapshots (2021, 2024), by corridor and year, with row counts, present-n/mean/median, income-approach fields (`incomemarketvalue`, `noi`, `caprate`, `egi`), a `taxpayer`-present COUNT only, and an as-recorded paired 2021→2024 two-point delta (raw dollars, percent, median) over 693 both-year pin10s (649 with finalmarketvalue in both years).
- Leg B: the e22 block-GROUP panel (12-digit geoid, one period) carries `mean_certified_value`, `mean_effective_rate` (defined as reduction_dollars / certified_value_sum — an APPEAL-REDUCTION fraction, e22-close.md l.102), and `n_effective_rate_blank`, annotated with corridor composition from the R1 crosswalk. Primary slice WARD44_ONLY / INCLUDING_APPROX = 51 rows; EXCLUDING_APPROX 46 and all WARD44 97 are declared sensitivity slices, never mixed into the primary; CITYWIDE_IN_UNIVERSE is the labeled comparison baseline.
- APPROX-PRODUCT: `mean_certified_value x mean_effective_rate` is computed ONLY as the product of two published panel means. It equals mean appeal-reduction DOLLARS PER EVENT — an appeal-reduction proxy, NOT a tax bill, NOT a tax rate, NOT a burden. 0 primary-slice rows carry a blank product because at least one panel mean is blank; blanks are never imputed.

## What the frozen data CANNOT say

- NO property-tax amount, NO levy rate, and NO tax-bill series exist in any frozen input. e14 carries only `taxdist` / `taxpayer` labels (counted, never quoted) and has no tax column; e22 carries an appeal-reduction fraction, not a tax rate.
- NO year-over-year tax-paid series exists in any frozen input.
- Two assessment snapshots are NOT a series: 2021→2024 straddles a reassessment cycle, so a level change mixes market movement with reassessment mechanics. The two are stated, never separated here.
- The panel is ecological at block-GROUP grain for one period; the crosswalk is CLUSTER-level (pin inherits its cluster's block-group geoid), so 2,277 of 5,133 pins carry no block group. The APPROX-PRODUCT is an ecological product of two means and bounds nothing at parcel grain.
- Exemptions, appeals (e22 `appeal_success_rate` exists at block-GROUP grain), and the E19 renovation universe interact with property taxes in ways this charge does not model — named, not computed.
- Commercial-universe selection (e14) and the assessor-model basis of `finalmarketvalue` are basis facts, not market-sale observations.

## Named capture required for a full tax-bill series (later capture charge)

Route and schema are specified here; this seat FETCHED NOTHING. No endpoint is resolved or requested by this seat.

- Capture A — Cook County Treasurer tax-bill history, per PIN.
  - Route: county open-data portal (Socrata) Treasurer tax-bill history dataset; exact resource ID pinned at the named capture's gate, never fetched here.
  - Grain: (pin, tax_year), one row per bill/installment as published; pin14 → pin10 derivation recorded.
  - Columns: pin14, pin10, tax_year, bill_amount, tax_amount, levy_rate by taxing district, taxing_district_id, installment, payment_status, exemption_adjustment, appeal_flag, source_row_id.
- Capture B (alternative) — Assessor tax-calculation export.
  - Route: county assessor tax-calculation export, pinned at the named capture's gate, never fetched here.
  - Grain: (pin, tax_year, taxing_district).
  - Columns: pin, tax_year, taxing_district_id, certified_value, exemption_amount, levy_rate, extension_tax_amount, source_row_id.
- Both routes require a chunk-log gate and source manifest under the standing capture law; neither is a V1 deliverable.

## OPEN — named, never narrated

- No tax-bill, levy, or tax-paid series is present in any gated input; the 2021→2024 reassessment cycle's tax effect is invisible here. No causal or burden-fairness claim is made.
- R-B3 facts only: `taxpayer` / `owner` columns are counted for presence only and never quoted as identities.
- NO-FETCH LAW absolute: zero network requests by this seat; the only host text in any frozen input is inert prose.
