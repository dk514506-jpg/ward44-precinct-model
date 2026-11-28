---
charge_id: CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1 (amended per FOLD-VP1-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27; amendments per team panel
  fold (TA4/TE4/TJ4 — all BLOCKING-set merged).
addressee seat: one capture seat (datacatalog.cookcountyil.gov and
  crs.cookcountyclerkil.gov ONLY — hosts per the pinned seed list)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/value-panel-v1/

## PRIMARY OBJECTIVE
Capture the per-parcel value data for the ward-44 axis universe the
sources actually support, under a REACHABLE-WINDOW declaration made at
probe time: (1) MARKET value per PIN per assessment year from the
Assessor commercial/residential valuation surfaces (the only per-PIN
value fields that exist at disk); (2) recorded sale price per PIN per
transfer from the CRS/recorded-deeds surface; (3) per-PIN CERTIFIED
(assessed) value is UNKNOWN-AVAILABLE-AT-DISK: no named surface carries
it at per-PIN grain (measured — see HARD STOP below). The probe
determines whether a per-PIN certified-value source exists; if not,
that leg is EMPTY: unreachable-digitally, named for a later capture —
never sourced from the block-group panel, never silently substituted
with market value.

## HARD STOP (certified value — measured panel finding)
Per-PIN certified value is reachable from NO surface at disk: E14
exposes MARKET fields only (finalmarketvalue/incomemarketvalue/
totallandval/salecompmarketvalue_sf); E13 has no value column; e22's
mean_certified_value is complete (196/196) but at BLOCK-GROUP grain.
THEREFORE: the probe MUST resolve whether a per-PIN certified-value
dataset exists (Assessor certified-value archive or equivalent) BEFORE
any bulk fetch. If the probe resolves it, capture per the ladder. If it
does not, the certified leg is EMPTY: unreachable-digitally (declared
with the probe citation), the market-value and sales legs proceed
unaffected, and NO market value is ever labeled as assessed value.

## SOURCE LADDER (probe before bulk; dataset ids measured at disk)
- REUSE-FIRST SEEDS (measured at disk by the panel): host
  datacatalog.cookcountyil.gov — dataset x54s-btds (E13 residential
  characteristics, year coverage 1999-2026, 2,925 pin10; pin column is
  plain 14-char), csik-bsws (E14 commercial valuations, 2021-present,
  keypin dashed 18-char → dash-strip substring(replace(keypin,'-',''),
  1,10) = 10-char pin10; 744 pin10 ALL inside the axis set),
  3723-97qp (parcel addresses), 77tz-riq7 (parcel geometry); manifest
  templates of record in attribution/captures/e6e7-source-manifest.csv
  (substring(...) IN ({chunk_pins}), 11 chunks each; size gates 20,000
  E13 / 5,000 E14 per chunk).
- SALES: crs.cookcountyclerkil.gov recorded-deeds surface (the T13D/N3
  route of record; chunk-log conventions exist at
  attribution/captures/crs-deeds-wrecking-v1/). NOTE: the recorded-deed
  file contains 158 exact duplicate full rows (683 distinct of 841) —
  row-ordinal identity governs any count.
- The probe declares the reachable year window per surface BEFORE bulk
  (E13 measured 1999-2026; E14 measured 2021/2024 only; CRS measured
  1985-2026) — the declared window is never silently narrowed.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
   (THE universe: 5,133 axis pin10 — not 5,137, not 744/775; the 99xx
   aggregate pins are excluded from the universe and reported in the
   census)
2. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
   (recorded consideration cross-check; ROW-ORDINAL identity + explicit
   dedup declaration govern all counts: 841 rows total, 683 distinct
   full rows, 705 consideration-bearing of which 570 distinct
   (pin10, doc_number, consideration) — both raw and distinct
   denominators enumerated, never a single one)
3. attribution/captures/e6e7-source-manifest.csv
   sha256 a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6
4. attribution/captures/e6-details/ (318 JSONs; container invariant =
   file count 318 + per_file sha map per the N4 panel finding)
5. e13/e14 surfaces: attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   and attribution/captures/e14-commval-ward-universe.csv
   sha256 439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211
   (the value-reachability basis: union 3,589 pin10; 1,544 axis pins
   have NO value row on either surface — declared, reason-coded, never
   "unmatched")

## ANALYSIS (pre-registration)
Under captures/value-panel-v1/:
1. vp1-source-probe.md (FIRST deliverable; byte-stable): per-source
   resolution row (host, dataset id, format, size ceiling, PIN-join
   field verified on sample), the reachable year window per surface,
   the certified-value availability verdict (resolves / EMPTY:
   unreachable-digitally), and the 5,133-axis-universe declaration.
   STOP-until-resolved: no bulk fetch before every rung is resolved.
2. vp1-assessed-panel.csv (certified leg — ONLY if the probe resolves a
   per-PIN certified source): PIN × year → certified value as
   published, township-year basis noted. E13 year column is
   MIXED-FORMAT (74,748 plain + 8,840 float-strings like '2024.0') —
   the year-normalization rule is pinned in the close before parsing.
3. vp1-market-panel.csv: PIN × assessment year → finalmarketvalue (as
   published) from E14 refresh fetches ONLY for axis PINs where the
   on-disk E14 lacks the year (measured: E14 holds 2021/2024 only —
   if the source offers no other years, the reachable window is 2021/
   2024 and is declared, never widened by assumption).
4. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type
   (doc_type_normalized as published: WARRANTY 366 / QUIT CLAIM 148 /
   TRUSTEES 139 / DEED IN TRUST 93 / SPECIAL WARRANTY 43 / TRUST DEED
   27 across the wave-1 surface), consideration blank = BLANK (136
   raw blank rows stay blank, never 0). Arms-length: no published
   flag exists — doc-type is carried as the only published signal,
   and the cross-check counts both raw and distinct denominators
   (row-ordinal identity).
5. vp1-crosscheck.csv: captured sales vs wave-1 consideration —
   census on BOTH raw (841/841 rows) and distinct (683/570) grains
   with the dedup declaration; key = (pin10, doc_number,
   consideration) at distinct grain plus row-ordinal identity at raw
   grain; matched/unmatched/delta enumerated bidirectionally.
6. close-VP1-value-panel.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; certified-value verdict
      declared before any bulk. FALSIFIER: bulk against an unresolved
      rung, or market value labeled assessed.
- [ ] Universe: every capture row's pin10 ∈ the 5,133 axis set;
      conservation reason-coded per cell (value-present / no-value-row
      on any surface / out-of-reachable-window), 1,544 no-value-row
      class declared. FALSIFIER: any silent PIN-year, any pin-year
      counted twice at the same grain, or any non-axis PIN captured.
- [ ] Cross-check enumerates BOTH raw and distinct denominators with
      the dedup declaration; FALSIFIER: a census reconciling to a
      duplicate-inflated single denominator, or an absorbed delta.
- [ ] Consideration blanks stay blank. FALSIFIER: any blank coerced
      to 0.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] Fetch discipline: hosts ONLY datacatalog.cookcountyil.gov and
      crs.cookcountyclerkil.gov (pinned before first fetch per host);
      chunk-log one row per fetch incl. retries; no >5MB unsized
      bulk (size ceiling declared in the probe). FALSIFIER: foreign
      host, unsized bulk, or chunk-log sha drift.

## NON-GOALS
No appreciation computation (later analysis charge); no narrative; no
block-group substitution for per-PIN data; no citywide aggregation;
R-B3 binds.

## DEFECT LEDGER
1. Assessed value ≠ market value ≠ sale price — three distinct
   quantities; the close states which was captured where, never
   conflated.
2. E14's two assessment snapshots (2021/2024) are NOT a series;
   paired deltas only where both years exist for a PIN.
3. Sales files carry non-arms-length transfers; published doc-type is
   the only signal, carried verbatim.
4. Pre-digital sales depth is era-limited; the reachable window is
   declared in the probe, 1990s depth may be partial — carried.
5. PIN-format drift (8/10/14-digit sources; keypin 18-char dashed) is
   handled by the explicit normalization rule recorded in the close.
6. The value surfaces reach only 3,589 of 5,133 axis pins — the 1,544
   no-value-row class is a first-class close figure (corridor and
   precinct composition of the gap reported).

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1
(sha256 ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74
— verify at gate; on mismatch STOP and report, do not substitute).
Session persisted; cost measured from the lane's metering surface
(opencode session DB / cmd jsonl — never estimated). Tiering: flash tier.
Cap 150 (download-heavy).