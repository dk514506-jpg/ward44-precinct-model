---
charge_id: CHARGE-ATTR-T13F-FOLD-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 explicit order "yes please fold
  in" authorizing the T13R→T13 fold and re-dispatch of this charge in the
  same turn (the fold itself is the ordered action).
  STAGED AND DISPATCHED PER THAT ORDER.
addressee seat: one analysis seat (single station; inputs all gated)
status: DISPATCHED — per principal order 2026-11-26
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Fold the T13R address-bridge placements into the T13B precinct-year
demolition union so the demolition leg and its E19 contrast run on the
512-permit placed basis instead of the 3-permit token-only basis.

## FROZEN REFERENCE INPUTS (verify sha FIRST ACTION)
1. attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
   sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
2. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
   (509 bridge-placed wrecking rows)
3. attribution/analysis/t13-demolition/ outputs per wave-manifest.csv
   T13B-* rows (authoritative T13B baseline; byte-unchanged)
4. attribution/analysis/condition-transitions/e19-transition-event-timing.csv
   (600 FIRST-YES-PIN, 97 TRANSITION rows; record sha at close)
5. tables/w44_parcels_stage8.csv sha256
   24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3

## ANALYSIS (pre-registration)
- analysis/t13f-fold/:
  1. t13f-precinct-year-demolition-union.csv: precinct × issue-year
     table on the folded basis — permits_n, wrecking_placed_n
     (token + bridge = 512 basis), wrecking_token_n, wrecking_bridge_n,
     description_demolition_n (keyword rows counted on their own
     placement status: token-placed rows as T13B placed them; the 17
     bridge-placed keyword-only rows added under bridge; keyword rows
     with no placement stay UNPLACED-KEYWORD, counted, never placed),
     demolition_union_n, union_share, reported_cost_blank_n,
     permit_status_blank_n, pre_2000_n. Column schema is a SUPERSET of
     t13-precinct-year-demolition.csv; no T13B column may change meaning.
  2. t13f-e19-contrast.csv: the T13B E19 contrast re-run on the folded
     basis — first-yes pins and TRANSITION pins crossed with (a)
     wrecking placed (512 basis), (b) description-demolition placed
     (folded basis), (c) union. Every count carries its basis label;
     no cross-basis mixing inside a single number.
  3. t13f-delta-vs-t13b.csv: folded vs T13B figures per precinct-year
     and for the E19 contrast, deltas only, no restatement.
- PLACEMENT BASIS LAW: the 28 AMBIGUOUS and 113 UNPLACED wrecking rows
  stay unplaced exactly as T13R counted them; the 580 census-only
  contradiction rows in the 1,736 NOT-IN-STAGE8 class are NOT
  reclassified. The T13R situs-snapshot caveat (address resolves to the
  parcel as of the latest tax year, not at permit issue) is carried
  verbatim into the close and every addendum header comment row.
- T13B and T13R outputs remain byte-unchanged and authoritative; T13F
  outputs are a fold layer labeling both parents.

## ACCEPTANCE (falsifier each)
- [ ] Independent pandas pass reproduces every folded table with 0
      mismatches. FALSIFIER: any table cell mismatch on re-derivation.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Sum checks: folded wrecking placed = 512 (3 token + 509 bridge)
      across the precinct-year table; union sums reconcile to the
      18,336-row corpus partition; ambiguous+unplaced rows never enter
      a placed cell. FALSIFIER: placed total != 512 or a partition gap.
- [ ] E19 contrast counts each carry exactly one basis label.
      FALSIFIER: any count whose basis is unlabeled or mixed.

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1 (metering
with `T1 turns=<n>/<cap> proj=<peak>`; read-ordering, indexes before
corpora, register.csv never full-read; batching; write-first skeleton;
flash-tier cmd lane, Nous barred from seats, routers barred; session
persisted and `usage.costUsd` recorded — never estimated; continuation
over re-dispatch). Cap for this single-station seat: 70.

## NON-GOALS
No new capture; no reclassification of T13R census classes; no inference
language beyond placement and count facts; no change to T13B/T13R
outputs.

## DEFECT LEDGER
1. SUPERSET-SCHEMA discipline: folded table adds columns only; any
   reordering or renaming of T13B columns is a defect.
2. Basis-labeling is the defect class: every contrast number states
   which placement basis produced it; an unlabeled or mixed-basis
   number is an authoring defect, caught by the acceptance falsifier.
3. The situs-snapshot caveat attaches to every bridge-derived figure.
