# VERDICT — Seat TJ4 (independent-blind judge, ward-fabric charge)

Seat: TJ4 — meta/muse-spark-1.3-contributor (opencode lane via OpenRouter, live-resolved).
Not commandcode/GOAT, not Nous, not Xiaomi local CLI.
Charge reviewed: map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md (sha256 238724b5e50f376685fdc2489298bb9ae524c5191549b12d2cd9e755afb1a602 — sha16 pin 238724b5e50f3766 VERIFIED Gate A first action, MATCH, before any body read).
Panel charge: map-fabric/CHARGE-MAP-FABRIC-QA-PANEL-v1.md (sha256 bdcad391aa8574682408e13ec2768a4f8c5fd037cf586391ad284f6388eb657f — verified first action).
Status: CLOSED. Marker last.

BLINDNESS RECORD (auditable): Section 1 below was measured and drafted from disk BEFORE any read of TA4/TE4 verdicts. Skeleton written first (write-first), marker last. Section 2 read of TA4 occurred ONLY after Section 1 measurements were complete and is disclosed there. TE4 verdict file was absent at close time (reviews/ contained only verdict-TA4.md + this file's skeleton) — recorded, not substituted.
NO-FETCH: zero network fetches by this seat; metadata-only local streaming reads. No bulk downloads.

---

## SECTION 1 — INDEPENDENT M1/M2/M3 PASS (blind; written before any TA4/TE4 read)

### Gate A + re-measurement (this seat, on disk, streaming)

| # | Charge §EXISTING BASE claim | Re-measured (this seat) | Verdict |
|---|---|---|---|
| 1 | n4 geojson: 5,230 physical parcels, MultiPolygon, pin10/pin14/pid/precinct/area | 5,230 features, all MultiPolygon; props pin10/pin14/pid/ward_precinct/parceltype/area_m2 (+pinu/poly_id/n_parts); pin10 distinct = 5,137, null = 0; ward_precinct null = 0; NO `crs` member in file | CONFIRMED counts; pin10 NOT unique (5,137 distinct); CRS unembedded |
| 2 | b1 geojson: 6,917 footprints (area_m2, height_m, stories, year_built, cent_pin10, join_status) | 6,917 features; named props present; join_status JOINED 6,914 / UNJOINED 3; height_m non-null = 0/6,917 (column all-null); stories='0' on 3,323 (48%); year_built '0' on 2,957 (43%); NO `crs` member (keys: b1_metadata/features/type) | CONFIRMED counts; height signal ABSENT; stories signal ≤52% |
| 3 | stage8: 5,230 rows, pin14/pin10, ward_precinct, parceltype, property_class/r6_class, assessed_value, unit_count, lot_area_m2, value_per_m2 | 5,230 rows; 12 cols as listed (+pin_lot_area_m2); pin10 distinct 5,137; ward_precinct null 0 (21 precincts); parceltype 1/3/2/5/6 = 4133/1034/41/19/3; unit_count zero-or-blank 4,186/5,230 (80.1%: '0.0' 4,029 + blank 157); nonzero unit_count only 1,044 rows, of which 1,039 are class 299 (+4 EX +1 599); class 211 (1,484 rows) nonzero = 0; assessed_value blank 157 = exactly the 157 blank-r6 rows | CONFIRMED counts; unit_count null-signal on 80%; 211-class has NO count signal |
| 4 | e15 violations 8,714 rows, geocoded, dated, codes/descriptions/dispositions/fines | 8,713 data rows (NOT 8,714 — off by one); 21 cols incl. address/lat/lon/ward/violation_date/disposition/fine; NO pin10 column whatsoever; ward!=44 = 0; null lat/lon = 3; violation_date >= 2020-01-01 = 539/8,713 (6.2%); dispositions Liable 3,661 / Non-Suit 2,832 / Default 662 | OFF-BY-ONE on count; join key ABSENT (no pin10); post-2020 slice is 6.2% |
| 5 | assessor PIN↔address dir | exists; parcel-addresses-stage8.csv present | CONFIRMED existence (join rate not re-measured this seat — left to TE4) |
| 6 | crs-deeds corridor subsets | present (not re-counted this seat) | CONFIRMED existence |
| 7 | institutions graph w44_institutions.csv | present (not re-counted this seat) | CONFIRMED existence |

Material derived facts (measured above, load-bearing for M1):
- F-J1: pin10 grain ≠ row grain. stage8 5,230 rows → 5,137 pin10; n4 5,230 feats → 5,137 pin10. 49 multi-polygon PINs per N4 close. "1 row per physical parcel (5,230), pin10 unique" demands both grains at once — unsatisfiable as written.
- F-J2: unit_count is a one-class signal. All nonzero counts live in 299 except 5 rows. Every other named class (211/206/212/295/315/391/278/210/…) carries unit_count '0.0' on 100% of rows. The mandate's "class vs count collision" can only fire inside 299 — but the charge names no winner anywhere.
- F-J3: e15→PIN is a resolution task, not a join. No pin10 column exists; the charge's "overlays joined by pin10 … per-PIN aggregation from e15 filter" is unexecutable without a stated resolution rule (address-normalisation? fuzzy threshold? spatial point-in-polygon fallback? tie-breaks? audit?).
- F-J4: CRS is convention-only. Neither geojson embeds `crs`; N4 close declares geographic + EPSG:6454 reprojection discipline, but the fabric charge never pins an output CRS or a CRS-mismatch acceptance check. One undocumented re-export breaks every distance/area derivation silently.
- F-J5: footprint inference rests on ≤52% stories coverage, 0% height, 2015-vintage b1 vs 2021 n4 vs 2026 PIN universe. "Footprint-inferred" as a band_source is honest only with a stated minimum-signal rule — absent.
- F-J6: school-parcel class limb is dead on current disk: zero 781/782 rows in stage8 (full 50-value r6 inventory scanned). The institution-match limb has no stated key (institutions file is org-keyed, not PIN/address-keyed per TA4-independent observation avoided here — stated as charge-text gap: charge never names the match key).
- F-J7: value overlay is sparse/zero-inflated by construction (corridor-only deeds + 157 blank assessed = blank-r6 rows), yet Acceptance has no coverage threshold or GAP-shape requirement.

### M1 — CHARGE QUALITY (derivation soundness)

Label convention: [BLOCKING] = must fix before dispatch (two engineers would diverge, or acceptance unfalsifiable); [ADVISORY] = fix in patch, dispatchable with note.

**[BLOCKING] B-J1 — Master grain contradiction (Acceptance ¶1).**
"1 row per physical parcel (5,230), pin10 unique, precinct join rate 100%." Measured: 5,230 ≠ 5,137 distinct pin10 in BOTH stage8 and n4. Only one of {5,230 rows, pin10-unique} can hold. A pin10-keyed master either repeats 49 PINs (dual-counting every per-PIN overlay and the downstream campaign join) or ships 5,137 rows (failing its own count clause). No two engineers produce the same table. REQUIRE: redefine grain (recommend pin10-grain 5,137 canonical + explicit multi-polygon roll-up rule + aggregate-99xx exclusion list named), re-pin counts, and state which count MVR checks.

**[BLOCKING] B-J2 — No class→band mapping published; named classes carry no in-file semantics.**
Charge mandates bands "derived by R6-class rules" and the panel mandate lists classes 211/206/212/295/299/315/391/EX — but the charge body contains zero mapping rows from any class to any of the 8 bands (single family / duplex / three-flat / 4-6 / 7-12 / 13-30 / 31-50 / 51+). 50 distinct r6 values on disk; 44 unnamed anywhere. A builder with only the charge cannot assign 211 vs 206 vs 278 vs 210 vs 295 deterministically. REQUIRE: publish the full class→band table (all 50 values + blank + EX, with UNKNOWN where genuinely ambiguous) as a charge appendix; MVR checks against it.

**[BLOCKING] B-J3 — No precedence rule for the three band signals.**
Charge: bands "derived by R6-class rules × unit_count × footprint stories/area". Measured collision surface: inside 299, class says "residential condominium/multi-flat generic" while unit_count says the band (values 2–225+); everywhere else count is 0.0 and class is the only signal. Charge never states which signal wins, nor the footprint-inference minimum (how many stories-bearing footprints per PIN? area threshold? vintage handling?). REQUIRE: ordered precedence (recommend: numeric unit_count → band where present and >0; else class table; else footprint rule with stated minimums; else UNKNOWN) plus an explicit collision-worked example (e.g. 299 + unit_count 15). Without it the 200-parcel MVR re-derivation has nothing to agree/disagree with.

**[BLOCKING] B-J4 — Violations overlay join method unspecified (the derivation IS the join).**
"Overlays joined by pin10 … per-PIN aggregation reconciles to the source row count." e15 has no pin10 column (verified). PIN resolution from address+lat/lon is therefore the entire derivation, and the charge specifies none of: address normalisation rules, exact-vs-fuzzy threshold, tie-break for multi-PIN addresses (condo stacks), spatial fallback for the 3 null-lon/lat rows and non-matching addresses, unmatchable-row GAP accounting, or the reconciliation grain (rows in → PINs out cannot "reconcile" 1:1; require in/out/orphan counts). REQUIRE: publish the resolution pipeline with tie-breaks + orphan GAP table shape; MVR checks join rate + orphan count, not row equality.

**[BLOCKING] B-J5 — CRS acceptance is air, not a check.**
Neither geojson embeds CRS; charge never states output CRS, reprojection step, or a numeric drift check ("no CRS drift" in MVR is unmeasurable as written). REQUIRE: pin output CRS (recommend EPSG:6454 per N4 discipline for metric work + WGS84 for render, or one canonical), require CRS-declaration + sample area_m2 recomputation tolerance in MVR.

**[BLOCKING] B-J6 — Street-segment frontage join + S1/S2 identity underspecified.**
"(e) nearest-street distance + street name per frontage where derivable" — no distance metric CRS, no search radius, no multi-frontage/corner-lot rule, no "underivable" GAP condition. S1/S2 sources are portal names ("Transportation/Street Centerlines or equivalent active dataset"), not dataset IDs — MCA cannot prove "only approved source" and MVR cannot falsify "unapproved fetch". REQUIRE: dataset-ID-or-registry rule (record id + snapshot sha + bbox verbatim already demanded — add: ID must be recorded from the live registry at capture, fallback S1→S2 reason logged), plus frontage rule with radius + tie-break + GAP condition.

**[BLOCKING] B-J7 — School-parcel and business-parcel limbs lack executable keys.**
(c) "class 781/782 or institution-matched": zero 781/782 rows on disk → class limb dead; "institution-matched" names no key (PIN? address? name-proximity? distance?). (b) "3xx classes + chamber/business institution proximity": "proximity" has no distance, no buffer CRS, no chamber-membership table join key. REQUIRE: state both match keys + thresholds, or demote each limb to declared GAP with a named capture decision.

**[ADVISORY] A-J1 — e15 count off-by-one (8,714 claimed, 8,713 measured).**
Re-pin to 8,713 or the MVR "reconciles to source row count" clause false-fails on day one.

**[ADVISORY] A-J2 — parceltype dictionary provenance void.**
Defect-ledger 4 promises the 1/2/3/5/6 table "from the N4 close doc" — the N4 close contains no such table (verified by filename/content search: parceltype appears only in query-string/provenance context). REQUIRE: write the dictionary from Cook County convention by measurement, cite the convention, never the N4 close.

**[ADVISORY] A-J3 — unit_count zero-vs-blank semantics + value_per_m2 edge cases unstated.**
'0.0' (4,029) vs '' (157) both mean "no signal" but are different grains of missingness (blank = NO-R5 join gap). Charge should state: both → class/footprint path, and state value_per_m2 for zero-lot/blank-assessed rows (NULL vs 0 vs GAP).

**[ADVISORY] A-J4 — MVR sample + map product underspecified.**
"200-parcel stratified sample": strata undefined (recommend: stratify by band_source × r6 family × precinct density, with seed). "Print resolution / one PNG per overlay + one combined plate": DPI, plate list (how many overlays = how many PNGs?), CRS of render, and renderer determinism (matplotlib version pin via miniconda) unstated. Map acceptance "all four base layers + three overlays rendered" should enumerate the plate files by name.

**[ADVISORY] A-J5 — r6_class vs property_class authority unstated.**
stage8 carries both; at least the blank/NO-R5 rows diverge (property_class='NO-R5' with r6_class=''). Name the authoritative field for the class limb.

M1 VERDICT: NOT-DISPATCHABLE-AS-WRITTEN. Seven blocking gaps (B-J1…B-J7); each is a same-table-divergence or unfalsifiable-acceptance defect, not polish.

### M2 — TOKEN & COST EFFICIENCY

Scope facts: n4 2.9 MB + b1 5.4 MB + e15 4.0 MB + stage8 0.4 MB — all comfortably in-memory; no streaming framework needed, only a no-re-read discipline (read once, reuse frames). The charge's "streaming rules" language is harmless but misaimed: the cost risks are (a) the e15→PIN resolution cartesian (8,713 × address universe) if done naively per-row, (b) the street frontage nearest-neighbour without an index, (c) the render loop (5,230 polygons × 4+ plates at print DPI).

- M2-1 [ADVISORY, mechanical]: require single-pass aggregation (groupby, no per-row LLM/tool calls — unit_count resolution is a table join, never row reasoning), spatial index for (e) frontage (ries/sindex; cap radius; log index build), render at fixed DPI with polygon simplification tolerance stated. Each is a mechanical form with a named quality protection (determinism + cap MSD 120).
- M2-2 [BLOCKING-as-written, enforceability]: the NO-FETCH boundary "S1 first, S2 fallback … records which was used and why" is unenforceable because S1/S2 are portal names, not dataset IDs. As written any street-shape file can be claimed "equivalent active dataset". REQUIRE dataset-ID + snapshot-sha + license + bbox-verbatim capture receipt (the charge already demands most of this — add the ID-from-registry step and a pre-registered allowlist of ≤2 IDs). Then the boundary is checkable by MVR from the receipt alone.
- M2-3 [ADVISORY]: cap calibration MSD 120 / MCA 60 / MVR 80 / MNJ 60 is reasonable given file sizes, PROVIDED B-J4's resolution rule is deterministic code (fuzzy matching without a stated threshold could blow MVR's cap; recommend capping MVR re-derivation at the 200-parcel sample + join-rate audit, not full re-resolution).
- M2-4 [ADVISORY]: batched measurement (one streaming census pass per source, counts + null-rates + distincts, exactly as this seat ran) should be the charge's mandated MSD step 0 — it caught the 80% null-signal and the off-by-one in minutes.

M2 VERDICT: efficient in principle; boundary enforceability needs the dataset-ID fix (fold into B-J6), else the single largest cost risk (an unbounded streets re-capture debate) is uncapped.

### M3 — IMPROVEMENTS (concrete amendments; Sx-Ay convention; blocking vs advisory labeled)

| ID | Severity | Amendment (patch-ready instruction) | Falsifier if ignored |
|---|---|---|---|
| S1-A1 | BLOCKING | Redefine master grain: pin10-grain canonical (5,137 rows), multi-polygon roll-up rule, aggregate-99xx exclusion list, precinct assignment rule (rep-point, straddler tie-break). Acceptance: row count = 5,137, pin10 unique, orphan table empty. | Two builds differ on 49 PINs |
| S1-A2 | BLOCKING | Publish full r6→band table (50 values + blank + EX) mapping to the 8 bands / UNKNOWN. | MVR sample has no oracle |
| S1-A3 | BLOCKING | Ordered band precedence: numeric unit_count > class table > footprint rule (with minimum-signal thresholds) > UNKNOWN; worked 299-example; name authoritative class field. | Same parcel, two bands |
| S1-A4 | BLOCKING | e15→PIN resolution pipeline: normalisation, threshold, tie-breaks, spatial fallback, orphan GAP table (in/out/orphan counts reconcile, not row equality). | Overlay unreproducible |
| S1-A5 | BLOCKING | Output CRS pin + MVR drift check (sample area recompute tolerance). | Silent metric corruption |
| S1-A6 | BLOCKING | Streets: registry dataset IDs (≤2) + snapshot receipt; frontage rule (radius, metric, corner-lot tie-break, GAP condition). | Unapproved-fetch unfalsifiable |
| S1-A7 | BLOCKING | School/business limbs: executable keys + thresholds, or demote to GAP with capture decision. | Phantom overlay limbs |
| S2-A1 | ADVISORY | Re-pin e15 8,713; parceltype dictionary from convention (not N4 close); zero/blank + value_per_m2 edge rules; authoritative class field. | False-fail acceptance |
| S2-A2 | ADVISORY | MVR sample strata + seed; plate file list + DPI + renderer pin. | Uncheckable verifier |
| S2-A3 | ADVISORY | MSD step-0 batched census pass; single-pass joins; spatial index for frontage; render simplification tolerance. | Cap overrun risk |

M3 overall: 7 blocking + 3 advisory amendment groups. All are charge-text patches (no re-capture, no new data) — estimated small relative to build caps.

OVERALL SECTION-1 VERDICT: **NOT-DISPATCHABLE-AS-WRITTEN** — dispatch after S1-A1…S1-A7 applied, charge re-pinned, then principal order. No new fetches required for the patch set.

---

## SECTION 2 — META-VERDICT vs TA4 / TE4 (written ONLY after Section 1 complete)

Timing/procedure record: Section 1 above (all measurements, B-J1…B-J7, M2, S1-A1…S2-A3) was completed from disk before any TA4/TE4 read. At Section-2 start (this section), reviews/ contained verdict-TA4.md only; verdict-TE4.md was ABSENT (directory listing confirmed). I read TA4's verdict at this point for comparison. TE4 comparison is therefore recorded as NOT-AVAILABLE — a panel-fold gap, not a finding.

TA4 agreement (from TA4's Gate A, §R, S1–S2 as read): TA4's Gate-A pin verification (both shas MATCH) concurs with this seat's Gate A. TA4's re-measurement table concurs materially with mine on every checkable cell: n4 5,230 / b1 6,917 / stage8 5,230 rows +12 cols / e15 8,713-vs-8,714 off-by-one / address dir 18,187 rows / corridor deed subsets / institutions existence. TA4's F1 (pin10 non-unique 5,137; Acceptance self-contradiction) = my B-J1/F-J1: CONCUR. TA4's F2 (r6/unit_count near-orthogonal; zero-signal majority) = my F-J2/B-J3: CONCUR. TA4's F3 (e15 no pin10; 53% exact-match; 539 post-2020) = my F-J3/B-J4: CONCUR (my seat did not re-run the 53% match rate; TA4's figure accepted as measured, method noted). TA4's F4 (no CRS member) = my F-J4/B-J5: CONCUR. TA4's F5 (b1 vintage/stories/year_built sparsity) = my F-J5: CONCUR. TA4's F6 (no 781/782; institutions unkeyed) = my F-J6/B-J7: CONCUR. TA4's F7 (assessed sparsity) = my F-J7: CONCUR. TA4 S1-2/S1-3/S1-4 blocking set maps 1:1 onto my B-J1/B-J2/B-J3 (+UNKNOWN operationalisation): CONCUR, no downgrade. TA4 S2-1 (violations join) = my B-J4: CONCUR as BLOCKING.

TA4 dissents / deltas (this seat's independent judgment, no deference): (a) Severity of the off-by-one: TA4(S1-1) ADVISORY — CONCUR (matches my A-J1). (b) parceltype-dictionary provenance: TA4(S1-5) ADVISORY — CONCUR (matches my A-J2; both seats independently found the N4 close carries no table). (c) Where TA4 proposes a draft mapping table inside the verdict, this seat withholds adoption of any specific table content at verdict stage — the TABLE must live in the charge appendix (charge-text fix), not in a review file; reviews supply the requirement + falsifier, the orchestrator patches the charge. Procedural, not substantive, dissent. (d) Overall disposition: TA4 (as read in its header/sectionsplications) lands at SOUND-WITH-AMENDMENTS direction; this seat lands one notch firmer at NOT-DISPATCHABLE-AS-WRITTEN pending the 7 blocking patches — a labeling delta only, same patch set, same gate (no dispatch before re-pin). Meta-verdict: SUBSTANTIVE CONCURRENCE with TA4; no blocking item in either pass is contradicted by the other.

TE4: NO VERDICT ON FILE at TJ4 close — meta-comparison NOT PERFORMED. Fold must carry this as a panel-completeness gap: either TE4 closes (with its mandated metadata-only checks) before fold, or the fold records TA4+T‌J4 two-body concurrence with TE4 outstanding. This seat does not substitute TE4's engineer re-measurement.

Fold guidance: blocking union = S1-A1…S1-A7 above (≈ TA4 S1-2/S1-3/S1-4/S2-1/core set by TA4's header account). All blocking items are charge-text patches; no re-capture. Re-pin + principal ratification before fabric dispatch. TE4 close still required for a three-body fold.

---

## METERING + CLOSE

- Lane/billing (verbatim, per brief): opencode lane via OpenRouter, model meta/muse-spark-1.3-contributor (live-resolved). Not commandcode/GOAT, not Nous, not Xiaomi local CLI.
- Metering (measured from opencode DB, not estimated): session `SEAT-TJ4-or` (id ses_ddab8ecb0ffet1Ihfj8FAWkww2, this lane/model), usage.costUsd = 0.027288028 at close snapshot; tokens_input 230,412 / tokens_output 10,440 / reasoning 8,233 / cache_read 256,114 (session row read at close-authoring time via sqlite3 on ~/.local/share/opencode/opencode.db). Cap 80: PASS (well under).
- Ledger: row appended to ledger.md by this seat (SEAT-TJ4-or … | verdict-TJ4 close).
- Deliverable: map-fabric/reviews/verdict-TJ4.md — this file.

DONE-TJ4
