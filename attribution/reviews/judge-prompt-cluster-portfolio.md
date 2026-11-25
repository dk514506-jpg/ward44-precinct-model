You are an independent pre-dispatch judge for an ANALYSIS charge over frozen
captures. Review attribution/analysis/CHARGE-ATTR-CLUSTER-PORTFOLIO-v1.md
(sha256 6b2634b1721d6fe9e5ae6f8d6081f845e4486d0687fe4235b43f8b061932fabe)
under five fixed lenses. DO NOT launch anything. Disk-only verification; NO
network; max 5 spot-verifies. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-cluster-portfolio.md (create first).

MANDATORY DATA-ACCESS TABLE check: every input path verified at disk for
existence, claimed row counts, and presence of the exact columns each goal
needs. The charge dies on missing keys and absent columns, not prose.

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- e1-mailing-address-supplement.csv: 457,565 rows, distinct pin10 = 5,133 (gated twice: seat + orchestrator gate), sha e1269fca…; header = 11 columns incl pin10, year, mail_address_full, mail_address_city_name, mail_address_zipcode_1, owner_address_full.
- owner_year.csv: 407,797 data rows (wc-measured), sha ba217009…, columns incl pin10, year, owner_name, owner_name_status.
- appeal_reductions.csv: 405,582 data rows, sha 525c5ef3…, columns incl pin10, year, stage, reduction_dollars, reduction_events. Author verified: ZERO pin10-years carry >1 CERTIFIED row (full-table count).
- artifact-register.csv: 7 R0 rows, sha f355e8b9… (gated PASS b91fedc).
- owner_year BLANK status rows carry no owner (status semantics from the gated behavior stage).
- R6 street-address owner pattern: the '624 W SURF LLC'-style address-derived false-positive class is in the skill record (electoral-ward-modeling).
- Precedent: CHARGE-ATTR-TOP20-REDUCTIONS-v2 ran CAPTURE-CLEAN-equivalent gate with the same deterministic re-run requirement (attribution/analysis/top20-reductions-v2/close-top20-reductions-v2.md).

LENSES:
L1 EXECUTABILITY — cap 35 plausible for ~800k input rows on the flash tier with chunked/stream processing? Any ambiguity in R1's "latest-year row" (ties within a year?) or R2's class definitions?
L2 ACCEPTANCE INTEGRITY — is the class census (sum to 5,133) and the reduction reconciliation (delta 0 vs CERTIFIED sum minus 7 artifact rows) mechanically checkable from deliverables alone? Is "deterministic re-run byte-identical" well-defined?
L3 ATTRIBUTION/DATA SAFETY — all four input shas pinned and verified; any unpinned claim (e.g. 'one CERTIFIED row per pin10-year' — author verified, charge claims it as a STOP condition)?
L4 BOUNDARY — R7 no-interpretation wall: clustering by exact address, owner strings reported not resolved, no beneficial-owner inference. Airtight? A0 baseline present?
L5 COORDINATION — single compute seat, GOAT cmd lane, session persisted, cd bound, non-`---` first byte; outputs in their own directory; no collision with live artifacts.

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY.
