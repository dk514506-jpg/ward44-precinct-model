---
charge_id: CHARGE-ATTR-N2-CORRIDOR-JOIN-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction to reassess data
  against the Lakeview narrative (Southport/Belmont/Halsted + residential
  streets, gentrification since the 90s); corridor stratification named
  the cheapest conversion of ward-level findings into corridor statements.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/n2-corridor/

## PRIMARY OBJECTIVE
Build the CORRIDOR AXIS as a new frozen input — every ward-44 pin10
classified as CORRIDOR-COMMERCIAL (Belmont Ave, Halsted St, Clark St,
Southport Ave frontage), RESIDENTIAL-STREET (the 16 named residential
streets), or OTHER — and re-cut every gated pin-level artifact by
corridor: deeds, wrecking placements, renovation onsets, signed
wrecking→renovation lags, and flip pairs. Output: deterministic CSVs
under analysis/n2-corridor/ plus a corridor readout summary.

## CORRIDOR AXIS DEFINITION (pre-registered; applied as written)
- CORRIDOR-COMMERCIAL: property_address street segment ∈ {BELMONT AVE,
  HALSTED ST, CLARK ST, SOUTHPORT AVE}.
- RESIDENTIAL-STREET: ∈ {SHEFFIELD AVE, MELROSE ST, ROSCOE ST,
  WELLINGTON AVE, ALDINE AVE, OAKDALE AVE, CORNELIA AVE, HAWTHORNE PL,
  CLIFTON AVE, NEWPORT AVE, LAKEWOOD AVE, BUCKINGHAM PL, KENMORE AVE,
  ORCHARD ST, BRIAR PL, SURF ST}.
- Classification by exact match on the canonical street segment
  extracted thus: (1) uppercase property_address; (2) strip trailing
  unit tokens after the street suffix (measured: 13,344/18,187 rows
  carry post-suffix tokens — unit numbers, compass-letter units,
  #, hyphenated forms); (3) the street segment = the final (street-name
  words + suffix) where suffix ∈ {AVE, ST, PL, DR, PKY, BLVD, RD, CT,
  WAY, TER, LN, CIR}; match the segment against the 4 commercial + 16
  residential canonical strings verbatim (multi-word names matched
  whole: e.g. segment HAWTHORNE PL, not word HAWTHORNE). UNKNOWN +
  blank address rows (measured count reported) fall in class
  UNCLASSIFIABLE-ADDRESS (counted, never forced). The seat reports the
  strip-count distribution and the UNCLASSIFIABLE count in the close;
  any address matching neither list = OTHER. Address source = the
  stage-8 2026 snapshot; [SS] caveat inherited and pinned in the
  output header rows. AXIS GRAIN: n2-corridor-axis.csv is PIN-grain —
  one row per distinct pin10 (5,133 expected). One pin10 → exactly one
  class: collect all its address rows' street segments (per the strip
  rule); if any segment is commercial → CORRIDOR-COMMERCIAL (check
  order BELMONT AVE, HALSTED ST, CLARK ST, SOUTHPORT AVE; first hit
  recorded); elif any is residential-list → RESIDENTIAL-STREET
  (first-listed street recorded); elif all rows UNCLASSIFIABLE →
  UNCLASSIFIABLE-ADDRESS; else OTHER. The multi-row-pin count (1,051
  measured with >1 row) and the per-class commercial-win count are
  reported in the close, never silent.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b
2. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
3. attribution/analysis/condition-transitions/e19-renovation-onsets.csv
   sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126
   (universe = the 600 FIRST-YES-PIN rows only — all year-numeric,
   0 blanks, range 1999–2026; the 30 ONSET-YEAR aggregate rows are
   NEVER re-cut — they are the file's own year roll-up and checksum;
   the 1999 first-snapshot mass (403 measured, NOT 404) is CARRIED as
   its own FIRST-SNAPSHOT-ARTIFACT band, never dropped silently and
   never narrated as a wave peak — it marks condition-censoring
   (series blind pre-1999))
4. attribution/analysis/t13l-lag/t13l-pin-join.csv
   sha256 ce05f7ad7654cf5048a7e5013a50909057910dc32124ad024e6fdf503ad584ae
5. attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv
   sha256 4771ca49b55b776d6f2f206c0c20d6fc8dce7e069c333aaac1b0785c53a47c4b
6. attribution/analysis/t13f2-flippers/t13f2-flip-pairs.csv
   sha256 78aec6d4ec4ad8bf80628e64d404e942b35a61722e238dc11b7284c48d947deb
7. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a

## ANALYSIS (pre-registration)
Under analysis/n2-corridor/:
1. n2-corridor-axis.csv: pin10, class, street, address; full 18,187-row
   universe classified; class census in the close.
2. n2-deeds-by-corridor.csv: the 841 wave-1 deeds (0 blank
   recorded_dates measured) × (corridor via pin10→axis join, decade
   bucket by recorded_date calendar year: 1985–1989 / 1990–1999 /
   2000–2009 / 2010–2019 / 2020–2026, lower bound inclusive) counts;
   consideration-presence rate per cell (presence = non-blank
   consideration cell, never imputed).
3. n2-wrecking-by-corridor.csv: placed wrecking on the 509
   BRIDGE-BASIS (t13r-placed-wrecking-address-bridge.csv rows; year =
   bridge issue_year) × (corridor via pin10→axis join); the two T13M
   bands re-read per corridor on this basis. ORCHESTRATOR RULING
   (NQ verdict N2-A9): the 3 T13B token placements (44016=1, 44019=2)
   are excluded — their pin10s are not enumerable from any named input
   — so every wrecking figure here is labeled 509-BRIDGE-BASIS, and
   the 3-permit delta vs the T13M 512-basis is minuted in the close
   (basis contradiction closed pre-dispatch, not at runtime).
4. n2-onsets-by-corridor.csv: the 600 FIRST-YES-PIN rows × (corridor
   via pin10→axis join, year), 1999 band (403 expected) labeled
   FIRST-SNAPSHOT-ARTIFACT.
5. n2-lag-by-corridor.csv: the 97 T13L join rows (key = pin10; basis
   carried) × (corridor via pin10→axis join), primary lag =
   earliest-wrecking convention; sensitivity latest-wrecking lag
   columns carried alongside, never substituted; buckets ≤0, 1-3, 4-7,
   >7 per the T13L distribution convention.
6. n2-flips-by-corridor.csv: the 192 flip pairs (key = (pin10,
   d1_doc_number, d2_doc_number) per T13F2Q-A11) × corridor of the
   parcel via pin10→axis join.
7. n2-summary.md: corridor readout — which corridors carry the
   demolition bands, where the transition wave sits, flip activity by
   corridor; every corridor-empty cell declared EMPTY (a null result is
   a result), never dropped.
- NO-FETCH LAW absolute (all inputs at disk); PROBE-FETCH = gate FAIL.

## ACCEPTANCE (falsifier each)
- [ ] Axis census reconciles: pin-grain rows sum to 5,133 distinct
      pin10 across the four classes (3 named + UNCLASSIFIABLE-ADDRESS;
      OTHER included in the sum); row-grain cross-check sums to 18,187
      address rows. FALSIFIER: any count gap at either grain
      (bidirectional).
- [ ] Deed re-cut reconciles to 841 wave-1 rows exactly (key =
      (pin10, doc_number) at row grain); wrecking re-cut reconciles to
      509 BRIDGE-BASIS rows exactly (key = bridge row identity),
      summed across corridors, the 3-token delta minuted. Lag re-cut
      conserves the 97 join pin10s exactly (key = pin10). Flip re-cut
      conserves the 192 pairs exactly (key = (pin10, d1_doc_number,
      d2_doc_number)). FALSIFIER: any key-set gap in either direction
      on any of the four.
- [ ] Onset re-cut reconciles to the 600 FIRST-YES-PIN rows exactly
      (403 in the 1999 band + 197 in 2000–2026, summed across
      corridors = 600; the file's ONSET-YEAR roll-up rows cited as
      checksum only). FALSIFIER: any count gap (bidirectional).
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or any
      HTTP tool call in the seat's persisted session transcript (the
      cmd-lane session jsonl whose usage.costUsd records the close
      sums); the only network-host strings in the session are inert
      text already present in frozen inputs
      (crs.cookcountyclerkil.gov). The seat re-measures
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256
      at gate and at close and asserts equality with
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49.
      FALSIFIER: any fetch/search tool event or any chunk-log sha
      change.

## NON-GOALS
No corridor inference beyond the declared classes; no new captures; no
memo edits; no N1 narrative claims (the summary reports, it does not
narrate).

## DEFECT LEDGER
1. Corridor classes rest on the 2026 situs snapshot [SS] — a parcel
   renumbered/re-addressed since the 90s is classified by today's
   address; carried as caveat in every output header, never resolved
   here.
2. Commercial frontage is street-name-based, not land-use-based — a
   residential building on Belmont is CORRIDOR-COMMERCIAL; declared.
3. Multi-address parcels (con dos) take CORRIDOR-COMMERCIAL precedence;
   the affected count is reported in the close, never silent.
4. Flip pairs are corridor-tagged by the PARCEL's class only; buyer/
   seller residence geography is unknown and out of scope.
5. Unit-suffix parse risk (largest execution risk): 13,344/18,187
   stage-8 addresses (measured) carry post-suffix unit tokens; the
   strip rule governs, and any strip-count drift vs the close's
   reported distribution re-opens the axis.
6. The 1999 band is a CENSORING marker (403/600 FIRST-YES-PIN rows;
   conditions unobservable pre-1999), never a wave peak — corridor
   narratives that rank 1999 as a peak fail the G4a-equivalent caveat.
7. As-of-situs drift (T13G bound): bridge placements resolve against
   the 2026 situs snapshot; T13G measured that as-of issue year a
   share of placements lack pre-issue-era address rows — corridor
   classes rest on 2026 situs, so some wrecking placements may
   classify by a later address — carried as [SS] in every output
   header, quantified by citation (no recomputation here).

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. Session persisted; costUsd measured. Tiering: flash tier.
