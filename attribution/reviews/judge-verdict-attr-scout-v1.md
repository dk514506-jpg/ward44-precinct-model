---
verdict_id: JUDGE-VERDICT-ATTR-SCOUT-v1
judge_seat: ATTR-JUDGE (quality assurance on a staged, discovery-only charge)
issued: 2026-11-24
charge_under_review: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-SCOUT-v1.md
charge_sha256_measured: b51b18dec545dc58969a331d576a61ffaef97f19744540559d4dd49f61949254
charge_sha256_reproduced: MATCH (recomputed from disk at review time)
charge_sha256_expected: b51b18dec545dc58969a331d576a61ffaef97f19744540559d4dd49f61949254
reviewed_artifacts:
  - attribution/CHARGE-ATTR-SCOUT-v1.md (67 lines)
  - attribution/DISPATCH-ATTR-SCOUT-v1.md (30 lines)
  - attribution/RETRIEVAL-SCOUT-TODO.md (46 lines)
  - attribution/scout/briefs/SCOUT-A-brief.md (33 lines)
  - attribution/scout/briefs/SCOUT-B-brief.md (33 lines)
  - attribution/scout/briefs/SCOUT-C-brief.md (18 lines)
review_scope: docs + local disk verification + ONE auth-free public endpoint check
public_endpoint_check_spent: 1 of 1 (data.cityofchicago.org/api/views/3723-97qp.json -> HTTP 404)
probe_discipline: no charge target was probed beyond the single endpoint above; no
  seat launched; no files outside this verdict file written; no git write; no deletion
compute: /home/greenknight/miniconda/bin/python
---

# LENS 1 — COVERAGE + EXECUTABILITY

## 1.1 Item coverage: the union of the three briefs = E1-E11, no silent gap

| item | todo row | charge table | brief | assigned seat | verdict token route |
|---|---|---|---|---|---|
| E1 | todo L24 | A, E1-E5 | SCOUT-A-brief L5-10 | A | brief A L31 |
| E2 | todo L25 | A | SCOUT-A-brief L11-13 | A | brief A L31 |
| E3 | todo L26 | A | SCOUT-A-brief L14-20 | A | brief A L31 |
| E4 | todo L27 | A | SCOUT-A-brief L21-25 | A | brief A L31 |
| E5 | todo L28 | A | SCOUT-A-brief L26-29 | A | brief A L31 |
| E6 | todo L29 | B, "E6, E7, E8, E10" | SCOUT-B-brief L7-12 | B | brief B L30-31 |
| E7 | todo L30 | B | SCOUT-B-brief L13-19 | B | brief B L30-31 |
| E8 | todo L31 | B | SCOUT-B-brief L20-24 | B | brief B L30-31 |
| E10 | todo L33 | B | SCOUT-B-brief L25-29 | B | brief B L30-31 |
| E9 | todo L32 | C, E9+E11 | SCOUT-C-brief L4-11 | C | brief C L17 |
| E11 | todo L34 | C | SCOUT-C-brief L12-15 | C | brief C L17 |

Union = {E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11} = 11/11. No item is omitted, no item
is double-assigned, no seat carries an item absent from the todo. **COVERAGE PASS.**

### E6 specifically (the item added late, cap raised 30->36)
- Charge table L22: SCOUT-B carries "E6, E7, E8, E10", cap 36.
- SCOUT-B-brief L1 header: "cap 36" — matches the charge table.
- SCOUT-B-brief L7-12: E6 TIF REDEVELOPMENT AGREEMENTS, source "City Clerk document
  search and/or the Legistar matter search", probe target "the access path for
  redevelopment/agreement documents; locate developer/vendor name fields and any
  PIN/address references" — matches todo L29 (source: City Clerk document search /
  Legistar / data portal; probe target: access path + name fields for developers).
- DISPATCH-ATTR-SCOUT-v1.md is item-neutral (it carries shared rules only and
  enumerates no item->seat map), so it neither confirms nor contradicts E6.
- Verdict: **E6 is consistent across charge table + brief + (silently neutral)
  dispatch.** The todo's own sizing sketch (todo L40) still lists only E7/E8/E10 as
  session probes — a stale sketch, not a contradiction; the charge's cap 36 is the
  superseding amendment. No amendment needed to the charge; see A10 (todo hygiene,
  outside this charge's writable scope).

## 1.2 Executability, item by item (read-only probe + manifest candidate, no fetch)

| item | probe surface | read-only performable? | on-disk corroboration |
|---|---|---|---|
| E1 | 3723-97qp metadata | YES (see A3 — host must be corrected) | local probe log shows field list incl. mail_address_full |
| E2 | p9p7-vfqc on the city portal | YES | none on disk (item is exactly the verification) |
| E3 | uupf-x98q on the city portal | YES, with domain-filtered catalog fallback stated | none on disk (id flagged VERIFY in todo L26) |
| E4 | ids unknown, domain-filtered catalog | YES | precedent: domain-filtered catalog search works |
| E5 | permits dataset(s), ids unknown | YES | local probe log shows a permits dataset with permit_/pin_list/ward fields |
| E6 | City Clerk document search / Legistar | YES (public, session-driven) | local probe log: the two city-portal TIF datasets are MAP layers with NO data fields — so developer names are not available there, which is why E6 must run against documents. Brief B's instruction is consistent. |
| E7 | chicago.legistar.com session path | YES (public; search UI + /api/ paths) | none on disk (item is the path discovery) |
| E8 | crs.cookcountyclerkil.gov | YES (probe-verified free tier per todo L31) | none on disk |
| E10 | Cook Circuit Court case search | YES (public; name-search + case-type filters) | none on disk |
| E9 | IL SOS / OpenCorporates / BACP proxy | YES (availability probes only) | todo L32 records IL SOS as a declared 403 gap; brief C tests current state |
| E11 | RSS/Atom endpoints | YES (availability only; brief C forbids article fetches) | none on disk |

No item requires a download, a session write, or an authenticated endpoint. All
eleven are mechanically performable read-only. **EXECUTABILITY PASS, subject to A3.**

## 1.3 On-disk context figures — measured, with the measured value

Measured with /home/greenknight/miniconda/bin/python against disk at review time.

| figure the todo requires | todo states | where measured on disk | MEASURED VALUE | result |
|---|---|---|---|---|
| owner-year PIN count | todo L10: 5,133 PINs | dossier-2e/dossier-work/d-ownership/owner_year.csv | 407,797 rows; 5,133 distinct pin10 | MATCH |
| ward universe PIN count | dispatch L27: 5,137 pin10 | tables/w44_parcels_stage8.csv | 5,230 rows; 5,137 distinct pin10 | MATCH |
| sales rows | todo L12 / dispatch L27: 35,985 | dossier-2e/slices/slice-a-parcel-sales.csv | 35,985 rows | MATCH |
| BOR decision rows | dispatch L27: 120,697 | .../i-appeals/work/captures/slice-appeals-bor-7pny-nedm.csv | 120,697 rows | MATCH |
| Assessor decision rows | dispatch L27: 42,070 | .../i-appeals/work/captures/slice-appeals-assessor-y282-6ig3.csv | 42,070 rows | MATCH |
| TIF boundaries + projects | todo L15 / dispatch L27: 5+18 | slice-i-tif-boundaries.csv (5), slice-i-tif-projects.csv (18) | 5 and 18 | MATCH |
| clusters | todo L11: 5,086 | ownership_clusters.csv | 5,086 rows | MATCH |
| demolitions slice | todo L13: 2,010 | slice-e-demolitions.csv | 2,010 rows | MATCH |
| tax-sale buyers | todo L13: 209 | slice-j-tax-sale-buyers.csv | 209 rows | MATCH |

**No figure is wrong.** The 5,133 vs 5,137 pair is NOT an inconsistency: they are
different referents, and both measured values are correct in their referent.
- 5,137 = distinct pin10 in the ward universe (tables/w44_parcels_stage8.csv).
- 5,133 = distinct pin10 present in the owner-year / parcel-address source
  (owner_year.csv); the 4-PIN gap (5,137 - 5,133) is PINs the address source does
  not carry, recorded in dossier-2e/GATES-2e.md L39.

The hazard is that the dispatch's shared-rules bullet states only "the ward universe
is 5,137 pin10", while the todo states 5,133 for the owner-year table, and a seat
that cites the universe figure for a source-coverage claim will be wrong by 4 PINs
— precisely the quantity E1's supplement operates against. **AMENDMENT A4.**

### Where the figures actually sit (the coverage gap inside lens 1)
- The todo carries the figures (todo L10-L17) and brief A points to the todo
  ("from attribution/RETRIEVAL-SCOUT-TODO.md; cite its context, never re-derive").
- Briefs B and C carry **no** todo pointer and **no** figures.
- No brief carries any figure.
- The dispatch's shared rules carry the figures but are not embedded in any brief
  (proved in LENS 3).
=> Net: as written, **a seat receives the on-disk context figures only through a
pointer that two of three briefs do not carry.** Folded into the LENS 3 BLOCKER;
listed here as A5.

---

# LENS 2 — VERDICT-SCHEMA INTEGRITY

## 2.1 Where the three-way verdict is defined

| document | defines PROBED / SCOUT-BLOCKED / DECLARED-GAP? | tokens used | per-token content requirements |
|---|---|---|---|
| CHARGE-ATTR-SCOUT-v1.md L25-34 | YES — the authoritative definition | PROBED / SCOUT-BLOCKED / DECLARED-GAP | YES for all three (PROBED: id verified on its own domain, field list from metadata, count(*) where obtainable, PIN/address key fields, ward-scope filter path, size estimate; SCOUT-BLOCKED: named blocker + attempt trail, <=3 attempts then stop; DECLARED-GAP: reason measured, not assumed) |
| DISPATCH-ATTR-SCOUT-v1.md L16-18 | YES — restates the same taxonomy and the same <=3 bound and "measured reason" | identical tokens | NO (points to the charge for content) |
| SCOUT-A-brief.md L31 | **NO — contradicts** | "PROBED/BLOCKED/GAP" | NO |
| SCOUT-B-brief.md L30-31 | **NO — absent** ("per-item verdict") | none | NO |
| SCOUT-C-brief.md L17 | **NO — absent** ("per-item verdict") | none | NO |

**FINDING L2-1 (BLOCKER-class). The three-way verdict is NOT defined identically in
charge + briefs.** Two of three briefs carry no verdict vocabulary at all; the third
carries a non-canonical one ("BLOCKED"/"GAP" for "SCOUT-BLOCKED"/"DECLARED-GAP").
Acceptance S-A1 ("all 11 items carry a three-way verdict across the three seats,
no item silent") is a gate that must parse one token vocabulary; with brief A
emitting BLOCKED/GAP and briefs B/C emitting nothing to key against, the gate cannot
be applied consistently, and the "a silent skip is a gate FAIL" rule (charge L25)
has no stable vocabulary to fail on. Because the shared rules are not embedded in the
briefs (LENS 3, L3-1), the canonical taxonomy reaches no seat.
FIX: replace brief A's token triple with the canonical three, and place the charge's
PER-ITEM TARGET VERDICTS block (charge L25-34) verbatim in all three briefs.
See A2.

## 2.2 The todo's fourth token 'CAPTURED'

Searched the charge, the dispatch doc and all three briefs for the token:
- `attribution/RETRIEVAL-SCOUT-TODO.md` L43 — "a per-item CAPTURED / SCOUT-BLOCKED /
  DECLARED-GAP verdict" — **present in the TODO ONLY** (this is the todo's own
  sketch, superseded by the charge).
- CHARGE-ATTR-SCOUT-v1.md — **absent**.
- DISPATCH-ATTR-SCOUT-v1.md — **absent**.
- SCOUT-A / SCOUT-B / SCOUT-C briefs — **absent**.

**FINDING L2-2 (PASS, no blocker).** The read-only fourth token 'CAPTURED' does not
appear in the charge, the dispatch doc or any brief; the charge correctly replaces it
with PROBED. Scout remains read-only in the verdict vocabulary.
Housekeeping (not a defect in this charge, listed for the authoring cycle): the todo
sketch at L43 still carries the stale token and would mislead the next authoring
step — the todo is outside this charge's writable scope. See A11.

## 2.3 Acceptance items S-A1..S-A5 — two-sided, real falsifier?

| item | claim | falsifier as written | two-sided with a REAL falsifier? |
|---|---|---|---|
| S-A1 | all 11 items carry a three-way verdict, none silent | "any item without a verdict" | YES |
| S-A2 | every PROBED Socrata item shows the id verified on its own domain + a metadata field list | "a field list from sample rows; an id verified only via catalog search" | YES — names both failure modes |
| S-A3 | every SCOUT-BLOCKED item carries an attempt trail of <=3 bounded attempts | "a blocker with no trail; a hammering pattern" | YES |
| S-A4 | session probes record the working access path step-by-step, sufficient for a later seat to follow without rediscovery | "'it works' without the path" | YES |
| S-A5 | writes confined to attribution/scout/ | "any file outside it" | YES but AMBIGUOUS — see A6 |

**FINDING L2-3 (PASS with amendment).** All five acceptance items are two-sided and
each falsifier is a real, observable failure. Two refinements required:
- A6 (MINOR): S-A5's falsifier "any file outside it" literally catches (a) each seat's
  /tmp intermediates, (b) the orchestrator's log redirection to
  logs/ATTR-SCOUT-{A,B,C}.log, and (c) the assembly file
  attribution/scout/MANIFEST-CANDIDATES.md before the orchestrator writes it. The
  prior judge cycle on the behavior charge established the standing reading that the
  orchestrator's log redirection is not a seat violation
  (attribution/reviews/judge-verdict-attr-behavior-v1.md L507-L508). S-A5 should be
  scoped to SEAT writes and should exempt /tmp intermediates and the orchestrator's
  log redirection explicitly.
- A7 (MINOR): S-A2 says "verified on its own domain". For E4 and E5 the id is
  discovered during the probe, and for E1 the serving host is not a city portal (see
  LENS 4 / A1). "Its own domain" must read as "the domain that serves the id",
  otherwise E1 is written to fail against a host it does not live on.

## 2.4 Consistency of the charge's own three-way schema with the item set
The charge's PROBED token requires a "capture-size estimate" (charge L30) — an
estimate, not a measurement, and therefore an explicitly-labelled projection; the
charge's S-A2 falsifier forbids a field list from sample rows, which is what keeps
the estimate honest. No contradiction found between the PROBED token's requirements
and the briefs' item text, EXCEPT for E1: the brief asks the seat to obtain
count(*) and the ward-scope filter path, which are not /api/views metadata
properties — they require a live aggregate query. That is still read-only and
download-free, but the brief does not say so, and a seat that reads "field list
from /api/views metadata" as the only permitted live call may mark E1
SCOUT-BLOCKED for want of a count. **AMENDMENT A8 (MINOR):** brief A E1 should say
that count(*) and the ward-scope filter path come from a $select=count(*)-style
aggregate query (no row fetch), which is permitted under the read-only rule.
This is also the exact shape of the field-presence-vs-sample distinction the charge
draws elsewhere, so the brief should mirror it.

---

# LENS 3 — SAFETY / BOUNDARY

## 3.1 The rules exist — but do they reach the seat?

Charge HARD RULES (charge L36-46) and DISPATCH SHARED RULES (dispatch L11-30) between
them state every boundary control the judge mandate asks about. Presence per
artifact:

| control | charge | dispatch shared rules | brief A | brief B | brief C |
|---|---|---|---|---|---|
| READ-ONLY: no downloads / no captures / no API writes | L37-38 | L12-13 | **ABSENT** | **ABSENT** | **ABSENT** (L14 forbids article fetches for E11 only) |
| Writable scope = exactly manifest-candidates-<seat>.md + close-scout-<seat>.md | L38 | L13-14 | its own two paths (L30-33) | its own two paths (L30-33) | its own two paths (L17) |
| Never git write; never rm/delete | L45-46 | L14 | **ABSENT** | **ABSENT** | **ABSENT** |
| No cost figures | L45-46 | L14 | **ABSENT** | **ABSENT** | **ABSENT** (brief C L10 actually asks "at what cost/rate limits" — see A9) |
| Intermediates in /tmp only | L46 | L14 | **ABSENT** | **ABSENT** | **ABSENT** |
| <= 3 bounded attempts per item, trail recorded | L31-32 | L16-17 | **ABSENT** | "bounded attempts, trail recorded" L2-4 (no numeric cap) | "one bounded attempt each, trail recorded" L5-6 |
| MIRROR RULE: no principal-named entity sampling | L43-44 | L22 | **ABSENT** | **ABSENT** | **ABSENT** |
| Socrata id verified on the serving host; field presence from metadata only | L39-41 | L18-21 | partial (L18-20: on-host verify + metadata field list) | n/a | n/a |
| Facts-only; never stall | L45-46 | L23 | **ABSENT** | **ABSENT** | **ABSENT** |
| Compute path /home/greenknight/miniconda/bin/python | not stated | not stated | **ABSENT** | **ABSENT** | **ABSENT** |
| On-disk context figures (5,137 / 35,985 / 120,697 / 42,070 / 5+18) | not stated | L24-28 | **ABSENT** | **ABSENT** | **ABSENT** |

**FINDING L3-1 (BLOCKER). The dispatch doc's shared rules are NOT embedded in the
briefs, and are not referenced from them.**

Evidence:
1. DISPATCH-ATTR-SCOUT-v1.md L11 heads its rule block "SHARED RULES (embedded verbatim
   in every seat brief)". That claim is FALSE as written. No brief contains the
   shared-rules text; the phrase "SHARED RULES" appears in none of the three briefs.
2. No brief names DISPATCH-ATTR-SCOUT-v1.md, so the rules are not referenced
   unambiguously either. Only brief A references a document at all
   (attribution/RETRIEVAL-SCOUT-TODO.md, L3-4); briefs B and C reference nothing.
3. The validated launch pattern passes ONLY the brief file as the prompt:
   `cmd -p --yolo --tools-all --max-turns <cap> -m <model> "$(cat <brief>)" > <log>`
   (HANDOFF-2026-11-24-DOSSIER-2E.md L36-L38; the behavior charge used the same
   shape, attribution/CHARGE-ATTR-APPEAL-BEHAVIOR-v2.md L174-176). The scout charge's
   dispatch note (charge L62-67) says "one cmd call per seat" and names the log paths
   but never says the prompt is anything other than the brief.
   => With the shared rules living only in the dispatch doc, they reach no seat.
4. The house precedent shows this is a defect and not the norm:
   dossier-2e/DISPATCH-2E-SEATD-v2.md L38 heads its block "SHARED BRIEF TEXT
   (embedded in every micro-seat brief, verbatim)", and the working precedent brief
   dossier-2e/dossier-work/d-ownership/briefs/D-D4-brief.md L8 indeed carries
   "SHARED RULES (verbatim):" in full, followed by a "YOUR MODEL:" line, the writable
   scope, the compute path and the close-file spec. The scout briefs are the outlier.
   Earlier house briefs also embed the read-only rule inline
   (briefs/S1-scout-brief.md L3-6: "You MUST NOT download any data file").

Consequence, itemised — this is the reason it is a BLOCKER and not a stylistic note:
- A seat launched on brief A as written has NO read-only instruction: nothing forbids
  it from fetching rows, and E1 is the item where the temptation is greatest (the
  source does carry full mailing street columns, per LENS 1).
- No seat receives the MIRROR RULE, so the roster-uniformity law binds only the
  orchestrator, not the hands doing the probing — and brief C (E9) asks whether
  registries "can expose officers/managers/registered agents for Illinois LLCs",
  which is exactly where entity-string sampling could begin.
- No seat receives the <=3 attempt cap (brief B says "bounded attempts" without the
  number; brief A says nothing), so the SCOUT-BLOCKED token's own precondition
  (charge L31-32) has no number to key against.
- No seat receives the three-way verdict vocabulary (see L2-1) or the on-disk context
  figures (see A5).
- No seat receives "never git write", "/tmp intermediates only", "never stall", or the
  facts-only discipline — the controls S-A5 and the charge's hard rules assume exist
  at seat level.

FIX (cheapest, no change to the charge's shape): copy the dispatch doc's SHARED RULES
block verbatim into the head of each of the three briefs, exactly as
DISPATCH-2E-SEATD-v2.md / D-D4-brief.md do; and add the charge's PER-ITEM TARGET
VERDICTS block and the compute-path line to each brief. Amending the dispatch doc
alone does not fix it — the prompt is the brief. **AMENDMENT A1 (BLOCKER).**

## 3.2 Read-only discipline as specified (in the charge and dispatch)
- READ-ONLY, no downloads, no captures, no API writes: charge L37-38 ✓, dispatch
  L12-13 ✓. Each brief states its own two writable output paths and "incremental
  writes" per item ✓ (A L30-33, B L30-33, C L17) — so the seat's own output scope is
  unambiguous in all three briefs; only the PROHIBITIONS are missing (3.1).
- Bounded attempts: charge L31-32 "<= 3 per item, then stop" ✓; dispatch L16-17 ✓.
  Present only in the shared rules, absent from the briefs (see 3.1 and A1).
- MIRROR RULE: charge L43-44 ✓; dispatch L22 ✓. Note the todo L6-7 carries it as a
  binding constraint on every item, and SHELL-LINK-TACTICS.md L14-16 restates it as
  governing law (rule 4, roster uniformity). None of the three briefs carries it.
  Also note the todo's own framing: no item may sample by principal-named entity
  strings; every probe ranges over the full universe. Brief C's E9 wording is the one
  place where a seat could read an invitation to entity sampling — AMENDMENT A9.
- Git: charge L45-46 "no git writes" ✓; dispatch L14 "never git write; never
  rm/delete" ✓; absent from the briefs (3.1).
- Intermediates in /tmp: charge L46 ✓; dispatch L14 ✓; absent from the briefs (3.1).
- No cost figures: charge L45-46 ✓; dispatch L14 ✓; absent from the briefs (3.1).
- Facts-only: charge L45-46 ✓; dispatch L23 ✓; absent from the briefs (3.1).
- S-A5 scope: charge L60 "writes confined to attribution/scout/", falsifier "any file
  outside it" — see A6 for the log-redirection and /tmp carve-outs.
- Stage path: charge L11 stage: /home/greenknight/ward44-model/attribution/scout/ ✓
  exists on disk; the briefs' output paths (attribution/scout/manifest-candidates-A.md,
  close-scout-A.md, etc.) all resolve inside that stage ✓ — no path defect.
- The assembly target attribution/scout/MANIFEST-CANDIDATES.md (charge L66-67) is
  inside the stage but is NOT in any seat's writable scope → orchestrator-only write,
  which is correct and consistent. No amendment.

**VERDICT L3: the RULES ARE SOUND; their DELIVERY is not.** One BLOCKER (A1),
one MINOR (A9), one MINOR (A6).

---

# LENS 4 — DISPATCH MECHANICS

## 4.1 Concurrent launch correctness

| check | source | result |
|---|---|---|
| three SEPARATE cmd calls, one per brief, launched concurrently | charge L62-66 ("the three seats launch CONCURRENTLY per the validated pattern (one cmd call per seat, background)") | PASS |
| no dependency chain between seats | charge L16-17 ("Three independent probe seats run CONCURRENTLY; there is no dependency chain") | PASS — and true of the items themselves: A's Socrata items, B's session items, C's availability items share no state; brief C L8 explicitly defers to Scout-A's E3 findings rather than re-deriving them |
| GOAT lane: model ids live | models tencent/hy4-flash (A, C) and deepseek/deepseek-v4.1-flash (B); GOAT catalog verification of both ids on 2026-11-24 recorded at dossier-2e/DISPATCH-2E-SEATD-v2.md L32-35 | PASS |
| --max-turns per the charge table | charge table L21-23: A=25, B=36, C=15; brief headers restate the same caps (SCOUT-A L1 "cap 25", SCOUT-B L1 "cap 36", SCOUT-C L1 "cap 15") | PASS — table, brief headers and model ids agree exactly |
| caps against the todo's sizing sketch | todo L37-41 (Socrata ~20-25 -> A=25; E9/E11 ~10-15 -> C=15; session ~25-30 -> B=36 after E6 was added) | PASS — the sketch's session list predates E6; the charge's 36 is the superseding amendment (see A10) |
| log files distinct | charge L65: logs/ATTR-SCOUT-{A,B,C}.log -> ATTR-SCOUT-A.log / -B.log / -C.log | PASS — no collision with the untracked logs/ATTR-SCOUT-JUDGE.log present on disk (this judge seat's own log) |
| gate-then-assemble ordering | charge L66-67: "the orchestrator gates at disk, then assembles attribution/scout/MANIFEST-CANDIDATES.md" | PASS on ordering; gate CONTENT unspecified -> A13 |
| assembly target inside the stage | attribution/scout/MANIFEST-CANDIDATES.md; stage = attribution/scout/ (charge L11) | PASS — and it is correctly orchestrator-only, not in any seat's writable scope |
| cmd frontmatter failure mode | first line of each brief: SCOUT-A "DISPATCH — SCOUT-A (Socrata metadata probes; hy4-flash, cap 25)"; SCOUT-B "DISPATCH — SCOUT-B (session-driven browser probes; deepseek-v4.1-flash, cap 36)"; SCOUT-C "DISPATCH — SCOUT-C (light availability probes; hy4-flash, cap 15)" | PASS — all three first lines begin with an alphanumeric character; none opens a YAML frontmatter block ("---"), so the known frontmatter failure mode is avoided by all three |

## 4.2 The launch prompt is unspecified — the mechanical root of L3-1

The charge's dispatch note (L62-67) names the concurrency, the per-seat call and the
log paths, but never states what the seat is given as its prompt. The validated
campaign pattern is `cmd -p --yolo --tools-all --max-turns <cap> -m <model>
"$(cat <brief>)" > <log>` (HANDOFF-2026-11-24-DOSSIER-2E.md L36-L38), i.e. THE BRIEF
IS THE PROMPT. Under that pattern the shared rules are delivered only if they are
inside the brief — and they are not (L3-1). This is not a stylistic inconsistency:
it is the mechanism by which every missing rule reaches no seat.
**AMENDMENT A14 (MAJOR):** the dispatch note must state the exact invocation per
seat, e.g. `cd ~/ward44-model && cmd -p --yolo --tools-all --max-turns 25 -m
tencent/hy4-flash "$(cat attribution/scout/briefs/SCOUT-A-brief.md)" >
logs/ATTR-SCOUT-A.log` (and the B/C equivalents: --max-turns 36 -m
deepseek/deepseek-v4.1-flash, --max-turns 15 -m tencent/hy4-flash), one per seat,
background, all three launched before any is gated — and must say in the same line
that the prompt is the brief, so the shared rules belong inside the brief.

## 4.3 FINDING L4-1 — brief A names a host with no provenance, and not the host that serves E1's dataset

SCOUT-A-brief.md L5-6: "E1 MAILING-ADDRESS SUPPLEMENT — dataset 3723-97qp (Assessor
Parcel Addresses): /api/views/<id>.json on data.msg.galaxy or the host that serves
it".

Evidence:
1. "data.msg.galaxy" has NO provenance anywhere in this repository. A repository-wide
   search returns exactly one occurrence: that brief line itself. No charge, dispatch,
   todo, manifest, capture script or probe log names that host.
2. The on-disk record of how 3723-97qp is served is unambiguous and points elsewhere:
   dossier-2e/slices/source_manifest.csv (rows PRE-LOCK-PROBE-B and SLICE-B) records
   the endpoint https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv, and
   dossier-2e/slices/work/02_capture.py L30 records the same URL as the SLICE-B
   capture endpoint.
3. The same local probe log (dossier-2e/reviews/judge-slices-stderr.log L272-281)
   measures datacatalog.cookcountyil.gov returning HTTP 404 for four ids that do not
   exist there and HTTP 200 (with a dataset name) for one that does — i.e. the
   metadata endpoint /api/views/<id>.json works on that host — while
   data.cookcountyil.gov returns HTTP 000 for the same ids (host not serving).
4. My one auth-free public check, spent on this question:
   data.cityofchicago.org/api/views/3723-97qp.json -> HTTP 404. A Socrata id is
   portal-scoped, so this is expected — the id does not live on the city portal. It
   is recorded here to fix the record, not to fault the charge.

Consequence: brief A points the seat's FIRST attempt for the highest-value item at a
hostname with no provenance, and the phrase "or the host that serves it" leaves the
choice open. With a <=3-attempt budget (charge L31-32), a seat that anchors on the
wrong host risks spending attempts and returning DECLARED-GAP on the one item the
todo calls "the single highest-value fix" (todo L24).
**AMENDMENT A3 (BLOCKER):** brief A E1 must name the host recorded on disk —
datacatalog.cookcountyil.gov — as the expected serving host for 3723-97qp, verify via
GET /api/views/3723-97qp.json on that host, and delete "data.msg.galaxy". The todo
itself is host-silent (todo L24) — the defect originates in the brief, not the todo.

## 4.4 FINDING L4-2 — E1's substantive answer is already on disk (citation, not re-derivation)

The local probe log records the field list for 3723-97qp on
datacatalog.cookcountyil.gov (judge-slices-stderr.log L180-181): the row keys include
mail_address_full, mail_address_city_name, mail_address_state, mail_address_zipcode_1,
owner_address_full, owner_address_city_name, owner_address_state,
owner_address_zipcode_1, prop_address_full, prop_address_city_name,
prop_address_state, prop_address_zipcode_1, pin, pin10, year, row_id. Two consequences:
(a) the source DOES carry full mailing street address columns — the KNOWN GAP
(todo L16-18) is a gap in what was STORED, not in what the source offers; the stored
SLICE-B selection took only pin, pin10, year, owner_address_name, mail_address_name,
prop_address_full, row_id (source_manifest.csv, row SLICE-B). E1 is therefore very
likely to land PROBED, and the follow-on action is a supplement fetch that selects
the *_full / city / state / zip columns.
(b) The field list above was obtained from a $limit=1 resource query, NOT from
/api/views metadata. Under the charge's own rule (charge L41; brief A L9) field
presence must come from metadata, so the seat must still verify via
/api/views/3723-97qp.json; the on-disk list is corroboration and citation only.
**AMENDMENT A15 (MINOR):** brief A E1 should (i) cite the on-disk field list as
context to be verified rather than re-derived (todo L9), and (ii) name the select-list
a later seat will need, so the supplement does not repeat the stored-selection gap.

## 4.5 Other mechanics observations
- Brief A's E3/E4/E5 fallback to a catalog search RESTRICTED to the named host
  (A L18-20, L22-24) satisfies the charge's federated-catalog trap rule
  (charge L39-40) and the todo's "VERIFY, never memory-guess" (todo L26). PASS.
- Brief B's blocked-page-recovery discipline (B L2-4: "if a page blocks, follow
  blocked-page-recovery patterns (alternate paths/UA), never hammering") satisfies the
  todo's session-probe requirement (todo L40). PASS.
- Brief C's cross-reference to Scout-A's E3 findings (C L8-9) avoids duplicated field
  work, as the todo requires (todo L41: E9 is a light availability lane). PASS.
- Brief B's E6 instruction to assess feasibility "without downloads in the capture
  phase" (B L11-12) is consistent with read-only scout work; the phase named is
  future work, not a present action. PASS.
- No seat's brief mentions the assembly file, the gate, or any other seat's files;
  no seat is asked to write outside its own two paths. PASS.
- The charge's SHAPE table says C covers "E9, E11" and the brief agrees; the brief C
  header's item order (E9 then E11) matches the charge. PASS.

**VERDICT L4: mechanics are sound (concurrency, caps, GOAT lane, distinct logs,
gate-then-assemble, no frontmatter trap), with one BLOCKER (A3, the E1 host) and
one MAJOR (A14, prompt composition) plus two MINOR (A13, A15).**

---

# OVERALL VERDICT

## DISPATCH-READY-WITH-AMENDMENTS

**The charge must NOT be dispatched on the current brief texts.** Twelve amendments
are prescribed below: A1, A2, A3 and A14 are preconditions (A1-A3 are
BLOCKER-class, A14 is the mechanical carrier of A1); A4-A9, A13 and A15 are MINOR
and may be applied in the same editing pass. A10 and A11 are outside this charge's
writable scope (they live in the todo) and are recommendations only.

**Why not NOT-READY.** The charge's shape is sound and needs no redesign or
re-measurement: coverage is complete (E1-E11, no silent gap, E6 consistently
placed on seat B at cap 36 in both the charge table and the brief), all eleven items
are mechanically performable read-only, the hard rules and the S-A1..S-A5 acceptance
set are well-formed with real two-sided falsifiers, and the dispatch mechanics
(concurrency, GOAT lane, per-seat caps, distinct logs, gate-then-assemble, no
frontmatter trap) check out. Every defect below is a text-level edit confined to the
three briefs and the dispatch note. That is the same disposition the prior behavior
cycle reached and the same one the orchestrator can execute in one pass.

## Consolidated amendment list

| id | class | artifact | defect (with evidence) | required edit |
|---|---|---|---|---|
| A1 | BLOCKER | all 3 briefs | The dispatch doc's shared rules are not in the briefs and are not referenced from them, while the validated launch pattern passes the brief as the prompt (HANDOFF-2026-11-24-DOSSIER-2E.md L36-38; house precedent: the working brief dossier-2e/dossier-work/d-ownership/briefs/D-D4-brief.md carries "SHARED RULES (verbatim):" at L8) | Copy the dispatch doc's SHARED RULES block verbatim into the head of each brief (read-only prohibition, writable scope, no git write, no rm, /tmp intermediates only, <=3 bounded attempts + trail, MIRROR RULE, three-way verdict vocabulary, facts-only, never stall, the on-disk figures, the compute path) |
| A2 | BLOCKER | all 3 briefs (A materially) | Verdict vocabulary not identical to the charge: brief A L31 says "PROBED/BLOCKED/GAP"; briefs B and C name no tokens at all; S-A1's gate has no stable vocabulary | Put the charge's PER-ITEM TARGET VERDICTS block (charge L25-34) into all three briefs; replace brief A's triple with PROBED / SCOUT-BLOCKED / DECLARED-GAP |
| A3 | BLOCKER | SCOUT-A-brief L5-6 | E1's dataset 3723-97qp is served by datacatalog.cookcountyil.gov (source_manifest.csv rows PRE-LOCK-PROBE-B/SLICE-B; work/02_capture.py L30); the brief seeds "data.msg.galaxy", a hostname with exactly one occurrence in the repository (that line) and no provenance; data.cookcountyil.gov measured HTTP 000 in the prior probe log | Name datacatalog.cookcountyil.gov as the expected serving host; verify GET /api/views/3723-97qp.json on that host; delete "data.msg.galaxy" |
| A14 | MAJOR | charge DISPATCH NOTE L62-67 | The launch prompt is never stated; under the validated pattern the prompt IS the brief, which is how every rule goes missing | State the exact per-seat invocation (A: --max-turns 25 -m tencent/hy4-flash; B: --max-turns 36 -m deepseek/deepseek-v4.1-flash; C: --max-turns 15 -m tencent/hy4-flash), one cmd call per seat, background, all three launched before any is gated, and state that the prompt is the brief file |
| A4 | MINOR | dispatch shared rules L24-28 | Only the universe figure (5,137 pin10) is given; the stored owner-year/mailing source covers 5,133 of those (4 PINs absent) — the todo's 5,133 and the dispatch's 5,137 are different referents, both measured correct | State both with their referents: ward universe 5,137 distinct pin10 (5,230 rows); stored owner-year / parcel-address source covers 5,133 (4 absent) |
| A5 | MINOR | SCOUT-B-brief, SCOUT-C-brief | Neither brief references attribution/RETRIEVAL-SCOUT-TODO.md; only brief A does (L3-4). Resolved for the figures by A1; stated separately so it is not missed | Add the todo pointer ("cite its context, never re-derive") to briefs B and C |
| A6 | MINOR | charge S-A5 (L59-60) | Falsifier "any file outside it" literally catches each seat's /tmp intermediates and the orchestrator's log redirection to logs/ATTR-SCOUT-{A,B,C}.log; the prior behavior judge established the redirection is not a seat violation | Scope S-A5 to seat writes; exempt /tmp intermediates and the orchestrator's log redirection explicitly |
| A7 | MINOR | charge S-A2 (L51-53) | "verified on its own domain" reads as a fixed host; for E4/E5 the id is discovered during the probe, and E1's id is not on a city portal (A3) | Read "on the domain that serves the id" |
| A8 | MINOR | SCOUT-A-brief E1 (L9-10) | count(*) and the ward-scope filter path are not /api/views metadata properties; a seat could read the metadata-only rule as forbidding the one live call that yields them | State that count(*) and the ward-scope filter path come from a $select=count(*)-style aggregate query with no row fetch, which the read-only rule permits |
| A9 | MINOR | SCOUT-C-brief E9 (L10) | "at what cost/rate limits" collides with the no-cost-figures rule (charge L45-46, dispatch L14) | Read "access terms and rate limits; no dollar spend figures" |
| A13 | MINOR | charge DISPATCH NOTE L66-67 | "gates at disk" does not say what is checked, so it is not falsifiable | Name the gate's checks: 11 verdicts present (one per item), each seat's two output files present, no stray files inside attribution/scout/, no seat write outside the stage |
| A15 | MINOR | SCOUT-A-brief E1 | The on-disk field list for 3723-97qp (judge-slices-stderr.log L180-181) already shows the full mailing street columns, and the stored SLICE-B selection took only the *_name columns (source_manifest.csv row SLICE-B) — the seat should verify and cite, and the supplement's select-list should be named | Cite the on-disk list as context to verify (todo L9), and name the column select-list a later seat will need |
| A10 | out of scope | RETRIEVAL-SCOUT-TODO L40 | The sketch still lists the session items as E7/E8/E10; E6 is missing, so the next authoring cycle could shrink seat B back toward 30 | Update the sketch to include E6 (recommendation only — the todo is outside this charge's writable scope) |
| A11 | out of scope | RETRIEVAL-SCOUT-TODO L43 | The sketch still carries the stale fourth token CAPTURED; it is correctly absent from the charge, dispatch and briefs, but would mislead the next authoring step | Replace CAPTURED with PROBED in the todo (recommendation only) |

## What passed, stated plainly (no amendment required)

- Charge sha256 reproduced exactly: b51b18dec545dc58969a331d576a61ffaef97f19744540559d4dd49f61949254.
- Coverage: E1-E11 all assigned, none omitted, none doubled; E6 consistent across charge table and brief B (cap 36 in both).
- Every context figure measured on disk and CORRECT: 5,137 distinct pin10 ward universe (5,230 rows), 5,133 in the owner-year source, 35,985 sales, 120,697 BOR, 42,070 Assessor, TIF 5+18, 5,086 clusters, 2,010 demolitions, 209 tax-sale buyers. No figure is wrong; the 5,133/5,137 pair is a referent difference (A4), not an inconsistency.
- The todo's fourth verdict token CAPTURED appears ONLY in the todo, never in the charge, the dispatch or any brief — scout stays read-only in its vocabulary.
- All five acceptance items are two-sided with real, observable falsifiers.
- Every item is mechanically performable read-only: probe + manifest candidate, no download, no authenticated endpoint.
- Dispatch mechanics: three concurrent background cmd calls, one per brief; GOAT lane ids live; caps 25/36/15 agree across charge table, brief headers and the todo sketch; logs ATTR-SCOUT-{A,B,C}.log distinct and collision-free; gate-then-assemble ordering correct; assembly file correctly orchestrator-only; all three briefs' first lines begin with an alphanumeric character, so the frontmatter failure mode is avoided.
- Seat write scope is unambiguous in all three briefs (each names exactly its own two output paths, with incremental appends).

## Review discipline

Only this file was written. No git write, no deletion, no modification of any charge,
dispatch, brief or todo artifact. No seat was launched and nothing the charge
targets was probed, except the single auth-free public endpoint check recorded in
the frontmatter (data.cityofchicago.org/api/views/3723-97qp.json -> HTTP 404).
All figure verification used /home/greenknight/miniconda/bin/python against local
files. No cost figures appear in this verdict.

judge: ATTR-JUDGE — 2026-11-24
verdict: DISPATCH-READY-WITH-AMENDMENTS (A1, A2, A3, A14 are preconditions)
