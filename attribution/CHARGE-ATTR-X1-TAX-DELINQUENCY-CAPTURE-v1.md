---
charge_id: CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (Cook County Treasurer / Clerk open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/tax-delinquency-v1/

## PRIMARY OBJECTIVE
Capture the tax-delinquency and scavenger-sale record relevant to
ward 44: annual delinquent-property lists (PIN-level, year, amount
where published) and scavenger-sale cycle records 1990-2026 where the
source offers them — the distress-to-investor-acquisition mechanism
layer. ROUTE NOTE: this is the Treasurer/Clerk DELINQUENCY/SCAVENGER
record, a DIFFERENT dataset from the tax-bill series named in V1's
gap statement (Capture A: Cook County Treasurer tax-bill history per
PIN — bill_amount/tax_amount/levy_rate/installment/payment_status;
Capture B alternative: Assessor tax-calculation export). It shares
the Treasurer host but is NOT a tax-bill route and is never presented
as one; the tax-bill capture remains a separate named charge
(OPEN-CHARGES item 6).

## SOURCE LADDER (probe before bulk)
- PRIMARY: Cook County Treasurer open-data delinquency/scavenger
  exports; Cook County Clerk recorded-tax-judgment lists. HOST +
  DATASET IDs are PINNED BY THE PROBE, not assumed: the probe records,
  per rung, the resolved host URL, dataset id, format, licensed size,
  PIN-join field, and earliest reachable year BEFORE any bulk; a rung
  with no resolved id/size is NOT DISPATCHABLE (STOP-until-resolved).
- FILTER / NO-CITYWIDE: every pull is bound to the ward-44 axis PIN
  universe (frozen input 1); the full countywide Treasurer/Clerk table
  is NEVER captured. A probe-declared size ceiling gates every chunk;
  a chunk exceeding it STOPS.
- GRAIN CHECK IN PROBE: PIN grain and earliest reachable year MEASURED
  on the named Treasurer/Clerk surfaces before any bulk; any
  year-span or column unreachable on the open surfaces returns
  EMPTY: <reason> (never reconstructed), and if the pre-digital span
  has no open source it is declared EMPTY: unreachable-digitally and
  named for a later capture — never carried as 1990-2026 on an
  unmeasured premise.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
2. attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9
   (the appeal/reduction panel cross-reference; MEASURED at gate at this
   path — the prior path attribution/captures/e22-blockgroup-panel.csv
   is ABSENT at disk and is a STOP if pinned). USE DECLARED: a
   per-geoid lookup of mean_effective_rate / mean_certified_value
   joined to the delinquency panel by the block-group geoid of each
   PIN; a pinned-but-unused input is a scope leak, not a licence.

## ANALYSIS (pre-registration)
Under captures/tax-delinquency-v1/:
1. x1-source-probe.md (first; byte-stable).
2. x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as
   published. WARD SCOPING + PIN IDENTITY (declared before any count):
   the panel is scoped to ward 44 by joining each published PIN to
   frozen input 1 (n2 axis) on pin10, where pin10 = the FIRST TEN
   digits of the dash-stripped PIN (digits(pin)[:10] — the e22
   load_controls rule; NOT digits(pin)[-10:-1], which is a 9-char
   slice and cannot match the axis, and NOT the last ten digits).
   Rows whose pin10 is absent from the axis 5,133 set are declared
   OUT-OF-UNIVERSE, counted, never silently dropped. ROW IDENTITY:
   (pin10, year) may repeat in a source list; a declared dedup rule
   (e.g. row-ordinal carry) is written before any count and both raw
   and distinct counts are carried. AMOUNT SEMANTICS declared per
   source column (tax only vs total due vs tax+penalty+interest;
   per-installment vs annual); blank amount stays BLANK, never 0.
3. x1-scavenger-record.csv: scavenger-sale cycles — PIN (normalized
   by the same digits(pin)[:10] rule for the axis join), sale date,
   outcome as published under a PINNED outcome code list (raw code
   carried verbatim AND its declaration), with forfeiture vs
   scavenger-sale vs tax-judgment mechanisms named separately, never
   merged; duplicate (pin10, sale-date) rows handled by the declared
   row-ordinal rule; R-B3 (purchaser names are RECURRING-NAME
   facts, never identities).
4. close-X1-tax-delinquency.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No narrative; no purchaser identity work (R-B3); no tax-bill
computation (the Treasurer bill capture is a separate named charge).

## DEFECT LEDGER
1. Delinquency lists lag actual status; year-lag declared.
2. Amounts are as-published; no interest accrual recomputation.
3. Scavenger outcomes are sparsely recorded pre-digital; completeness
   labels carried.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 100.