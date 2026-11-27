---
charge_id: CHARGE-ATTR-N1-NARRATIVE-SKELETON-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: "step back and reassess
  our data relative to our narrative for Lakeview... historical grand
  narrative can focus on Southport, Belmont, Halsted, and the residential
  streets nestled nearby... outline the process of gentrification since
  the 90's."
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/memos/

## PRIMARY OBJECTIVE
Author the narrative skeleton memo for the Lakeview grand narrative
(Southport, Belmont, Halsted, and the adjacent residential streets,
gentrification since the 1990s): one document that states the storyline
the gated data can support TODAY, maps every claim to a gated artifact
and row key, pins the binding caveats, and names every OPEN with the
capture that would resolve it. This memo is the map for the N2/N3
stages — it must not assert anything the gated data does not carry.

## GOALS
- G1: Storyline spine — the 90s entry phase → 2000s appreciation/turnover
  → 2006-08 + 2012-15 demolition bands → redevelopment/renewal, expressed
  as a sequence of testable claims, one paragraph each.
- G2: Claim-trace appendix — every claim mapped to artifact + row key,
  exactly per MEMO-T13M convention; any claim resting on a T13DC-chain
  or T13F2-pair row carries that row's completeness label
  (TRUNCATION-SUSPECT / shared-doc / NEAR-only) inline with the trace
  — lower-bound facts are never transcribed as headline facts.
- G3: OPEN list with named captures (corridor-basis baseline capture
  = N3; value panel; commercial turnover), now narrowed by the N2
  corridor cut: any OPEN the corridor tables resolve is moved from
  OPEN to GROUNDED with its trace; anything they cannot resolve stays
  OPEN with its capture.
- G4: Binding caveats section: (a) the 1999 renovation-onset artifact
  (403/600 FIRST-YES-PIN onsets sit in 1999 = first-snapshot year, not
  a wave — the condition series cannot see pre-1999 state; recount
  rule: rows in e19-renovation-onsets.csv with record_type=
  FIRST-YES-PIN and year=1999, expected 403; the file's 600
  FIRST-YES-PIN rows are the onset universe and the ONSET-YEAR
  aggregate rows are the file's own year roll-up — never re-cut); (b) demolition-selection
  bias of the deed corpus (841 deeds on 122 wrecking-adjacent parcels —
  it samples the redevelopment end, not ordinary turnover); (c) [SS]
  situs-snapshot caveat inherited from T13M; (d) name law (RECURRING-NAME
  facts, never identities; R-B3).

## FROZEN INPUTS (read-only; verify sha FIRST ACTION)
1. attribution/memos/MEMO-T13M-demolition-readout.md — the destruction
   readout (precinct/time concentration, 6.8× transition contrast, OPENs).
   sha256 (verify at gate):
   a30a7646e6987ac4e239c416b2823384d703c8abfc23f296c1cb0a22fdf03bcf
   (current on-disk value post-T13MF C20 remedy; seat re-measures with
   sha256sum, records in gate AND close, and STOPS on any mismatch —
   the ledger close-time value b9d298fd… is superseded and must not be
   substituted).
2. attribution/analysis/t13l-lag/ — signed wrecking→renovation precedence
   (t13l-pin-join.csv, t13l-precedence-census.csv, t13l-lag-distribution.csv).
3. attribution/analysis/t13f2-flippers/ — flip readout (DIFFUSE both
   sides; t13f2-summary.md + CSVs).
4. attribution/analysis/t13dc-deed-chain/close-T13DC-deedchain.md —
   deed chains, accumulation DIFFUSE, timing bands.
5. attribution/analysis/condition-transitions/e19-renovation-onsets.csv
   sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126
6. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
7. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b
   (corridor ROW counts on the 18,187-row file: Belmont 733, Halsted
   535, Clark 411, Southport 343 — ROWS, not distinct parcels (5,133
   distinct pin10 file-wide; 1,051 multi-row pin10s; UNKNOWN + blank
   addresses counted, never silently dropped); multi-address pin10s
   take the CORRIDOR-COMMERCIAL-wins precedence per N2, the affected
   count reported. [SS] attaches: all counts classify by the 2026
   situs snapshot, not year-of-narrative geography.)
8. attribution/captures/tif-pdfs-text/ (corridor commercial context,
   qualitative use only, cited not quantified unless a table is derived)
9. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
10. attribution/analysis/n2-corridor/n2-deeds-by-corridor.csv
   sha256 662b2d1645f07eb6fb4669dd75e3d1b3a989c9d436b1b9c7d9b5f54aace55026
11. attribution/analysis/n2-corridor/n2-wrecking-by-corridor.csv
   sha256 56ec6ad4b6aa2ade73d0b4a307c5556970be8556bba47e88781dcd34f15dca09
12. attribution/analysis/n2-corridor/n2-onsets-by-corridor.csv
   sha256 f900fb9d4d2dbc47d8841ff196d6b54a8e99b3dea2ed1a02f49a67d7fd54e982
13. attribution/analysis/n2-corridor/n2-lag-by-corridor.csv
   sha256 9ef9e92ec8c15d9699a6662c2057712a60d4a917764f37895c8d17fb7d0dee94
14. attribution/analysis/n2-corridor/n2-flips-by-corridor.csv
   sha256 1852bbf76af56d040170a37f25ab4b3dd8c343cb9feaea012d8ce190fce068ea
15. attribution/analysis/n2-corridor/n2-summary.md
   sha256 7e16fdc65b4c86c81791ea2ceb286953a42afbcc0fd38354c46cdf02d907cc3f
16. attribution/analysis/n2-corridor/close-N2-corridor.md
   sha256 f4a8e95973c171f79f2bc24c739257adeb95c0418c634cc9a799254c3cd0be7e
   (the gated N2 corridor cut: axis 5,133 pins; deeds 841; wrecking
   509-BRIDGE-BASIS; onsets 600 FIRST-YES-PIN incl. the 403
   FIRST-SNAPSHOT-ARTIFACT band; T13L lags 97; flips 192)

## ACCEPTANCE (falsifier each)
- [ ] Every numeric claim in the memo traces to artifact+row key;
      FALSIFIER: any claim whose row key fails to reproduce at disk.
- [ ] Every OPEN names its capture; FALSIFIER: an OPEN without a named
      resolution path.
- [ ] Every corridor figure traces to an N2 frozen input cell and
      reproduces at disk; a corridor statement with no N2 cell is
      marked PENDING-N2. FALSIFIER: any corridor figure that fails to
      reproduce from inputs 9-16.
- [ ] Caveats G4a-d appear verbatim in the binding-caveats section;
      FALSIFIER: any narrative sentence whose evidential basis contradicts
      a caveat.
- [ ] No claim uses identity/intent/beneficial-owner language (R-B3);
      FALSIFIER: any such sentence.
- [ ] Determinism: the memo is re-written by re-running the same
      trace procedure (not by paraphrase); byte-identical re-write on
      re-run. FALSIFIER: sha drift.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or any
      HTTP tool call; the only network-host strings in the session are
      inert text already present in frozen inputs. The seat re-measures
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256
      (69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49)
      at gate and at close and asserts equality. FALSIFIER: any
      fetch/search tool event or any chunk-log sha change.

## NON-GOALS
No new computation over raw corpora beyond reading the gated analysis
outputs (joins/derivation belong to N2/N3); no network fetch; no memo
edits to MEMO-T13M (read-only); no charge authoring.

## DEFECT LEDGER
1. The narrative's 90s entry phase is evidence-thin on CONDITION data
   (see G4a) — carried as caveat, not papered over.
2. Appreciation/price claims are unsupported absent a value panel — the
   skeleton must phrase value language as OPEN, never asserted.
4. Situs-snapshot classification ([SS], N2-parallel): every corridor
   count above classifies parcels by their 2026 assessor address; a
   parcel renumbered/re-addressed since the 90s classifies by today's
   street. Corridor-composition language carries [SS] inline;
   year-of-narrative geography is never asserted.
3. Corridor-level statements are cut (N2 gated; frozen inputs 9-16)
   — corridor claims ground in those tables per the READ RULE;
   anything beyond them stays a marked PENDING-N2 hypothesis.
   READ RULE: the seat reads ONLY the 16 frozen inputs above; N3
   outputs do not exist at dispatch and are never awaited, fetched, or
   assumed. Corridor statements ARE grounded — but only in frozen
   inputs 9-16, and only as those tables state them (counts, rates,
   bands, EMPTY declarations); a corridor figure that does not appear
   in an N2 table is a PENDING-N2 hypothesis or an OPEN, never derived
   here. The 1999 band is read as FIRST-SNAPSHOT-ARTIFACT censoring,
   never a wave peak; wrecking figures are 509-BRIDGE-BASIS (the 3
   T13B token placements excluded per the N2 ruling), never silently
   restated as 512.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 40 (memo authoring from gated outputs). Session persisted; costUsd
measured. Tiering: flash tier.
