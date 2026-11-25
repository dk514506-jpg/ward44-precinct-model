# CHARGE-ATTR-CAP-E13E14-CHAR-v1 — Assessor building characteristics for the ward parcel universe (pure capture: residential E13 + commercial E14, one seat, one access mode)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Discovery basis (pinned)
- Skill record (AMENDMENT-1 A-SKILREF: citation anchored to on-disk evidence
  in attribution/analysis/clark-characteristics/ metas + query_census.txt,
  which carry both dataset ids, field names, and the pin-format trap):
  - `x54s-btds` — Assessor Residential Single & Multi-Family Improvement
    Characteristics (<7 units), 1999-present, `pin` PLAIN 14-char, fields (AMENDMENT-1 A-SCHEMA: the authoritative column list is
    meta-x54s-btds.json in attribution/analysis/clark-characteristics/ —
    capture $select=* and record the header verbatim as the field record;
    includes char_bldg_sf, char_apts, char_yrblt and the
    condition/desirability, construction quality, renovation and
    vacancy-on-pin classes). One SNAPSHOT per year;
    coverage per parcel ENDS when it leaves residential classes — that
    absence is STRUCTURAL and ships as a year-coverage table, never a gap.
  - `csik-bsws` — Assessor Commercial Valuation Data, 2021-present,
    **`keypin`/`pins` DASHED 17-char** ('14-20-104-006-0000') — a bare-14
    query silently returns ZERO rows (skill-verified trap). Fields:
    tot_units, bldgsf, gross_building_area, yearbuilt, property_type_use,
    finalmarketvalue, occupancy/revenue. Probe the format with a $limit=1
    row before writing any filter.
- Universe: the gated pin10 universe (5,137 distinct pin10s, 5,230 rows, chunked = 10\u00d7500 + 137 = 11 chunks; AMENDMENT-1 A-UNIV: 5,133 was the E1/SLICE-B source-observed count — E13/E14 observed counts will differ and carry verbatim), from `dossier-2e/slices/work/universe.json`
  and `dossier-2e/slices/source_manifest.csv` (SLICE-B row, sha-pinned there).

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. FIRST DATA ACTION per dataset: format probe ($limit=1) — confirm E13 pin
   shape (plain 14) and E14 pin shape (dashed 17) with the row quoted
   verbatim in the close file. Format mismatch = STOP-and-report.
2. Composed SOQL filters (skill-derived, never naive):
   - E13: `substring(pin,1,10) IN (<chunk of 500 pin10s>)`
   - E14: `substring(replace(keypin,'-',''),1,10) IN (<chunk of 500 pin10s>)`
   (AMENDMENT-1 A-KEYPIN: the column is `keypin`, not `pin` — as written the
   first E14 count query errors on an unknown column)
   Full-field capture (`$select=*`), `$order=:id&$limit=50000&$offset={n}`
   per chunk; paginate until short page; chunk log + resume surface as in
   the E1 charge.
3. EXPECTED-COUNT = the SUM of the 11 per-chunk count queries per dataset,
   recorded per chunk in `e13e14-chunk-log.csv` BEFORE capture; paginated
   rows must equal each chunk's count exactly (delta verbatim). A count of 0
   for a chunk is a measured result (e.g., commercial-only pins absent from
   the residential snapshot) — recorded, never retried differently.
4. Retry ladder: 15s/60s; third failure = chunk marked FAILED in the chunk
   log with the blocker (per-lane verdicts allowed).
5. Year-coverage table (E13): per pin10, which years have rows — printed
   with the structural-absence note; never interpolated.
6. No joining, no filtering beyond the pin chunks, no interpretation.

## Deliverables
- `attribution/captures/e13-reschar-ward-universe.csv` (E13, all years)
- `attribution/captures/e14-commval-ward-universe.csv` (E14, 2021-present)
- `attribution/captures/e13e14-chunk-log.csv` (per-chunk counts + statuses)
- `attribution/captures/e13e14-close.md` (A0 first: git HEAD + full status +
  format-probe rows + precondition shas; then census)
- `attribution/captures/e13e14-source-manifest.csv` append (row ids E13-CHAR,
  E14-CHAR, schema as `dossier-2e/slices/source_manifest.csv`)
- Census per file: sha256; row counts vs EXPECTED (delta verbatim); page sum;
  distinct pins; year-coverage table (E13); empty-field census; header
  verbatim as the field record.

## Checkpoint blocks (AMENDMENT-1 A-T1)
After every chunk: chunks done, cumulative rows, HTTP statuses, retries,
target line count, T1 lines (`usage-turns:`, `usage-estimate:`) appended to
e13e14-close.md, plus the burn-rate CAP-BREACH-STOP rule against cap 35.

## SIZE-GATE-STOP (AMENDMENT-1 A-SIZEGATE)
Any per-chunk count > 20,000 (E13) or > 5,000 (E14) means the pin filter is
not binding: STOP at the count stage, report both figures verbatim, capture
nothing. ROW-DELTA-STOP trigger defined: pagination total != recorded
per-chunk count -> STOP, both figures verbatim, deliver nothing else, end.

## Acceptance (verdict vocabulary)
CAPTURE-CLEAN (counts == per-chunk EXPECTED sums exactly; format probes
quoted; chunk log complete; no FAILED chunks) | ROW-DELTA-STOP |
CHUNK-FAILED-STOP | FORMAT-MISMATCH-STOP | CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first cadence after every chunk; batch shell per turn; cite-don't-probe
(the format traps above are settled); no exploration beyond the two named
endpoints; do not tidy anything outside attribution/captures/ (except the
source-manifest append); no git commits; no deletions; off-manifest findings
REPORTED, never acted on; checkpoints are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 35.
