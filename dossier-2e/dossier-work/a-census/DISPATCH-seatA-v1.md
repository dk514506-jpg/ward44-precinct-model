DISPATCH — SEAT A (CENSUS & ROSTER) under DISPATCH-2E-DONOR-DOSSIER-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
and the dispatch document at:
/home/greenknight/ward44-model/dossier-2e/DISPATCH-2E-DONOR-DOSSIER-v1.md

Read BOTH first via absolute paths. The charge is the contract (THE CHARGE
WINS); the dispatch assigns your phase and file ownership.

Your phase: SEAT A — G0 (new retrievals only), G1 (donor census), G2 (entity
roster). You are the FIRST of three seats; seats B and C consume your handoff.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/dossier-work/a-census/ .
  Any read outside /home/greenknight/ward44-model is auto-rejected; you may
  read anything inside the repo but write ONLY in your workspace. Never run
  git write operations. Never rm/delete. Do not clean up — files on disk are
  the deliverable.
- G0 scope is NEW retrievals only: ISBE D-2 filings (Friends of Bennett
  Lawson, all periods since 2019), Socrata lobbyist contributions
  (p9p7-vfqc), Illinois SOS entity lookups for the roster. Do NOT re-retrieve
  or re-manifest the frozen reference material
  (dossier-2e/slices/REFERENCE-MANIFEST-2e.csv, sha 5feb9211...) — it is
  already locked and belongs to seat B.
- G1 census: EVERY itemized donor since 2019; mechanical real-estate flag
  rule exactly as the charge states (enumerated token list; LOBBYIST-GIFT for
  p9p7 rows; no client-relationship inference). Per-period itemized totals
  reconciled against each filing's own reported totals; a period that cannot
  be reconciled is declared, not smoothed.
- G2 roster: 100% of flagged donors get entity rows with evidence_refs.
  Peak and JBJ Properties get explicit resolution rows (CONFIRMED with
  evidence, or ABSENT-DECLARED with >= 3 sources and >= 5 exact string
  variants tried, query date recorded). SOS entity lookups: exact legal
  names and variants only — no fuzzy matching anywhere; a wrong attribution
  is defamatory and fatal.
- ISBE retrieval may resist programmatic download (defect D1): if so, declare
  the gap with the exact blocker and use the labeled fallback
  (chicagopolitics.org aggregate + Socrata rows, census_basis=FALLBACK),
  reconciling against the fallback's own published totals.
- Write your manifest (source_manifest_a.csv) BEFORE captures; small appends;
  every capture sha'd as you go.
- Facts-only: the charge's grep list applies to your deliverables.
- Close file: a-census/close-a.md with per-goal status, the per-period
  reconciliation table, declared gaps, AMBIGUITIES, and the HANDOFF block
  (artifact paths + sha256 + row counts) — seats B and C consume it.
- Record ambiguities; never resolve silently. Do NOT write cost figures.
