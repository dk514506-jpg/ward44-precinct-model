# DEFECT-2 RESOLUTION — bucket-first amendment applied (PRINCIPAL-RATIFIED)

Date: 2026-11-29. Authority: principal order in session, verbatim:
"recommendation to fix defect-2 is approved."

Basis: MNJ verdict `map-fabric/verdict-MNJ.md` (SOUND-WITH-AMENDMENTS,
§4 + RECOMMENDED-AMENDMENT) concurring with MVR's assessment: the bare
precedence sentence (unit_count > class > footprint) orders *signals*;
manufacturing a rental band for a *designation* class reproduces the
error TE4 rejected. Weight of authority favors bucket-first.

## Amendment applied

On the 1,044 collision-tagged designation rows
(`signal_collision` contains `count-vs-class:condominium` (1,040) or
`count-vs-class:institutional_exempt` (4)):

- `unit_band`: count-derived rental band → `UNKNOWN`
- `band_source`: `count` → `class` (mirrors the 1,498 existing
  UNKNOWN,class rows — same semantics: designation class yields no
  rental band)
- designation flags retained untouched (`condominium` 1,040,
  `institutional` 4)
- all other 45 columns on all other 4,186 rows: byte-identical
  (verified cell-for-cell against the pre-fix copy)

Bands moved to UNKNOWN (count-derived, before): three-flat 353 / 4-6 337 /
7-12 144 / 13-30 110 / 51+ 47 / duplex 29 / 31-50 24 = 1,044.

## Grain transition

- UNKNOWN band: 1,692 (32.4%) → **2,736 (52.3%)**
- band_source: class 2,547→3,591 / count 1,044→0 / footprint-inferred 1,445 /
  UNKNOWN 194 (unchanged)
- `unknown-by-band-source.csv` regenerated from the amended master
  (14-cell table → 7-cell; seat's duplicated-header quirk not carried)

## Shas

| artifact | before | after |
|---|---|---|
| parcel-master.csv | 255594f0534e2f9d7bf5871d8f68ba337032c6f92a61423fee568f44c1c62ba8 | f6d18867120a7e4e1900fc800c3a99cc2274d2645e7cdc05701110a03b1492f7 |

Pre-fix copy retained: `~/.hermes/cache/scratch/parcel-master-before-defect2.csv`
(git history at 7866c44 is the frozen count-first authoritative original).

## Provenance notes

- No re-derivation from raw sources; the `signal_collision` tag is the
  audit hook that made this deterministic and reversible (MNJ §4).
- `mvr-verify-results.json` (30/30) and `verify_msd.py` (29/29) attest to
  the count-first artifact and remain frozen; the B-clause figures they
  cite (UNKNOWN 1,692 etc.) describe the PRE-amendment grain. This file
  is the superseding disposition for the 1,044 rows. A downstream seat
  re-verifying the amended master should treat this record as the
  authoritative grain statement.
- Applied as a deterministic orchestrator fold under the principal's
  explicit order (mechanical row-reassignment only; no seat dispatched —
  a seat would re-derive what the collision tag already pins).
