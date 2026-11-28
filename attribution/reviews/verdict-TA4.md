# Verdict — TA4 (architect seat)

Header verdict: **SOUND-WITH-AMENDMENTS** (design intent sound — the reachable-window declaration is the right mechanism and the four ledger classes are the real ones — but NOT DISPATCHABLE until TA4-1..TA4-7 land; then TA4-8..TA4-13)

Lane/billing (verbatim per brief): cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.

ACTUAL metering surface observed at disk: opencode session DB `/home/greenknight/.local/share/opencode/opencode.db`, session `ses_de03c86e7ffeReGbbQyA5ATDrk` ("Review of VP1 value-panel capture charge"), model `tencent/hy4-flash` / provider `openrouter`. NO live cmd jsonl found (`~/.commandcode/projects/.../*.jsonl` newest = 16:25Z, none modified in the review window). Lane discrepancy between the dispatch directive and the observed surface is recorded, not resolved; the orchestrator's gate re-runs at disk.

Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
Charge sha256 (verified FIRST ACTION): ca4dfae5e8822894f258be4e7494a4e7efaa6bb1f05dd19d6291894b2fa4dfaf — FULL match, review proceeds.

Frozen inputs re-measured at disk:
- n2-corridor-axis.csv: `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79` — MATCH; 5,133 data rows = 5,133 distinct pin10 (classes: 745 CORRIDOR-COMMERCIAL / 2,170 RESIDENTIAL-STREET / 2,196 OTHER / 22 UNCLASSIFIABLE-ADDRESS). First line is a `# [SS]` caveat comment, not a header.
- deeds-parcels-wave1.csv: `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697` — MATCH; 841 data rows, 122 distinct pin10 (= the charge's "122 deed-corpus parcels", EXACT), 705 non-blank consideration, recorded_date 1985-07-30..2026-11-16.
- Chunk-log seed: `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` re-measured MATCH.

Pins read / declared absences: PINS 1–7 incorporated by reference from CHARGE-ATTR-T13R-PINPLACEMENT-v1 (read at disk; full text confirmed — metering, read-ordering, batching, write-first, flash tiering, cost accounting, continuation). Declared absences: source host/dataset-id/size-gate (absent from charge), ward-44 universe membership count (absent), chunk-log path+sha (absent), assessed-value source field (absent), arms-length source column (absent), per-surface window vocabulary (absent), ambiguities file (none exists at disk — ambiguities recorded in this verdict with both readings + evidence).

Meter turns (T1): T1 turns≈17/80 at axis-authoring start; ≈26/80 at verdict write (cap headroom; each batched shell call = one turn). Self-report only — gate re-runs.
Cost (measured at meter surface, not estimated): session `ses_de03c86e7ffeReGbbQyA5ATDrk` `cost=0.005158186` USD at first read; re-stated exact in close; 78,503 input / 3,278 output tokens at that read.

## A. EXECUTABILITY — CONDITIONAL PASS (TA4-1, TA4-2, TA4-3 BLOCKING)

**What resolves at disk.** Both frozen inputs carry path + full sha and both re-measure MATCH (header figures). The 122-deed claim is exact (122 distinct pin10 in 841 rows). Grain is declared: assessed panel = PIN × year, sales panel = PIN × transfer date. The reachable-window mechanism ("if the deepest open series starts later, the probe declares the reachable window and bulk proceeds on that declared window; shallower depth remains a named OPEN") is the *right* mechanism — it converts an era-coverage uncertainty into a pre-registered declaration instead of a silent narrowing. This is the design's strongest feature and should be kept.

**The Assessor and Clerk routes are real and probeable — but the charge never resolves them.** Disk evidence (read-only): host `datacatalog.cookcountyil.gov` with dataset ids `x54s-btds` (E13 residential, header `pin` plain 14-char, measured year coverage 1999–2026 in `e13e14-close.md`), `csik-bsws` (E14 commercial valuation, header `keypin` dashed 17-char, "2021-present"; captured 1,553 rows / 775 keypin / 744 pin10), `3723-97qp` (Assessor parcel addresses, situs + mailing, the CAP-E1/T13R route), `77tz-riq7` (parcel geometry). Clerk/CRS host `crs.cookcountyclerkil.gov` is captured with a chunk-log (`fetch_id,pin10,...,http_status,bytes,sha256,reason_code,evidence`; sha `69857ced…99a49`). So a seat *could* resolve both rungs — but the charge says only "Assessor open-data assessed-value archive (multi-year PIN-level files)" and "Clerk recorded-documents sales extract." Per FOLD-T-panel F2 (BLOCKING in N4/Z1/B1/T1), a source-ladder rung must name host + resolvable dataset identifier + size gate in the probe receipt. As written the seat invents the route, and FOLD-Z2P's reuse-first law (F5, third instance) is violated again at authoring time.

- **TA4-1 (BLOCKING): unresolved source ladder.** Exact text and replacement in AMENDMENTS.
- **TA4-2 (BLOCKING): "ward-44 universe" has no pinned membership.** Acceptance checks "every axis PIN" but no frozen input declares the axis as the universe. Four competing counts at disk: 5,133 distinct pin10 (axis, frozen input 1), 5,230 rows / 5,137 distinct pin10 (stage-8 universe, T13R l.25–26 / e13e14 close l.43), 744 distinct pin10 (e14 capture), 775 keypin (e14). N4 close additionally names non-parcel assessor-aggregate 99xx pins (`1421999001`, `1428999001`, `1429999001`) that must be excluded. A seat choosing 5,137 vs 5,133 changes every conservation denominator. TA4-2 fixes the universe at the 5,133 axis pin10 and states the exclusion rule.
- **TA4-3 (BLOCKING): the "assessed-value archive" rung names no field.** The only probed Assessor value surface (E14/csik-bsws) carries `finalmarketvalue`, `incomemarketvalue`, `totallandval`, `salecompmarketvalue_sf` — **market**-value fields, not certified/assessed value; E13 has no value column. The e22 panel keeps `mean_market_value` and `mean_certified_value` as *distinct* columns. The seat can therefore capture market value and label it assessed, feeding defect 1 directly. TA4-3 pins the source field(s) before bulk.

## B. SPEC COMPLETENESS — CONDITIONAL PASS (TA4-4 BLOCKING; TA4-8, TA4-9, TA4-10, TA4-11, TA4-12)

**Reachable-window declaration — right mechanism, not operational.** "The probe declares the reachable window and bulk proceeds on that declared window" names no fields, no verdict vocabulary, no freeze rule, and no *per-surface* window. Measured depth differs by surface: E13 residential rows span 1999–2026; E14 commercial rows are 2021/2024 only (792 rows 2024 / 761 rows 2021 in the captured file); CRS deed recorded_dates span 1985-07-30..2026-11-16 (so the charge's "1990-2026" would drop 1985–1989 rows with no stated rule). Assessed-window ≠ sales-window is the expected case, so a single "the year window" is ambiguous. TA4-4 ports the FOLD-Z2P F1 vocabulary (FEASIBLE / FEASIBLE-WINDOWED / INFEASIBLE) and requires a byte-stable probe with measured min/max year and row count per surface before any bulk.

**Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-8 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column (TA4-3 is the companion STOP before bulk).

**Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-9 pins the exact columns/values and the carry-verbatim rule.

**Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-5 supplies the closed reason vocabulary; TA4-12 adds the EXEMPT/DEFERRED ledger entry.

**Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-11 adds the basis carry rule.

**PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.

## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-6, TA4-7 BLOCKING)

**Panel conservation — one-sided and decorative as written.** "Every axis PIN present for every year in the reachable window OR an unmatched reason; FALSIFIER: any silent PIN-year." Two defects: (1) it never forbids a **ghost** PIN-year — a citywide row or a fabricated year outside the axis×window set passes; (2) "an unmatched reason" is an unbounded escape hatch — if every cell is labelled unmatched, the falsifier can never fire, which is exactly the "a gate that cannot fail is decorative" condition. TA4-5 makes it bidirectional, pins expected cells = 5,133 × window length, closes the reason vocabulary (SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED / UNCLASSIFIABLE-PIN), and enumerates each reason's count.

**Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-6 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.

**Determinism line — pass.** "Byte-identical re-runs of derived CSVs; FALSIFIER: sha drift" is two-sided and mechanical.

**Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-7 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).

**Byte-stable probe line — pass in intent, hardened by TA4-4.** "Window changed post-hoc without dated amendment" is a good falsifier once the window is a pinned, measured field set.

## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-10, TA4-11, TA4-12)

The four ledged classes are the **right four**: (1) assessed ≠ market + reassessment sawtooth; (2) non-arms-length transfers with verbatim flags; (3) pre-digital era-limited depth; (4) PIN-format drift. Each is a real failure mode for *this* capture, not generic padding. No false class to strike.

- **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-10 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.
- **Gap 2 — the [SS] situs/mailing basis is unledged.** T13R l.120–123 and the axis's first line both carry the situs-snapshot caveat, and the CAP-E1 route carries mailing addresses. The value panel would classify PINs by today's situs while the sale evidence is timestamped 1985–2026. TA4-11 adds the bounded citation + header-carry entry (no recomputation here).
- **Gap 3 — sales-vs-deeds grain is unledged.** Item 2 names non-arms-length transfers but not the document-vs-transfer multiplicity measured in C (118/122 pins multi-doc). TA4-6's key rule plus TA4-12's ledger entry close this.
- **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.

What is genuinely **not** a gap: pre-digital depth (item 3) is honestly "carried, never papered," and the reachable-window mechanism already prevents silent narrowing; deferred/exempt handling is added by TA4-9's reason vocabulary rather than a new computation.

## E. COST/TOKEN DISCIPLINE — CAP PLAUSIBLE, MECHANICS MISSING (TA4-7, TA4-13)

**Cap 150 (download-heavy) is plausible with headroom** if the probe stays bounded and bulk is mechanical: the closest disk precedent, E13+E14 (83,588 + 1,553 rows over 11+11 count-and-capture chunks), booked ~12 data turns in `e13e14-close.md` checkpoints; N2 closed a 70-cap workload (18,187-row classify + 6 re-cuts) inside bounds; Z3's 60 cap was made *fixed* after the fold found it self-adjusting. A two-surface, multi-year capture with small per-year files (E14 captured 1,553 rows total; deed corpus 841 rows) fits 150 comfortably **provided** the cap is fixed and per-leg budgets stop a runaway.

**But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-13 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).

**Measured cost of THIS verdict pass:** from the observed lane's DB (header's actual-surface line) — session `ses_de03c86e7ffeReGbbQyA5ATDrk`, `cost=0.005158186` USD at first meter read, re-stated exact in close. No estimates. Contrast with the verbatim dispatch directive (cmd/GOAT) under which no live ledger record was found for this window; recorded as a lane discrepancy, not silently reconciled.

## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-5, TA4-7, TA4-12

**Clean.** Non-goals are airtight and correctly single-home downstream work: no appreciation computation (later analysis charge), no tax bills (Treasurer capture), no narrative. Both frozen inputs are pinned by path **and** full sha (verified MATCH — no by-reference leak of the N1-A1 kind). The addressee-seat restriction (Assessor / Clerk / open-data hosts ONLY) is correct.

**No-citywide bar is not operational.** The objective says "for the ward-44 universe," and item 2 says "ward-44 universe only" for the assessed panel — but **item 3 (sales panel) omits the restriction**, and acceptance's panel-conservation checks only *coverage* of axis PINs, never *exclusion* of non-axis PINs. A citywide sales capture passes every written falsifier. FOLD-Z2P F4 binds the bar to the **recommended route** (the `$where`/`substring(... ) IN (axis pin10)` filter), not just to claims; TA4-2 and TA4-5 apply that here.

**R1-adjacent classes inherited and unhandled:** FOLD-T F2 (source ladder host/dataset) → TA4-1; FOLD-T F5 / FOLD-Z2P F8 (NO-FETCH + chunk-log form) → TA4-7/TA4-13; reuse-first law (FOLD-Z2P F5, FOLD-Z3 authoring admission) → TA4-1 declares seeds; probe-precedes-bulk is present but needs TA4-4's operational form. The "PIN-format drift (8/10/14-digit)" claim conflicts with measured 14-plain / 17-dashed — TA4-10 reconciles both readings.

Cross-surface consistency checked: the two surfaces VP1 extends are real and distinct — `e14-commval-ward-universe.csv` is 1,553 rows / 775 keypin / 744 pin10 with market-value fields and a 76-column schema; `e22-blockgroup-panel.csv` is 196 rows with `mean_certified_value` **and** `mean_market_value` as separate columns plus `_blank` counts for each. VP1's schema must not conflate them (TA4-5).

## AMENDMENTS (patch against the real file's line wrapping; apply in order)

**TA4-1 (BLOCKING — §SOURCE LADDER PRIMARY + FALLBACK).** Exact text to change:
```
- PRIMARY: Cook County Assessor open-data assessed-value archive
  (multi-year PIN-level files); Cook County recorded sales file
  1990-2026.
- FALLBACK: Clerk recorded-documents sales extract; any third-party
  archive ONLY with license line recorded and principal-visible in the
  probe.
```
Why: both rungs are genre names, not resolvable routes; FOLD-T-panel F2 makes this a blocking genre defect, and the reuse-first law (FOLD-Z2P F5) is violated at authoring time. The host and dataset ids exist at disk and are probeable. Replacement:
```
- REUSE-FIRST SEEDS (probe these before any new route; declared here per
  the reuse-first law): host `datacatalog.cookcountyil.gov` — dataset
  `x54s-btds` (E13 residential improvement; header `pin` plain 14-char;
  measured year coverage 1999–2026), `csik-bsws` (E14 commercial
  valuation; header `keypin` dashed 17-char; MARKET-value fields only —
  see TA4-3), `3723-97qp` (Assessor parcel addresses, situs + mailing),
  `77tz-riq7` (parcel geometry); Clerk/CRS host
  `crs.cookcountyclerkil.gov` (chunk-log seed sha
  69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49).
- PRIMARY: each rung is resolved in `vp1-source-probe.md` by host + dataset
  id + resource URL + `$select=count(*)` size gate + verbatim header row,
  with PASS or STOP declared before any bulk.
- FALLBACK: Clerk recorded-documents sales extract, probed identically.
  Any third-party archive is used ONLY with a license line recorded and
  principal-visible in the probe. No host outside the seeds without a
  probe receipt.
```

**TA4-2 (BLOCKING — §ANALYSIS item 2; universe + no-citywide route).** Exact text to change: `ward-44 universe only.` Why: acceptance says "every axis PIN" but no frozen input pins the membership; four competing counts exist at disk (5,133 axis / 5,230 rows & 5,137 pin10 stage-8 / 744 pin10 & 775 keypin e14 / 3 non-parcel 99xx pins), and the sales panel omits the ward restriction entirely, so a citywide capture passes every written falsifier. Replacement:
```
ward-44 universe only — DEFINED as the 5,133 distinct pin10 of frozen
input 1 (n2-corridor-axis.csv; measured 5,133 rows = 5,133 distinct
pin10). The stage-8 5,230 rows / 5,137 pin10, the e14 capture's 744 pin10
/ 775 keypin, and the 3 non-parcel assessor-aggregate 99xx pins are
context only, never the panel universe. BOTH output files AND the
recommended fetch route are bound to this set
(`substring(replace(keypin,'-',''),1,10) IN (<axis-pin10 chunks>)` or
`substring(pin,1,10) IN (<axis-pin10 chunks>)`); a citywide group-by or
any output row whose pin10 is outside the set is a gate FAIL (FOLD-Z2P F4).
```

**TA4-3 (BLOCKING — §PRIMARY OBJECTIVE; source-field STOP).** Exact text to change:
```
Capture the per-parcel value time series for the ward-44 universe:
assessed (certified) value per PIN per year and recorded sale price per
PIN per transfer, 1990-2026 where the source offers it — the panel
that turns the narrative's turnover facts into appreciation facts.
```
Why: the only probed Assessor value surface exposes market-value fields, so the seat can transcribe market value under an "assessed" label — the exact basis laundering defect 1 warns of. Replacement (append after the same opening sentence):
```
SOURCE-FIELD PIN: the assessed-value rung names the exact published
field(s) for certified/assessed value in the probe receipt. The only
probed Assessor value surface at disk (E14/csik-bsws) exposes
`finalmarketvalue`, `incomemarketvalue`, `totallandval`,
`salecompmarketvalue_sf` — MARKET-value fields; e22 keeps
`mean_certified_value` distinct from `mean_market_value`. If the
reachable rung offers market value ONLY, the probe declares that rung
INFEASIBLE and STOPs; market values are NEVER transcribed into
`vp1-assessed-panel.csv`. Both readings and this evidence are recorded
in the close (see TA4-8).
```

**TA4-4 (BLOCKING — §SOURCE LADDER GRAIN CHECK IN PROBE; window declaration).** Exact text to change:
```
- GRAIN CHECK IN PROBE: PIN grain with YEAR coverage back to at least
  2000; if the deepest open series starts later, the probe declares
  the reachable window and bulk proceeds on that declared window
  (shallower depth remains a named OPEN, never silently narrowed).
```
Why: no fields, no verdict vocabulary, no freeze rule, and one window for two surfaces whose measured depth differs (E13 1999–2026; E14 2021/2024; CRS deeds 1985-07-30..2026-11-16). Replacement:
```
- GRAIN CHECK IN PROBE: PIN grain with YEAR coverage back to at least
  2000; if the deepest open series starts later, the probe declares the
  reachable window and bulk proceeds on that declared window (shallower
  depth remains a named OPEN, never silently narrowed). DECLARATION FORM:
  byte-stable `vp1-source-probe.md`, frozen BEFORE bulk, with one row per
  surface (assessed / sales): source dataset id, measured min year, max
  year, row count, file identity. Verdict vocabulary is CLOSED —
  `FEASIBLE` (surface covers 2000–2026), `FEASIBLE-WINDOWED` (measured
  [start,end] declared, sub-2000 depth carried as named OPEN),
  `INFEASIBLE` (no PIN-year value row reachable; that surface STOPs).
  Any other window language = gate FAIL. The declared window changes
  only by dated amendment; post-hoc change without one fires the
  existing acceptance falsifier.
```

**TA4-5 (BLOCKING — §ACCEPTANCE panel-conservation line).** Exact text to change:
```
- [ ] Panel conservation: every axis PIN present for every year in the
      reachable window OR an unmatched reason; FALSIFIER: any silent
      PIN-year.
```
Why: one-sided (ghost cells pass) and decorative (an all-"unmatched" panel can never fail). Replacement:
```
- [ ] Panel conservation (bidirectional): `vp1-assessed-panel.csv`
      contains every axis PIN (5,133) for every year of that surface's
      declared window — expected cells = 5,133 × window length — each
      cell either a value row or a reason from the CLOSED vocabulary
      SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED /
      UNCLASSIFIABLE-PIN, each reason's count enumerated; and NO cell
      outside axis×window, NO duplicate PIN-year, NO silent unmatched
      (an all-unmatched panel FAILS). FALSIFIER: any silent PIN-year, any
      ghost cell, any duplicate, or any reason outside the vocabulary.
```

**TA4-6 (BLOCKING — §ACCEPTANCE cross-check line + §ANALYSIS item 4).** Exact text to change (acceptance):
```
- [ ] Sales cross-check vs wave-1 consideration enumerated
      bidirectionally. FALSIFIER: absorbed delta.
```
Why: no match key, no grain rule, no tolerance; 841 deed documents on 122 pins (118 multi-doc, max 28; 116 with >1 consideration row) make pin-only matching absorb many deeds into one sale — the named falsifier cannot fire. Replacement:
```
- [ ] Sales cross-check vs wave-1 consideration on the 122 deed-corpus
      pins, key = (pin10, recorded_date calendar year), one sale row to
      one deed row. Universe pinned: 122 pins, 841 deed rows, 705
      consideration-bearing rows, values $0..$22,716,500, 118/122 pins
      multi-doc (max 28). Enumerate matched, sales-without-deed,
      deed-without-sales, and delta bands ($0 exact / <$1k / $1k–$100k /
      >$100k / blank-consideration) in BOTH directions; totals reconcile
      to 122 / 841 / 705. FALSIFIER: any delta outside a band, any
      unenumerated row, or any many-deeds-to-one-sale absorption.
```
And ANALYSIS item 4 gains the same key/grain line: `key = (pin10, recorded_date calendar year); one sale row ↔ one deed row; basis BRIDGE 831 / TOKEN 10 carried from the frozen file.`

**TA4-7 (BLOCKING — §ACCEPTANCE chunk-log line).** Exact text to change:
```
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.
```
Why: no path, no expected sha, no named event; precedent (FOLD-T F5, FOLD-Z2P F8) requires the operational form. Replacement:
```
- [ ] Zero network fetches outside the probe: no web_fetch, web_search,
      curl, or other HTTP tool call beyond declared probe/capture rows;
      the only network-host strings in the session are inert text
      already in frozen inputs (`datacatalog.cookcountyil.gov`,
      `crs.cookcountyclerkil.gov`) or declared capture URLs. The seat
      records a value-panel chunk-log at
      `attribution/captures/value-panel-v1/chunk-log.csv` (schema:
      fetch_id,dataset,pin10,kind,planned_at,status,url,http_status,
      bytes,row_count,sha256,reason_code,evidence; retries counted) and
      re-measures its sha at gate AND at close, asserting equality;
      the CRS seed `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
      is re-measured unchanged. FALSIFIER: any undeclared fetch event,
      any chunk-log sha change between gate and close, or any foreign
      host.
```

**TA4-8 (§ANALYSIS item 2 + §DEFECT LEDGER item 1; basis column + ambiguity).** Exact text to change: `certified/assessed value (as published, township-year basis noted)` Why: the charge uses "assessed (certified)" and "certified/assessed" while the reachable surface exposes market fields and e22 keeps certified and market separate — two readings with evidence, recorded not resolved. Replacement:
```
certified/assessed value (as published, township-year basis noted; add
per-row columns `basis` ∈ {CERTIFIED, ASSESSED, MARKET} and
`reassessment_township_year` — the exact source field is pinned in the
probe per TA4-3. AMBIGUITY RECORDED: reading (a) certified/assessed
value per charge l.15–17/l.42–43 and e22 `mean_certified_value`; reading
(b) market value per E14/csik-bsws `finalmarketvalue`/`incomemarketvalue`/
`totallandval` and e22 `mean_market_value`; both carried, never silently
merged, and reading (b) alone triggers the TA4-3 STOP).
```

**TA4-9 (§ANALYSIS item 3; arms-length columns).** Exact text to change:
```
3. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type,
   arms-length flag as published (multisale/quit-claim flags carried
   verbatim, never reclassified).
```
Why: no source column named; the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148 etc.) but no arms-length flag, so the seat invents one or reconstructs it from deed type — a reclassification the charge forbids. Replacement:
```
3. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type,
   arms-length flag as published. The probe pins the EXACT sales-file
   columns and value vocabulary for the arms-length / multisale /
   quit-claim indicators; those values are carried verbatim into named
   columns with no derived or inferred flag, no reclassification, and
   blanks recorded as blank (never defaulted to arms-length). Deed type
   from the Clerk/deeds route is a separate column, not an arms-length
   proxy.
```

**TA4-10 (§DEFECT LEDGER item 4; normalization + schema drift before bulk).** Exact text to change:
```
4. PIN format drift across source years (8/10/14-digit) handled by an
   explicit normalization rule recorded in the close.
```
Why: the rule is deferred to the close (inventable at runtime), and measured drift is 14-plain vs 17-dashed keypin with `replace(keypin,'-','')` required (bare-14 filter silently returns zero), plus township-name drift ("Lake" vs "Lake View") and year-dependent schema blanks in the 76-column E14 file. Replacement:
```
4. PIN format drift — normalization DECLARED IN THE PROBE, before bulk,
   not at close: `pin10 = substring(replace(<pin-field>,'-',''),1,10)`
   with the pin field named per dataset (`pin` for x54s-btds, `keypin`
   for csik-bsws); a bare-14 filter on keypin silently returns zero and
   is forbidden. The charge's "8/10/14-digit" phrasing is retained as a
   hypothesis, not a finding — the measured shapes are plain-14 and
   dashed-17. Year-to-year column-schema drift (E14: 76 columns, e.g.
   `finalmarketvalue` blank 84/1,553, `taxdist` blank 761/1,553) and
   township-name drift ("Lake" 2021 vs "Lake View" 2024) are carried as
   per-row `source_year` / `township_raw` values; any new column shape
   STOPs the affected year and is declared as an OPEN, never coerced.
```

**TA4-11 (§DEFECT LEDGER append item 5; [SS] + sawtooth carry).** Exact text to change: the item-4 line (as amended by TA4-10), then append:
```
5. Situs/mailing basis and reassessment sawtooth are basis facts, not
   data errors: axis and T13R bridge are the 2026 SITUS snapshot with
   `[SS]` caveat (year-of-address not asserted), while the CAP-E1/3723-97qp
   route carries mailing addresses; the value route's address basis is
   declared in the probe. Every `vp1-assessed-panel.csv` row carries the
   `reassessment_township_year` and `[SS]` header caveat so a later reader
   cannot narrate a reassessment jump as appreciation (T13R l.120–123,
   e13e14 close l.330 structural-absence rule).
```

**TA4-12 (§DEFECT LEDGER append items 6–8; deferred/exempt, grain, no-citywide, basis).** Exact text to change: end of item 5 (as appended above), then append:
```
6. Deferred/exempt and class-changed parcels may have no value row;
   they are carried as the closed reason classes EXEMPT-DEFERRED and
   CLASS-CHANGED, never as silent absences.
7. Sales-vs-deeds grain: the frozen corpus is 841 deed DOCUMENTS on 122
   pins (118 multi-doc, max 28); a sale record is a different grain and
   the TA4-6 key prevents document multiplicity from being absorbed into
   one sale.
8. Basis ambiguity (assessed/certified vs market) and the no-citywide
   route bar are gate conditions per TA4-3/TA4-8 and TA4-2, not claims.
```

**TA4-13 (§PINS line; fetch mechanics + fixed cap).** Exact text to change: `Cap 150 (download-heavy).` Why: a cap without an instrument, size gate, chunk-log schema, retries count, planned-vs-actual table, and stop rule is decorative (FOLD-Z3 F2) and the charge has none. Replacement:
```
Cap 150 FIXED (download-heavy): probe ≤25 turns; assessed bulk ≤60;
sales bulk ≤40; cross-check/close ≤25. Exceeding a leg's sub-budget or
the aggregate 150 forces write-first completion and STOP, with a
continuation scoped to missing sections only (PINS 7). Fetch mechanics
are real: one named instrument with pre-persist 5MB enforcement
(HEAD/max-filesize), every request row in `chunk-log.csv` (schema per
TA4-7), retries counted against the leg budget, and a planned-vs-actual
table in the close. T1 turns logged per PINS 1; costUsd measured from
the persisted lane ledger per PINS 6.
```

**What is sound and needs no amendment:** the reachable-window mechanism itself, the probe-before-bulk ordering, the two frozen-input pins (both MATCH), the non-goal set, the determinism falsifier, the verbatim-flag discipline in intent, and the four real defect classes. The amendments make these executable; they do not replace the design.

## CLOSING

Verdict restated: **SOUND-WITH-AMENDMENTS — NOT DISPATCHABLE as written.** TA4-1..TA4-7 are blocking text repairs; TA4-8..TA4-13 make the design auditable and keep the cap honest. Every amendment is patch-ready against the real charge text; no charge was edited, no sibling verdict was read, no fetch was made, and this is the only file written (containment: `attribution/reviews/verdict-TA4.md`).

Meter turns (T1): ≈32/80 at close — cap intact, no mid-air scope expansion.

Final measured cost (observed lane, not estimated): opencode session DB `/home/greenknight/.local/share/opencode/opencode.db`, session `ses_de03c86e7ffeReGbbQyA5ATDrk`, model `tencent/hy4-flash` / provider `openrouter` — `cost_usd = 0.0131334175` at close (98,366 input / 16,253 output tokens), versus `0.005158186` at first read. The dispatch directive's verbatim lane (cmd → api.commandcode.ai → GOAT) is recorded above; no live cmd ledger record exists for this review window, so the gate must treat this cost line as the observed-surface measurement, not a cmd-ledger figure.

Handoff to the engineer seat: the design is salvageable as-is; do not re-derive the universe or the source route — TA4-1/TA4-2/TA4-3 hand you the disk-measured seeds and counts. Verify each amendment's "why" at disk before accepting it; report any measured disagreement rather than tuning to my figures.

JUDGE-COMPLETE
