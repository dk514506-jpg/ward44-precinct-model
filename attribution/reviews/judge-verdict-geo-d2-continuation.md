# JUDGE VERDICT — CONTINUATION for CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1 (+ CHARGE-ATTR-CAP-D2-EXTRACT-v1 pin discharge)

Continuation judge seat per the continuation mandate. Prior verdict:
attribution/reviews/judge-verdict-geo-d2.md (DISPATCH-READY-WITH-AMENDMENTS,
8 amendments). This file is the ONLY artifact written by this seat.

Amended text: attribution/analysis/CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1.md
(160 lines). sha256 measured on disk:
028f77ce967498bd7efe96537cf1b152a72b12482c7114772b05f5e9bd3113ee — MATCHES the
continuation mandate pin exactly. (Mandate-mandated pin verification; not
charged against the spot-verify budget — even if charged, see budget note.)

Scope discipline: disk-only verification; NO seat launched; NO network probe;
spot-check budget 5, 1 used (declared below); no git write; no deletion; no
charge, dispatch, manifest, capture or log artifact touched. Verdict
vocabulary unchanged: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS /
NOT-DISPATCH-READY; per-amendment tokens FOLDED-VERIFIED / OPEN, extended
only where the mandate itself prescribes the disposition (VOID-VERIFIED for
the withdrawn-D3 pair; PIN-VERIFIED for the chain-of-custody item).

## AMENDMENT DISPOSITION (one line per amendment)

- A-GEO: FOLDED-VERIFIED — AMENDMENT-1 §A-GEO (amended text lines 136-140)
  carries the required edit verbatim: A0 probe records python version +
  import/version for geopandas, shapely, pyproj; geopandas absent + shapely
  present → D1 proceeds shapely-only (prepared-geometry/STRtree PIP — "a real
  geometry library, not a hand-rolled fallback"); NOT-DONE only if BOTH
  absent; the "geopandas available" claim explicitly marked "unverified and
  no longer relied on". Consistent with the Preconditions environment note
  (lines 30-33), which retains the fail-closed floor (verify import at A0,
  never a silent centroid fallback) — the amendment's BOTH-absent rule is the
  later, specific, controlling clause for the shapely-present case.

- A-BASE: FOLDED-VERIFIED — AMENDMENT-1 §A-BASE (lines 142-146) declares the
  universe per deliverable, taking the recommended option: D1 rollup +
  choropleths CITYWIDE over the in-bbox geocoded set, with an in_ward44 flag
  from M4-ward44-boundary.geojson (M4's previously unspecified role now
  fixed) and counted non-ward exclusions per R2; D2's precinct columns
  inherit D1's assignment (consistent with D2.2 "from D1's assignment"); the
  withdrawn D3 W44-21-precinct base clause leaves with D3. Acceptance
  ("every precinct row carries a value or NOT-DATA", denominators, censuses)
  is now decidable.

- A-DETERM: FOLDED-VERIFIED — AMENDMENT-1 §A-DETERM (lines 148-152) defines
  the render-determinism gate as required: the BINDING gate is every CSV
  byte-identical on re-run; PNGs rendered with metadata suppressed via the
  exact dict savefig(..., metadata={'Software': None, 'Creation Time': None});
  any residual PNG diff reported with metadata-vs-pixel attribution, never
  treated as data non-determinism. Makes the Census §determinism clause
  ("byte-identical or the diff", lines 105-106) and the GEOGRAPHY-CLEAN
  "determinism pass" decidable for renders.

- A-CRS: FOLDED-VERIFIED — AMENDMENT-1 §A-CRS (lines 154-156): the 10 m
  approx-boundary distance test computed in projected CRS EPSG:26916
  (Illinois East), tolerance fixed at 10.0 m, PIP may stay in geographic
  coordinates, distance in degrees prohibited. Supplies the units the D1.1
  APPROX rule ("within ~10 m", line 42) needed; the amendment's fixed 10.0 m
  is the controlling value.

- A-MANIFEST: FOLDED-VERIFIED — AMENDMENT-1 §A-MANIFEST (lines 158-160): a
  source-manifest row is appended for the deliverable set, row id PORTGEO-CAP,
  schema as dossier-2e/slices/source_manifest.csv, listing every output file
  + sha. Gives the SHARED RULES carve-out ("except the source-manifest append
  if any", line 118) its named referent and the append a concrete schema.
  Charge 2's parallel clause remains unnamed under the no-amendments
  disposition — recorded below as an accepted residual, non-blocking.

- A-D3-INPUTS/A-CROSSWALK: VOID-VERIFIED — D3 (principal-approved item 8,
  target-sheet four-factor refresh) WITHDRAWN by the principal 2026-11-25
  pending the weighting conversation; no fold required or made. AMENDMENT-1
  preamble (lines 126-134) records both factual findings verbatim-consistent
  with the prior verdict's own measurements: the legacy crosswalk EXISTS
  (tables/crosswalk_legacy_to_2023.csv, 1b-gated, sha
  eb4a1f0083c82996eebf7a3edd2894a3ede7bef0c7a51baf2fd15c1414740cf9 — full
  value matches the SV3 measurement; 73 rows, 41/41 legacy precincts,
  weight-sum dev 4.5e-13) and ballot-measure per-precinct returns EXIST
  (tables/bch_2024_w44_post.csv, 21 precinct rows + referenda_2026_* —
  matches SV1). Both are explicitly routed to the FUTURE target-sheet charge
  so it inherits pinned inputs instead of re-discovering them. D1.3
  (lines 48-50) independently defers crosswalk use out of this charge
  ("returns joins live in the withdrawn target-sheet charge") — consistent
  with the VOID disposition.

- A-SHA-PIN: PIN-VERIFIED — the continuation mandate pins
  CHARGE-ATTR-CAP-D2-EXTRACT-v1 at sha256
  16dfc5a55c908bc92ecdf7998004f0117a13685150d9037ade71f6bbe1fa5fa1, matching
  the value measured in the prior verdict; re-measured on disk this seat
  (SV-C1 below) — unchanged. Chain of custody for the charge-2 text between
  review and dispatch is closed. The amended charge-1 text is likewise
  pinned and verified (028f77ce…, top of this file).

## CONSISTENCY CHECKS

- Folds mutually consistent: A-BASE citywide universe ↔ R2 counted
  exclusions ↔ acceptance per-row clause; A-DETERM ↔ Census determinism
  clause ↔ GEOGRAPHY-CLEAN; A-CRS ↔ D1.1 APPROX flag ↔ pip_audit
  approx-boundary column; A-GEO ↔ A-CRS (the shapely-only route pairs with a
  named projected CRS); A-MANIFEST ↔ SHARED RULES carve-out. No fold
  contradicts another fold or any surviving body clause. Where body text
  retains pre-amendment wording (environment note; "~10 m"; census
  determinism sentence), the AMENDMENT-1 clause is later and specific and
  controls — noted so no faithful seat reads them as conflicting.
- D3 fully absent as OPERATIVE content: no D3 section, deliverable, input,
  step, census line, or acceptance criterion remains (no E1/E6/E7 factor
  sources anywhere; preconditions carry only the D1/D2 inputs). Every
  surviving mention is withdrawal provenance or the mandated VOID record:
  the scope header (lines 6-9), the AMENDMENT-1 preamble (lines 126-134),
  the A-BASE inheritance note (line 146), the D1.3 deferral (lines 49-50),
  and inert prohibition vocabulary (R2's NOT-JOINABLE, R5's weighting clause
  — rules that bind, not work that executes).
- Two cosmetic label residues RECORDED, non-blocking: (1) the H1 title
  (line 1) still carries the descriptor "four-factor refresh" although the
  scope header immediately withdraws item 8; (2) the NOT-DATA-DECLARED token
  definition (line 111) still exemplifies "a factor column", a D3-era
  subject with no referent in this charge. Neither can cause misexecution —
  no D3 work exists to execute and the governing scope section is
  unambiguous. Sweep both whenever the text is next edited (e.g., when the
  future target-sheet charge is drafted).

## SPOT-CHECKS (1 of 5 budget used)

- SV-C1: re-measured attribution/captures/CHARGE-ATTR-CAP-D2-EXTRACT-v1.md —
  sha256 16dfc5a55c908bc92ecdf7998004f0117a13685150d9037ade71f6bbe1fa5fa1,
  identical to the prior verdict's measurement and to the continuation
  mandate pin. Discharges A-SHA-PIN. The charge-1 sha verification at the
  top of this file was the mandate-mandated pin check on the amended text
  under review; counted or not, the seat used at most 2 of 5.

No other disk measurement was taken. All remaining verification (fold
wording, VOID-record values, cross-file consistency, D3 residue scan) is
textual comparison against the prior verdict's recorded findings and the
amended text itself.

## FINAL VERDICT

CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1 (amended text sha 028f77ce967498bd7efe96537cf1b152a72b12482c7114772b05f5e9bd3113ee): DISPATCH-READY
CHARGE-ATTR-CAP-D2-EXTRACT-v1 (sha 16dfc5a55c908bc92ecdf7998004f0117a13685150d9037ade71f6bbe1fa5fa1): DISPATCH-READY
