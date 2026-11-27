---
charge_id: CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: "close the zoning
  policy gap" — assemble the ELMS-leg policy timeline and classify, on
  the gated Z3 index.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/

## PRIMARY OBJECTIVE
Assemble the zoning policy timeline for ward 44 from the gated Z3
index: the ZONING-RELATED matter series 2010-2026 per officeholder
(filing year × sponsor × enacted/pending status, anchored on
finalActionDate/actions), classified per the declared precedence —
the policy layer the narrative can now carry, with the pre-2010 gap
declared OPEN and quantified by citation.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv
   (sha256 re-measured at gate; 10,898 rows)
2. attribution/captures/z3-elms-timeline-v1/z3-diff-census.md
   (sha256 re-measured at gate)
3. attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
   (sha256 re-measured at gate; declared conventions incl.
   EMPTY:FA-NULL-LIST-SIDE, MATTER-KEY dedup, ZONING-RELATED
   precedence)
4. attribution/memos/MEMO-T13M-demolition-readout.md
   (sha256 re-measured at gate; the 2006-08 / 2012-15 demolition bands
   the timeline is read against — counts only, never causal language)

## ANALYSIS (pre-registration)
Under analysis/z4-policy-timeline/:
1. z4-zoning-series.csv: per (officeholder-tenure, year, ZONING-RELATED
   per the Z3 declared precedence, timeline-status ∈ {ENACTED (FA
   present), PENDING (FA null — EMPTY:FA-NULL-LIST-SIDE carried), OTHER}):
   matter counts on MATTER-KEY grain (re-filed matters counted once at
   the survivor, REFIL-OF rows reported separately); both the
   sponsor-membership and filing-sponsor counts carried per the
   measured filter delta.
2. z4-policy-readout.md: the timeline readout — zoning events per
   year per tenure; the enacted-vs-pending split with the 11+1
   status/FA drift rows carried as measured; corridor cross-reference
   FORBIDDEN here (the axis join is a later charge); the 2006-08 and
   2012-15 demolition bands cited as context rows from T13M (counts
   only); every pre-2010 year EMPTY:PRE-ELMS-GAP (1990-2009) or
   EMPTY:PRE-2011-ELMS-TUNNEY with the journal-leg named capture —
   never interpolated, never narrated as absence of activity.
3. close-Z4-policy-timeline.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Series conservation: every Z3 index MATTER-KEY appears exactly
      once in the classification census (ENACTED/PENDING/OTHER +
      ZONING-RELATED T/F = 2 × 3 fully populated). FALSIFIER: any
      silent matter or a matter in two cells.
- [ ] Classifier reproduction: the ZONING-RELATED counts match the Z3
      declared-precedence rule re-applied (structured count and
      title-only count reported separately, delta visible). FALSIFIER:
      any count that fails reproduction.
- [ ] Anchor discipline: every ENACTED row's year is its
      finalActionDate year; every PENDING row carries
      EMPTY:FA-NULL-LIST-SIDE and is excluded from the enacted series,
      counted separately. FALSIFIER: a pending row in the enacted
      series or a silent introductionDate substitution.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] Zero network fetches. FALSIFIER: any fetch event.

## NON-GOALS
No upzone/downzone direction mining (needs ordinance text — journal
leg); no corridor join (later charge); no narrative memo (feeds a
principal-gated readout); no causal zoning→demolition claims — the
T13M bands are context rows only; R-B3 binds.

## DEFECT LEDGER
1. The series is SPONSOR-ATTRIBUTED: it counts the officeholders'
   filings, not "all rezonings in the ward" (third-party-filed zoning
   matters outside the roster are invisible to it) — carried, never
   rounded up.
2. Pre-2010 (Hansen tenure, 1990-2002) and Tunney's 2003-2010 gap are
   EMPTY:PRE-ELMS-GAP / EMPTY:PRE-2011-ELMS-TUNNEY — the journal leg
   (named capture: Council-journal PDFs, text-layer untested, 15.4MB
   files measured) is the only route and is NOT this charge.
3. ZONING-RELATED classification is a declared-pattern proxy
   (structured matterCategory first, title patterns second, per
   TE3-3); the unclassified count is reported so underclassification is
   visible.
4. PENDING matters may enact later; the series is a capture-date
   snapshot — a re-run later may move rows from PENDING to ENACTED
   (declared, not a determinism defect: determinism is over FIXED
   inputs).

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1
(sha256 ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74
— verify at gate; on mismatch STOP and report). Session persisted;
costUsd measured (opencode lane: measured from the session DB; EMPTY
with reason if not self-visible). Tiering: flash tier.
Cap 60.