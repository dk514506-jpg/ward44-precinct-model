# e20-close — CHARGE-ATTR-ANA-E20-OWNER-DONOR-BRIDGE-v1

## A0 baseline (first file action; recorded before any deliverable was written)

- recorded_at: 2026-11-25 (session persisted; A0 command run first)
- charge_id: CHARGE-ATTR-ANA-E20-OWNER-DONOR-BRIDGE-v1
- git HEAD (full sha): `b74396ebc5029481fe1db6746b54292c1bccf2a9`
- python: `~/miniconda/bin/python` — Python 3.13.13
- git status --short (verbatim at A0):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E20.log
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

- INPUT-MISSING-STOP / SHA-MISMATCH-STOP check (all five files present; all shas measured at A0):

| input | pinned sha | measured sha | verdict | data rows | pin source |
|---|---|---|---|---|---|
| `attribution/captures/isbe-d2-38699-contributors.csv` | `2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645` | `2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645` | MATCH | 187 | `isbe-source-manifest.csv` D2-EXTRACT / `isbe-d2-close.md` |
| `attribution/captures/e1-mailing-address-supplement.csv` | `e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af` | `e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af` | MATCH | 457,565 | LINKAGE-GRAPH INPUTS / `e1-close.md` |
| `dossier-2e/dossier-work/d-ownership/owner_year.csv` | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | MATCH | 407,797 | LINKAGE-GRAPH INPUTS / `close-D1` |
| `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | MATCH | 405,582 | LINKAGE-GRAPH INPUTS / `CHARGE-ATTR-CLUSTER-PORTFOLIO-v1` |
| `attribution/captures/lob-clients-full.csv` | `af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e` | `af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e` | MATCH | 22,467 | `lob-clients-source-manifest.csv` / `lob-clients-close.md` |

- No STOP condition fired. Analysis proceeds.

## Match rules (pinned; verbatim from the charge)

> R1 exact normalized name match (case/whitespace/punct-normalized);
> R2 exact normalized address match; R3 donor employer vs client-entity name
> exact normalized; R4 C/O-pattern containment (`C/O` handling per the E1
> gate conventions). NO fuzzy matching, NO nickname folding, NO initials
> expansion — unmatched stays unmatched. Every match row carries which rule
> fired and both source verbatims.

Mechanical operationalization (no inference added):

1. `norm(value)` = uppercase, collapse whitespace, delete non-alphanumeric characters to spaces,
   collapse whitespace again. Used by R1/R2/R3 and the R4 tail comparison only; source fields stay
   verbatim in every output row.
2. R1: `norm(donor_name_verbatim) == norm(owner_year.owner_name)`. Owner strings are the verbatim
   `owner_name` values (non-blank, `owner_name_status != BLANK`). Target = OWNER-UNIVERSE.
3. R2: `norm(donor_address_verbatim) == norm(E1 composite)` where the composite is
   `mail_address_full + mail_address_city_name + mail_address_state + mail_address_zipcode_1`, and
   separately `owner_address_full + owner_address_city_name + owner_address_state + owner_address_zipcode_1`,
   joined with single spaces. Target = OWNER-UNIVERSE. The owner strings reported are all distinct
   verbatim `owner_year.owner_name` values on any `pin10` present in the matching E1 rows; no year
   filter, no dedup of owner strings, no identity resolution.
4. R3: `norm(employer_verbatim) == norm(lob-clients-full.name)`. Client id, year and client address
   are carried verbatim as evidence; no owner fields apply (marked `NOT-APPLICABLE-LOBBY-CLIENT`).
5. R4: literal `C/O` marker detected case-insensitively as `C\s*/\s*O` in both source strings; the
   text after the marker is normalized and containment is tested in either direction. Donor fields
   (name, address, employer) were tested against C/O-bearing `owner_year.owner_name`, E1
   mail/owner address fields (E1 gate convention: C/O strings left verbatim, no source
   normalization) and C/O-bearing lobby client names/addresses. No substring hit without a `C/O`
   marker on both sides; no fuzzy or nickname handling.
6. Detail row = distinct `(donor name, rule, donor field verbatim, matched source verbatim,
   matched owner string verbatim, pin counts/dollars, donor donation sum)` tuple; exact duplicate
   rows from repeated contribution rows are collapsed, matched verbatims and multiplicity counts
   are retained. Identical rule/source pairs are counted once as incidences in the census.
7. Certified reduction dollars: `appeal_reductions.csv`, `stage == CERTIFIED` only, dedup key
   `(pin10, year, source)` (135,194 unique keys, 0 duplicates measured), `reduction_dollars` summed
   over the distinct `pin10` set of the matched owner string across all years. Donation sums are
   grouped by exact `donor_name_verbatim` over all 187 contribution rows (`$148,600.00` all donors).
   Donation sum and certified reduction sum are separate columns and are never combined.

`name/address match is not evidence of identity` — stated verbatim as required. Matches are flags
only; no beneficial-owner inference (R-B3) and no causal claim is made.

## Measured results (all figures from the CSVs)

- **Match census** (`e20-match-census.csv`, 33 data rows): 150 distinct donors. OWNER-ONLY 25,
  LOBBYIST-CLIENT-ONLY 4, BOTH 0, NEITHER 121 (shares 0.17 / 0.03 / 0.00 / 0.81).
- **By rule**: R1 1 donor / 1 incidence / 1 detail row; R2 24 donors / 29 incidences / 17,155
  detail rows; R3 4 donors / 6 incidences / 19 detail rows; R4 0 donors / 0 incidences / 0 detail
  rows. Total detail rows 17,175. Every donor with a rule hit is counted in a match class; no
  donor is dropped.
- **R1 measured hit**: donor `Lakeside Bank` → owner string `LAKESIDE BANK`, 1 pin10,
  certified reduction `$446,822.00`, donor donation sum `$1,500.00` (two verbatim source strings
  `Lakeside Bank` / `LAKESIDE BANK`).
- **R3 measured hits**: 4 donors — `Blitz, David` (employer `BlitzLake` → client `BLITZLAKE`),
  `Denigris, Michael` (`Innovative Parking Solutions LLC` → `INNOVATIVE PARKING SOLUTIONS LLC`),
  `McLinden, John` (`Hubbard Street Group` → `HUBBARD STREET GROUP`), `Millard, Drew`
  (`Concord Capital` → `CONCORD CAPITAL`). Owner columns blank: no owner string applies.
- **R2 multiplicity**: 29 incidences expand to 17,155 verbatim owner-string rows because
  `owner_year` carries many distinct owner strings on one pin10 (measured maximum 1,589 strings
  on matched pin10 `1428207004`). 5,360 distinct matched owner strings are carried; none filtered.
- **Dollar overlay, kept separate**: 29 matched donors contributed `$34,850.00` across all their
  rows (owner-universe matched 25 donors / `$28,350.00`; lobbyist-client matched 4 /
  `$6,500.00`; BOTH = 0 so the two sums do not overlap). The distinct matched owner strings
  cover 724 distinct pin10 and 19,088 certified events totalling `$378,003,592.00` in certified
  reductions. These are two different universes and are reported side by side only; no combined
  figure, ratio, or causal linkage is computed. Donation sum repeats on each detail row for the
  donor; the totals above dedup to distinct donors.
- **LAWSON-RECORD gift-window flags (cited, not recomputed)**: `close-lawson-record.md` lines
  36–41 record RECIPIENT-LAWSON 85 rows across 5 verbatim spelling variants,
  `within_90 = 3,586` and `within_365 = 13,218`; source `attribution/analysis/lawson-record/close-lawson-record.md`
  (flags table `gift_window_flags.csv`). These counts are carried verbatim into the census.
- **Two-Lawson separation rules (D2 gate, applied to any Lawson string)**: committee 38699
  ("Friends of Bennett Lawson") is the incumbent extraction target; committee 18257
  ("Friends for Lawson", Huntley IL) is "a different Lawson, gate-flagged" and is "NOT incumbent
  data and never mix[ed] with 38699 output"; output files are "one set per committee, never mixed"
  (`isbe-d2-38699-contributors.csv` vs `isbe-d2-18257-contributors.csv`, combined census keyed by
  committee_id+period). Source: `attribution/captures/CHARGE-ATTR-CAP-D2-EXTRACT-v1.md` §scope /
  §5 / acceptance, `judge-verdict-geo-d2.md`. Only the 38699 file was consumed here; the 18257
  file was not read, and no Lawson string was merged across committees.

## Determinism note

Build command (no network, no git writes, idempotent manifest upsert):
`~/miniconda/bin/python attribution/analysis/owner-donor-bridge/build_owner_donor_bridge.py`.
Executed twice from disk after the final edit; both runs produced byte-identical outputs.
Inputs re-hashed after the re-run: all five remain MATCH to their A0 pins.

| file | run 1 sha256 | run 2 sha256 | verdict |
|---|---|---|---|
| `e20-match-census.csv` | `815ebbc992c250415581f5cefe273f1bfc93cedac7dacb70309a378b57b8ef25` | same | BYTE-IDENTICAL |
| `e20-matched-detail.csv` | `ff705c25455ab216f601720c62799bcbef1849953f0a446f6031ee7c1cf4d927` | same | BYTE-IDENTICAL |
| `build_owner_donor_bridge.py` | `305e240d78f80969cceb81e4b0546b5a3394f9a9799f2a7e40964e52bb3d0002` | same | BYTE-IDENTICAL |
| `attribution/analysis/wave-manifest.csv` | `334e0d3135ad7ca15baf2b1b06ea360cb829123bd4261ee7f521f434266f40ef` | same | BYTE-IDENTICAL (row `E20-BRIDGE` present once) |

Construction note: a provisional `E20-BRIDGE` manifest row was written on the first exploratory run
and refreshed in place when exact-duplicate detail rows were collapsed; no row was deleted and no
other manifest row was altered. The two final runs made no changes to any file.

## Deliverables

`attribution/analysis/owner-donor-bridge/e20-match-census.csv` (33 rows),
`attribution/analysis/owner-donor-bridge/e20-matched-detail.csv` (17,175 rows),
`attribution/analysis/owner-donor-bridge/build_owner_donor_bridge.py` (determinism harness),
this close file, and the `E20-BRIDGE` row in `attribution/analysis/wave-manifest.csv` using the
`dossier-2e/slices/source_manifest.csv` 11-column schema (header was already present; no recreation
needed).

## Off-manifest findings (REPORTED, not acted on)

- The charge describes the gated owner universe as "E1 mailing 457k rows; owner strings + C/O
  patterns — table named in the LINKAGE-GRAPH charge INPUTS section". The E1 capture has no
  owner-name column (11 address/pin/year fields only), and LINKAGE-GRAPH R-2 says e1's role is
  "provenance/source_datasets only — no deliverable consumes an e1 column". Here E1 address fields
  are consumed for R2/R4 as the charge explicitly pins them, and owner strings come from the other
  LINKAGE-GRAPH INPUTS table named there (`owner_year.csv`, `owner_name`). Pointer ambiguity
  disclosed; no source was changed.
- `owner_year` carries 1,589 distinct owner strings on matched pin10 `1428207004` and up to 643 on
  a single `(pin10, year)`; multiplicity is carried verbatim, not resolved or filtered.
- 0 donor name/address/employer fields contain a `C/O` marker, while the E1 capture has 102 C/O
  lines and the lobby client capture has 928 C/O rows (matching the gated `lob-clients-close.md`
  count). R4 therefore has no possible donor-side hit even though both other universes carry C/O
  strings.
- `DISTINCT-OWNER-STRINGS` measured here is 39,209 non-blank `owner_name` values; an earlier
  exploratory count of 39,210 included a blank-stripped string. The build's 39,209 is the count of
  carried strings (blank excluded per R1).

## Walls held

Facts only; flag-not-filter (matches recorded, never treated as identity or causation; the required
phrase appears verbatim above); no beneficial-owner inference (R-B3); two-Lawson separation rules
applied; no git commits; no deletions; off-manifest findings REPORTED above. Facts-only scan over
detail-row data: ran, 0 hits (stems not reproduced here).

## Verdict

**ANALYSIS-CLEAN** — all deliverables present; A0 shas and row counts verified; determinism
byte-identical on two final re-runs; exact-string rules pinned and printed; all four match-rule
cells and both source verbatims carried; donation and certified-reduction columns kept separate;
LAWSON-RECORD counts cited, not recomputed.
