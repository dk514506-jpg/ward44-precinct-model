# Close — T13-N ownership census leg

status: COMPLETE
seat: T13-N (analysis; single station)
charge: attribution/CHARGE-ATTR-T13N-OWNERSHIP-v1.md
charge_sha256: 532a2a8104eab514b4d3870761ed2f44555cd313683454de78a0cfc07fee845c
charge_sha16_pin: 532a2a8104eab514 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Gate verification

- Charge sha256 `532a2a8104eab514b4d3870761ed2f44555cd313683454de78a0cfc07fee845c`; sha16 `532a2a8104eab514` MATCH (first action; the brief's path `attribution/attribution/…` is doubled — actual file at `attribution/CHARGE-ATTR-T13N-OWNERSHIP-v1.md`).
- Frozen input 1 `attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv` sha256 `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329` MATCH (18,336 rows).
- Frozen input 2 `attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv` sha256 `32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a` MATCH (509 data rows).
- Frozen input 3 `attribution/analysis/t13-demolition/` T13B outputs — present, byte-unchanged (read-only use; `t13-contact-census.csv`, `t13-placement-census.csv` consulted against wave-manifest rows T13B-*).
- Frozen input 4 `attribution/analysis/owner-donor-bridge/` E20 name universes — present; `e20-match-census.csv` and `e20-matched-detail.csv` schema read. The E20 universe source files (donor / owner / lobbyist-client) were read from their origin paths named in `e20-match-census.csv` INPUT-CENSUS rows.

All four frozen inputs verified before any computation. No STOP condition arose.

## Declared conventions (before computation)

Frozen in `t13n-normalization-rules.csv`, declared before any matching:

- **CASE** — case-fold to UPPER before tokenizing.
- **PUNCTUATION-STRIPPED** — declared class `.,#&'()-/_` replaced by space, then split.
- **WHITESPACE** — collapse runs, trim ends.
- **UNIT-DESIGNATOR-STRIPPED** — a designator (`#, APT, APARTMENT, UNIT, STE, SUITE, FL, FLOOR`) is stripped only when followed by a **numeric** unit token. This deliberately does NOT truncate entity names (`MELROSE APARTMENT LLC` stays intact). A defect caught and fixed in this seat's own first pass.
- **NO-SUFFIX-STRIPPING** — entity suffixes (`INC, LLC, CORP, LTD, CO`) are NOT stripped. This is the deliberate T13N defect class 1 boundary: `PRECISION EXCAVATION L L C` and `PRECISION EXCAVATION LLC` remain distinct keys. Consequence reported, not hidden.
- **NO-INITIALS-EXPANSION / NO-NICKNAME-FOLDING / MATCH-POLICY EXACT-NORMALIZED-STRING** — no fuzzy matching; unmatched stays unmatched.
- **T13R-RULE-INHERITANCE** — case/punctuation normalization inherited from the T13R rule set; name suffix/initial rules added as declared above.

Definitions fixed before computation:
- **Wrecking row** = `permit_type == "PERMIT - WRECKING/DEMOLITION"` (653 rows; T13B/T13R definition, unchanged).
- **OPERATOR** = `contact_2` slot (550 `WRECKING CONTRACTOR` + 100 `GENERAL CONTRACTOR` + 3 `WEB APPLICANT`).
- **OWNER/FILER** = `contact_1` slot (uniformly `OWNER` on all 653 rows).
- **Placed basis (512)** = 3 pin10-token placements (T13B) + 509 exact-normalized-address bridge placements (T13R), taken verbatim from the frozen T13R bridge file.
- **Two reportable name bases, never merged**: (a) `t13n-operator-census.csv` on the VERBATIM name; (b) `t13n-operator-census-normalized-basis.csv` on NAME-NORM v1. Verbatim fragmentation is visible in (a); (b) is a declared name-grouping basis, not an identity claim.

## Operator census (653 wrecking rows)

`t13n-operator-census.csv` (verbatim basis) and `t13n-operator-census-normalized-basis.csv` (NAME-NORM v1 basis).

Verbatim basis:

| slot | distinct verbatim names | single-permit names | top-1 | top-3 | top-5 | top-10 |
|---|---|---|---|---|---|---|
| contact_1 (OWNER) | 477 | 382 | 11 (1.68%) | 31 (4.75%) | 48 (7.35%) | 71 (10.87%) |
| contact_2 (OPERATOR) | 117 | 44 | 71 (10.87%) | 197 (30.17%) | 265 (40.58%) | 330 (50.54%) |

NAME-NORM v1 basis (declared grouping; denominators 653 / 512):

| slot | distinct norm names | keys split across variants | top-1 | top-3 | top-5 | top-10 |
|---|---|---|---|---|---|---|
| contact_1 | 470 | 7 | 11 (1.68%) | 31 (4.75%) | 48 (7.35%) | 72 (11.03%) |
| contact_2 | 105 | 3 | 73 (11.18%) | 201 (30.78%) | 273 (41.81%) | 341 (52.22%) |

Top operators (NAME-NORM v1, contact_2, n of 653 / placed of 512):
`TAYLOR EXCAVATING CONS` 73/63 (11.18%/12.30%), `QUALITY EXCAVATION` 66/51 (10.11%/9.96%), `PRECISION EXCAVATION L L C` 62/52 (9.49%/10.16%), `PRO EXCAVATING INC` 52/47 (7.96%/9.18%), `VIEWPOINT SERVICES INC` 20/19 (3.06%/3.71%), `DEMOX` 16/14.

Blank contacts: **0**. Every wrecking row carries a non-blank name in both slots, so the blank-contact class is present as an explicit `BLANK-NAME 0` / `BLANK-TYPE 0` reconciliation row and was never dropped (there were none to drop — counted, not assumed).

Suffix-variant sensitivity (reported, NOT applied): merging `PRECISION EXCAVATION L L C` with `PRECISION EXCAVATION LLC` gives 73 (62+11), and `DUNLEAVY CONSTRUCTION INC` with `DUNLEAVY CONSTRUCTIO` gives 23 (12+11). These are stated so the reader sees the fragmentation is a rule artifact, not a data fact.

## Operator × precinct (placed 512)

`t13n-operator-by-precinct.csv`: top-10 NAME-NORM operators × 17 placed precincts, rest aggregated, plus per-precinct distinct-operator and top-3 shares.

Direct test of the memo's 44002 / 44016 concentration:

| precinct | placed wrecking n | distinct operators | top-3 operator share | lead operator | lead share |
|---|---|---|---|---|---|
| 44002 | 74 | 27 | 31 / 74 = 41.89% | QUALITY EXCAVATION | 12 / 74 = 16.22% |
| 44016 | 74 | 31 | 32 / 74 = 43.24% | QUALITY EXCAVATION | 14 / 74 = 18.92% |

FINDING: the 44002/44016 volume concentration is **not** single-operator — operator populations are diffuse (27 and 31 distinct operators). The largest single operator reaches 16.2% (44002) and 18.9% (44016). The same three firms (QUALITY EXCAVATION, TAYLOR EXCAVATING/CONS, PRECISION EXCAVATION) recur across both precincts but no one operator dominates. Precinct volume skew is therefore **not** explained by operator capture in these two precincts on this basis. Rest-aggregated totals reconcile: top-10 + rest = 512.

## Name-match census (operator names vs E20 universes)

`t13n-name-match-census.csv` (112 match rows) + `t13n-name-match-summary.csv`. Every row carries its universe, normalization path, universe entity count, universe verbatim variants, and a collision flag.

| universe | match rows | distinct operator names | exact-verbatim | declared-normalized | collision-flagged | permits covered | placed covered |
|---|---|---|---|---|---|---|---|
| OWNER | 75 | 75 | 54 | 21 | 23 | 109 | 82 |
| LOBBYIST-CLIENT | 32 | 32 | 18 | 14 | 4 | 58 | 41 |
| DONOR | 5 | 5 | 0 | 5 | 2 | 9 | 6 |

Operator-name inventory: 585 distinct verbatim names across both slots; 103 distinct names match any universe at least once.

Donor matches (all 5 are declared-normalized, none verbatim): `DERRIG SEAN`↔"Derrig, Sean", `GOLD BRAD`↔"Gold, Brad", `LOUKAS GEORGE`↔"Loukas, George", `MILLER PATRICK`↔"Miller, Patrick" (flagged MULTI-ENTITY-3), `SURF DEVELOPMENT`↔"Surf Development" (flagged MULTI-ENTITY-2).

Collision flags that fired: `COMMON-NAME-SINGLE-TOKEN` (e.g. `CTA`), `MULTI-ENTITY-n` (a normalized name hitting n distinct gated entities — `SAWBILL PROPERTIES LLC` hits 10, `SOUTHPORT PROPERTIES` hits 23), `HIGH-FREQ-n` (entity count ≥5). Every row carries a flag; rows with no collision risk carry literal `NONE`.

**NAME-MATCH LAW (verbatim).** A name match is a LEAD, never an identity. This document reports match counts only; it never asserts "the same person". Permit applicant ≠ property owner (defect ledger 2): contact_1 = OWNER is a filer self-label, not a title record. Common-name/LLC-name shapes are numerically invisible unless flagged, so every match row carries its flag (defect ledger 3).

## Open capture spec

`t13n-open-capture-spec.md` — a PROPOSAL artifact only; no capture executed. It declares what a deed/grantee capture would need (Recorder of Deeds grantor/grantee index, pin10-filtered to the frozen 5,137-value stage-8 universe, PLANNED chunk log, as-of-deed-date join), what it would prove (dated parcel-level grantee), and what it would not (beneficial ownership, related-party structure, intent — R-B3 binds).

## Acceptance falsifiers

- [x] **Independent pass reproduces every table with 0 mismatches.** `verify_t13n_independent.py` re-derives placement, per-slot sums, top-1/3/5/10 (verbatim and norm), precinct crosstab, 44002/44016 distinct-op counts and lead operators, and match-row invariants from the raw inputs via a separate code path: `MISMATCHES 0`, `INDEPENDENT-PASS CLEAN`.
- [x] **Determinism byte-identical re-runs.** Two full builds produced identical sha256 sets (6 CSVs); `diff` of sha lists empty. FALSIFIER sha drift = 0.
- [x] **Operator census sums reconcile to 653 (and 512 on the placed basis) with blank-contact classes counted.** Both slots: SUM-PERMITS n=653 / placed=512 on both bases; BLANK-NAME 0 and BLANK-TYPE 0 present as rows. FALSIFIER (a gap) not triggered: 512 placed + 141 unplaced = 653 on every construction.
- [x] **Every name match carries its universe, its normalization path, and its collision flag.** Asserted over all 112 rows; `COLLISION-FLAGGED-ROWS` counted per universe (OWNER 23, LOBBYIST-CLIENT 4, DONOR 2). FALSIFIER (an unflagged common-name hit) not triggered — the invariant check is in the independent verifier.

## PINS reconciliation

- **Metering (cap 70):** T1 turns=1/70 proj=8 (charge sha + charge read); T1 turns=4/70 proj=12 (frozen input shas + index/manifest read); T1 turns=6/70 proj=14 (skeleton written, build harness authored); T1 turns=8/70 proj=16 (first build + defect discovery); T1 turns=11/70 proj=20 (defect fixes + determinism); T1 turns=14/70 proj=24 (independent verifier CLEAN); T1 turns=18/70 proj=30 (close + manifest + ledger). Peak projection 30 < 70; no silent breach, no forced write-first cutoff.
- **Read-ordering:** charge → wave-manifest → T13B close/T13R close → T13R delta/partition → normalization rules → then corpora. Corpora read once via streaming `csv.DictReader`; no re-read. `register.csv` (1,037MB) never opened; `register-index.csv` header consulted only (not loaded — this charge does not need it). Indexes/closes read before raw corpora.
- **Batching:** shas + dir listings in one call; schema/header probes batched; build + double-run + diff + independent verifier + final sha census in single batched commands.
- **Write-first:** close skeleton written before any corpus computation; sections appended as completed; this completion section written last.
- **Tiering/billing:** cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- **Cost accounting:** session persisted (no `--no-session`); session `3b18e487-63fa-4d5e-86db-a7b749239395`; measured `usage.costUsd` 35 records, sum `$0.043406346` USD, last record `$0.00089151` USD, read from the session ledger at close-authoring time. Measured, not estimated.
- **Continuation:** not needed; no cap death.

## Deliverables and shas

| output | sha256 |
|---|---|
| `t13n-operator-census.csv` | 23d60d1f17b2999df1410211faf079823a45d5c366ed58f755e0017b9b95aedb |
| `t13n-operator-census-normalized-basis.csv` | 16f94f10d7072ef1f9d80eb2d8113c6a6a0cb9ad39d497ad69d7ba85aa33a055 |
| `t13n-operator-by-precinct.csv` | f62682cf760803d28aa0dc5b3d0e068a16c70530f04f49304499d5b189f08ee3 |
| `t13n-name-match-census.csv` | 138e180c0f79d55bb7d24bce1c5a3881d731e1030437516c21ea3e8d7db08533 |
| `t13n-name-match-summary.csv` | 0dbc4bc5113d0d9a74401a9c0381b0079628d84c081f99ed086501c684fddc42 |
| `t13n-normalization-rules.csv` | 1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83 |
| `build_t13n_ownership.py` | 81a98807dcf45687c8e13c12cb40a2dc1064bbbbad2f26e49e962d7716e39c4f |
| `verify_t13n_independent.py` | c473dba5a6ad6651c277d8c1359bba3d6a8cea562b1438520edc1839234d97a8 |

Parent artifacts (T13B / T13R / T13F / MEMO-T13M) are byte-unchanged — this seat wrote only inside `attribution/analysis/t13n-ownership/`.

## Completion

ANALYSIS-CLEAN — DONE-T13N
