---
charge_id: CHARGE-ATTR-BLUERAVEN-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-25: investigate Blue Raven
  Consulting and the sum total extent of its relationship to Bennett
  Lawson's ward office. STAGED — NOT DISPATCHED.
addressee seat: one dossier seat (cmd GOAT flash tier)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/blueraven/

## PRIMARY OBJECTIVE
Build a complete, measured dossier of Blue Raven Campaigns, LLC (3000 N
Sheridan, Chicago IL 60657) and every touchpoint it has with Bennett
Lawson's campaign committee and ward office across ALL captured datasets —
as the vendor/consultant leg (expenditures, services), not assumed as a
donor. Deliverables under attribution/analysis/blueraven/.

## MEASURED BASELINE (orchestrator 2026-11-25, at disk; RE-DERIVE, do not tune)
- Blue Raven appears in Lawson committee D2 filings as a PAYEE: 14 payee-line
  occurrences across the captured D2 text corpus
  (dossier-2e/dossier-work/a-census/work/txt/*.txt +
  attribution/captures/isbe-d2-text/*.txt), with in-context dollar figures
  summing ~$213,160 (provisional: context-window figure, NOT a certified
  total — the seat must parse per-line amounts and certify the exact sum).
- Stated purposes observed: Consulting (9), Campaign staff (2), Campaign
  Management & Fundraising (2), Campaign Consulting (1).
- NOT present in the linkage graph, names register, e2 lobbyist gifts,
  e6/e7, or D2-38699 contributor table (0 hits — re-verify each).

## SCOPE OF THE SWEEP (all read-only over captured data)
1. Certified payee ledger: every D2 line naming Blue Raven across all 365
   indexed filings (attribution/captures/isbe-filing-index.csv): date,
   period, purpose, amount, filing type. Exact sum certified with the parse
   script quoted.
2. Cross-dataset sweep: e2 lobbyist (as employer/recipient/client), e3
   licenses (as business), e7 Legistar (as registered entity), register
   index + register.csv (any role class), linkage graph (as endpoint string),
   E20 matched-detail, D2-38699 contributors (as donor — expected 0).
3. Where Blue Raven touches the WARD OFFICE itself (D-1/D-2 of the
   committee is campaign-side; any ward-office side would appear in e6/e7
   official record) — state the distinction explicitly; the committee is
   the campaign arm, the ward office is the official record.
4. Context: is Blue Raven a consultant to OTHER ward-44-linked committees?
   Sweep the captured committee corpus (isbe-committee-roster.csv,
   isbe-filing-index.csv) for other committees naming Blue Raven — this
   bounds "sum total extent" both ways.
5. OPEN-DATA GAP DECLARATION: any surface NOT captured (full ISBE D2
   expenditure schedules beyond captured windows, vendor registrations,
   city contracts portal) listed as DECLARED-GAP with the access path —
   NOT fetched by this seat.

## ACCEPTANCE (falsifier each)
- [ ] Certified payee ledger with exact total; parse script quoted;
      independently re-derivable. FALSIFIER: sum differs from re-parse.
- [ ] Every dataset in the sweep carries an explicit 0-hit or n-hit census;
      no silent skips. FALSIFIER: any named dataset absent from the census.
- [ ] Campaign-arm vs ward-office distinction stated with evidence for each
      touchpoint. FALSIFIER: any touchpoint labeled without its source row.
- [ ] DECLARED-GAP section enumerates uncaptured surfaces with paths.
- [ ] Determinism byte-identical re-runs.

## NON-GOALS
No new capture; no inference of wrongdoing (facts only); no other vendors
dossiers; editorial interpretation stays with the orchestrator/principal.

## DEFECT LEDGER
1. $213,160 is a context-window artifact — must be superseded by the
   certified parse; carry it only as the provisional baseline with this
   label.
2. Payee names may carry variants (Blue Raven Campaigns LLC / Blue Raven) —
   sweep includes both patterns; unmerged variants carried separately per
   the RECIPIENT-LAWSON precedent.
3. D2 text corpus coverage is the filing window captured (1989→2026 index;
   text availability per filing varies) — census the filing-count denominator
   so the ledger states what fraction of the committee's history is text-
   searchable.
