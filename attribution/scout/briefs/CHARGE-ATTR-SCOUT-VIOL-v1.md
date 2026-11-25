# CHARGE-ATTR-SCOUT-VIOL-v1 — building-code violations source discovery (read-only scout → manifest)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
The estate has NO pinned building-violations source (verified: no pinned
dataset id anywhere). AMENDMENT-1 A-311BASE correction of the justification:
the gated R1-311 DOES contain a Building Violation SR class — 652 ward-44
rows over 24 months (rank 11). This is a KNOWN BASELINE, not a discovery:
the scout ranks Buildings-department candidates AGAINST it. The Purpose
still holds — no pinned retrieval source exists. Per the
staging pipeline, discovery is SEPARATED from retrieval — this scout picks
nothing to retrieve; it PROBES candidate sources and produces a manifest the
orchestrator locks before any retrieval charge is authored.

## Scope (read-only; bounded)
Probe, for WARD 44 relevance, counts, fields, and granularity ONLY:
1. The 311 Service Requests dataset used by gated R1-311 (stage-5 manifest
   names it "311 resource per scout" — recover the exact id from the stage-5
   raw provenance or scout record; if unrecoverable, note and probe the
   portal's current 311 SR dataset). Question: do Building Violation /
   abandoned-building / dangerous-building SR types exist as a class, and
   what are their ward-44 counts over the last 24 months and all time?
2. Any Buildings-department violations dataset on the portal (search the
   portal catalog metadata; candidate ids must be VERIFIED by a
   $select=count(*) probe + $limit=1 shape row before entering the manifest —
   an id that returns zero or errors is recorded as REJECTED with the
   evidence, never guessed at).
3. For each viable source: endpoint, field list verbatim, ward-44 filter
   feasibility (ward column vs lat/lon vs address-only — an address-only
   source needs the geocode join and is flagged as such), time depth, row
   counts (ward-filtered), and update cadence.

## Deliverables
- `attribution/scout/manifest-candidates-VIOL.md` — the ranked candidate
  manifest (verified ids only, counts, fields, filter path per source,
  REJECTED list with evidence), plus a proposed retrieval manifest sketch
  (endpoint, filter, expected count, field list) for the orchestrator to
  lock.
- No data download. No CSV capture. Read-only probes (count + limit=1).

## First action (A0 baseline)
Close file (`attribution/scout/close-scout-VIOL.md`): git HEAD + full
`git status --short` FIRST.

## Acceptance
SCOUT-CLEAN (every candidate carries probe evidence; the manifest separates
VERIFIED / REJECTED; no unverified id entered) | SCOUT-EMPTY (a probe family
yields nothing — a measured result, reported) | CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Read-only (AMENDMENT-1 A-READONLY: count/limit-1 probes, group-by counts,
and catalog metadata reads — all read-only); no exploration beyond the portal
catalog and named artifacts; do not tidy anything; no git commits; no
deletions; off-manifest findings REPORTED, never acted on; checkpoints are
the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 20.
