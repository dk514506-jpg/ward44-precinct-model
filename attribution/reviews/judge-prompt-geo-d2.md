You are an independent pre-dispatch judge for TWO staged charges. Disk-only
verification; NO network; max 5 spot-verifies total. Append lenses
INCREMENTALLY to attribution/reviews/judge-verdict-geo-d2.md (create first).

1. attribution/analysis/CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1.md
   (sha256 9d34b1a6dbdc07cb92b373f1503ad0ce30df16ab674ff25fce288fa0c2d6cd24)
   — analysis charge: D1 precinct PIP of geocache over gated 2025 geometry,
   D2 practitioner geography, D3 four-factor refresh UNWEIGHTED.
2. attribution/captures/CHARGE-ATTR-CAP-D2-EXTRACT-v1.md
   (sha256 printed below; verify it matches the file on disk)
   — extraction charge: pdftotext -layout over four gated ISBE D-2 PDFs,
   verbatim parse spec, per-PDF reconciliation vs printed totals, committee
   files never mixed.

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- GEOCACHE gate appendix (commit c0e2ec7): 3,902 matched / 108 No_Match /
  31 Tie; 270 matches outside Chicago bounds are TRUE out-of-state mailing
  addresses — bbox filter mandatory before PIP; axis-swap + approx-boundary
  guards are standing skill rulings.
- cluster_portfolio: 4,042 rows, reduction_certified_dollars column, gate
  13974e2; pin10_cluster_map gated same commit.
- practitioner_by_owner 96,901 rows w/ nonadditive_note; practitioner_overlap
  401 rows (2e gated records).
- Geometry: verified/stage-1/M2-precincts-2025.zip + M4-ward44-boundary.geojson
  are the ONLY geometry sources; legacy 2013-2022 zip exists but no crosswalk
  on disk — legacy contests must ship NOT-JOINABLE, never blended.
- Stage-2 returns on disk: E1-2023-aldermanic-w44.csv + mayoral/GE files;
  ballot-measure per-precinct presence UNKNOWN — D3 says join if present
  else NOT-DATA; verify presence at disk as a spot-check.
- ISBE gate de50bc0: 4 PDFs %PDF-verified, shas as pinned in the D2 charge;
  pdftotext at /usr/bin/pdftotext (a sibling seat's "absent" claim was
  disproven at gate); 38699 = incumbent (Friends of Bennett Lawson),
  18257 = DIFFERENT Lawson (Huntley IL) — files must never mix.
- ~/miniconda/bin/python has the numeric stack; default python3 lacks numpy.

LENSES:
L1 EXECUTABILITY — geopandas availability unverified: the charge makes
missing-geopandas NOT-DONE-with-blocker (acceptable? or should A0 probe
deeper?); D1-D3 sequencing within cap 30 plausible; D2-EXTRACT cap 15 for
4 PDFs plausible.
L2 ACCEPTANCE INTEGRITY — NOT-DATA vocabulary well-defined; parse_ok=0 +
raw_line carry; reconciliation both-figures-verbatim; determinism re-run
defined for a plotting charge (PNG byte-identity may differ — is the
determinism clause well-defined for renders?).
L3 ATTRIBUTION/DATA SAFETY — PIP within-10m APPROX rule; axis-swap guard;
out-of-bbox excluded-and-counted; donor fields verbatim-never-normalized.
L4 BOUNDARY — no characterization anywhere; unweighted D3 (no rank column
emitted; principal weighting only reproduced with provenance); two-Lawson
separation in D2-EXTRACT.
L5 COORDINATION — output trees disjoint (analysis/portfolio-geography/ vs
captures/isbe-d2-*); both can run concurrently; GOAT lanes, session
persisted, cd bound, non-'---' first bytes.

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY.
