---
charge_id: CHARGE-ATTR-M1-ALDERMANIC-INFRASTRUCTURE-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (City of Chicago open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/aldermanic-infrastructure-v1/

## PRIMARY OBJECTIVE
Capture the aldermanic infrastructure record: annual aldermanic
menu (infrastructure) program project lists and ward office spending
records as published 2010-2026 (earlier years named OPEN if
unpublished), and the citywide capital-program rows intersecting ward
44 — the public-investment timeline alongside the private-redevelopment
one.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal / Budget documents —
  aldermanic menu project lists (machine-readable where offered);
  annual budget PDFs as the fallback (text-mined at cite-and-count
  grain, every claim page-cited).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
2. attribution/captures/tif-pdfs/ (reuse-first check for overlapping
   infrastructure content; overlap recorded)

## ANALYSIS (pre-registration)
Under captures/aldermanic-infrastructure-v1/:
1. m1-source-probe.md (first; byte-stable).
2. m1-menu-projects.csv: year × project type × location (as published);
   machine-readable preferred; PDF-mined rows carry page citations.
3. m1-summary.md: the 2010-2026 public-investment timeline summary;
   earlier-years OPEN declared if the record does not exist digitally.
4. close-M1-aldermanic.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No spending-effect claims; no narrative; no non-ward projects
except as bounding context cited.

## DEFECT LEDGER
1. Menu lists are publication-inconsistent across years; completeness
   labels carried.
2. PDF-mined rows are page-cited and never paraphrased into numbers
   the page does not state.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 100.