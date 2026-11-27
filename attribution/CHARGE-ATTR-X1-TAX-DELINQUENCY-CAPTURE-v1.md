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
layer, and the same route that can later carry the tax-bill series
(named companion capture).

## SOURCE LADDER (probe before bulk)
- PRIMARY: Cook County Treasurer open-data delinquency/scavenger
  exports; Cook County Clerk recorded-tax-judgment lists.
- GRAIN CHECK IN PROBE: PIN grain and earliest reachable year
  declared; pre-digital depth named OPEN if absent.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
2. attribution/captures/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9 (the appeal/reduction panel cross-reference)

## ANALYSIS (pre-registration)
Under captures/tax-delinquency-v1/:
1. x1-source-probe.md (first; byte-stable).
2. x1-delinquency-panel.csv: PIN × year → delinquent flag/amount as
   published.
3. x1-scavenger-record.csv: scavenger-sale cycles — PIN, sale date,
   outcome as published; R-B3 (purchaser names are RECURRING-NAME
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