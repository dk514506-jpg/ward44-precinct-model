# CLOSE REPORT — CHARGE-2E-APPEALS-SCOUT-v1

Subject: Scout + retrieval — Assessor appeals-filings dataset for the ward PIN
universe, WITH the practitioner layer (O2, capture-on-confirm).
Seat: retrieval, i-appeals. Issued 2026-11-24. Facts only. No cost figures.

## OUTCOME

CONFIRMED + CAPTURED. Both judge-named candidates resolve on the Cook host and
are PIN-scopable. Two ward slices captured, hash-pinned, census-complete:

1. SLICE-APPEALS-BOR-7PNY  — 7pny-nedm "Board of Review Appeal Decision History"
   120,697 rows; 41 cols; RICH practitioner layer (appellant + attorney fields).
2. SLICE-APPEALS-ASSESSOR-Y282 — y282-6ig3 "Assessor - Appeals"
   42,070 rows; 25 cols; AGENT layer (agent_code + agent_name).

## SCOUT VERDICT TABLE (A1)

Full table with evidence rows is in scout_appeals.md (written BEFORE capture).
Every probed candidate appears with host + metadata schema source + year coverage
+ scopability + practitioner-field verdicts. Summary:

| id | name | host | pin key | years | appellant | attorney | agent | disposition |
|----|------|------|---------|-------|-----------|----------|-------|-------------|
| y282-6ig3 | Assessor - Appeals | cook (official) | pin (14c) | 1999-2026 (14y, gaps) | N | N | Y agent_code/agent_name | CAPTURED |
| 7pny-nedm | Board of Review Appeal Decision History | cook (official) | pin10 (native) | 2010-2025 (16y) | Y (5) | Y (5) | N | CAPTURED |
| pfs5-q57r | Board of Review | cook (official) | none | none | N | N | N | not scopable |
| qh99-2dvn | Assessment Appeals by Town and Class 2010 | cook (official) | none (town/class) | 2010 | N | N | N | not scopable |
| tnes-dgyi | Cook County Property Assessments (archived) | cook (official) | pin | year | N | N | N | no practitioner layer |
| uqb9-r7vn | Residential Assessments (archived) | cook (official) | pin | year | N | N | N | no practitioner layer |
| ex8q-9kx6 | BOR 2010 PIN information | cook (official) | pin | 2010 | N | N | N | no practitioner layer |
| excn-ffg4 | BOR 2009 PIN information | cook (official) | pin | 2009 | N | N | N | no practitioner layer |
| nd8c-ym5v | BOR 2009 PINs | cook (official) | pin | 2009 | N | N | N | no practitioner layer |
| 5rda-zdwv | BOR Aggregate PINs Filed 2008-2010 | cook (official) | pins (agg) | 2008-2010 | N | N | N | aggregate only |
| mjy2-gcmv | BOR Aggregate Reductions 2008-2010 | cook (official) | none | 2008-2010 | N | N | N | not scopable |

SCHEMA SOURCE: every presence verdict above is from `/api/views/<id>.json` metadata
`columns`, NEVER a `$limit` sample row (Socrata null-omission trap). See
work/schema_evidence.csv (per-candidate metadata file + sha256).

## PER-GOAL STATUS

- G0 CATALOG SCOUT — DONE. Domain-filtered catalog searches (q=appeals / board of
  review / appeal decision) on datacatalog.cookcountyil.gov returned 32 distinct
  datasets; both named candidates present. Host verified via /api/views; all
  provenance=official. No federated artifact in this family (D1 clean).
- G1 SCOUT VERDICT — DONE. scout_appeals.md, written before capture.
- G1b SOURCE MANIFEST — DONE. source_manifest_appeals.csv, LOCKED before capture.
  Lock-time sha256 = cf8e3e7dc882d200af784f4fbed11be33a3926bfce898dcfdc5c13dffaf83c87
  (before capture result columns were filled). Post-capture sha256 =
  0c973f29693c7a0374c6518a6f92a95c6895918e399ffb8a97b363e4ee2b1312 (after filling
  file/sha256/row_count/captured_at on the two SLICE rows). Same schema as donor
  (slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,
  file,sha256,row_count), scope=APPEALS. mtime of manifest (12:00:49) precedes both
  captures (12:05:26, 12:06:57) — lock-before-capture proven.
- G2 CAPTURE — DONE. Both datasets, all available years, full field list incl. every
  practitioner field, captured as SEPARATE verbatim columns (never merged/parsed).
- G3 CENSUS + INTEGRITY — DONE. census_appeals.md. Per-capture sha256, rows,
  distinct pin10, per-year counts, duplicate keys, practitioner fill rates.
- G4 CLOSE REPORT — THIS FILE.

## ACCEPTANCE SELF-CHECK

- A1 scout verdict table covers every probed candidate incl. both named ones, each
  with an evidence row. MET (scout_appeals.md + work/schema_evidence.csv).
- A2 (captured): sha256 reproduced by re-hashing (both TRUE); pin10 set inside the
  in-ward universe (subset check printed: out_of_universe_rows = 0 for both);
  practitioner fields present in capture header and named in manifest fields column
  (manifest_fields == capture_header, exact set match, both slices). MET.
- A3 (not applicable — capture happened).
- A4 per-year row counts present for every captured year; source years absent from
  the ward slice (y282: 2001,2002,2014) declared as genuine zero-count in-ward,
  confirmed by live probe. MET. No silent missing year.
- A5 no writes outside i-appeals/. MET (all artifacts under dossier-work/i-appeals/).

## DECLARED GAPS / DEVIATIONS

- y282-6ig3 county-wide has 14 year-values; the ward slice has 11. Years 2001, 2002,
  2014 have zero in-ward filings (confirmed by zero-count probe), so their absence
  is a source fact, not a capture miss.
- 7pny-nedm is keyed natively by `pin10` (10-digit). y282-6ig3 is keyed by `pin`
  (14-char zero-padded), scoped via substring(pin,1,10). Both are PIN-scopable; the
  key difference is recorded (D2).
- 7pny-nedm distinct_pin10 in capture = 4,565 of 5,137 (some ward PINs have no BOR
  decision in 2010-2025). y282 distinct in capture = 4,137 of 5,137. These are
  source-derivable subset facts, not incomplete captures (row counts match the
  pre-capture count probes exactly).

## AMBIGUITIES

1. SCOPE OF "APPEALS". Two distinct appeal tracks exist in Cook open data:
   (a) Assessor-level appeals (y282-6ig3, with agent_code/agent_name — the
       anonymized review layer), and (b) Board of Review appeal decisions
       (7pny-nedm, with appellant + attorney). The charge named both and said
       "capture the practitioner layer". I captured BOTH in full rather than pick
       one. If the principal intended only one track, that is a scope reduction the
       principal can apply downstream — nothing was dropped.
2. "PRACTITIONER LAYER" COMPOSITION. y282-6ig3 has NO attorney/appellant fields —
   only agent_code/agent_name. 7pny-nedm has NO agent_* fields — only
   appellant/attorney. The two "practitioner" concepts (assessor agent code vs. BOR
   attorney of record) are in separate datasets. I recorded each dataset's actual
   filed-field set verbatim; I did not attempt to join them (out of scope,
   non-goal).
3. ATTORNEYCODE SEMANTICS. In 7pny-nedm, `attorneycode` is described in metadata as
   "whether an attorney was used. Values are Individual/Pro..." — i.e. it is a
   categorical flag, while `attny` is the numeric Attorney ID and attorney_firstname/
   lastname/firmname are the identity. I captured all as separate verbatim fields
   and did NOT interpret which one "is" the practitioner identifier. Recorded, not
   resolved.
4. MANIFEST SHA DRIFT BY DESIGN. The manifest was locked (sha cf8e3e7d...) before
   capture, then its result columns were filled after capture (sha now 0c973f29...).
   Both shas are recorded above so the lock-time state is auditable. Future gates
   should hash-match against the post-capture manifest (0c973f29...) for content and
   rely on the recorded lock-time sha for the ordering claim.

## HANDOFF (paths + shas + row counts)

Workspace: /home/greenknight/ward44-model/dossier-2e/dossier-work/i-appeals/

| artifact | path | sha256 | rows |
|----------|------|--------|------|
| Scout verdict | scout_appeals.md | (doc) | — |
| Source manifest | source_manifest_appeals.csv | 0c973f29693c7a0374c6518a6f92a95c6895918e399ffb8a97b363e4ee2b1312 | 4 manifest rows |
| Census | census_appeals.md | (doc) | — |
| Close report | close-report-appeals.md | (this file) | — |
| Capture 1 (BOR) | work/captures/slice-appeals-bor-7pny-nedm.csv | 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5 | 120,697 |
| Capture 2 (Assessor) | work/captures/slice-appeals-assessor-y282-6ig3.csv | a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c | 42,070 |
| Universe | work/universe_pin10.txt | 4132a47e3b18a56e8edc6a500164adc4b977c3488741bd304ec65a63126e5bae | 5,137 pins |
| Schema evidence | work/schema_evidence.csv | (see file) | 11 candidates |

Probe evidence (all under work/views/):
- y282-6ig3.views.json (sha 323945d2...), 7pny-nedm.views.json (sha e2d86b3f...)
- catalog_q_appeals.json, catalog_q_bor.json, catalog_q_decision.json
- y282-6ig3.yearcounts.json, 7pny-nedm.yearcounts.json
- y282-6ig3.sample3.json, 7pny-nedm.sample3.json (format observation only)
- plus per-candidate .views.json for the 9 family-sweep datasets (shas in
  work/schema_evidence.csv)

Reproduction:
- sha256sum work/captures/*.csv  -> must equal the two shas above
- python3 work/census.py         -> re-derives rows/pins/years/fill (logic inline)

## NON-GOALS HONORED

No analysis of practitioners or owners; no joins to the dossier; no
characterization. No CRS queries. No git. No context-layer captures.
