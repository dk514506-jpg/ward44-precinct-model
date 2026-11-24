# Judge verdict consolidation — new slice charges (historical + census), 2026-11-24
Judge: tencent/hy4-flash. Both NOT-CONFORMANT pre-amendment; every finding
machine-verified by the orchestrator (pin format probed live; variables.json
concepts read) and folded in. The judge's HTTP probes are recorded as
pre-computed inputs in the charges.

| # | Sev | Doc | Verification | Disposition |
|---|-----|-----|--------------|-------------|
| 1 | BLOCKER | HISTORICAL | CONFIRMED (pin = 18-char dashed, e.g. 17-09-301-010-1088; naive substring matches 0) | FIXED: replace()-form query written verbatim + STOP condition on rejected form |
| 2 | BLOCKER | HISTORICAL | CONFIRMED (count(*)=511,173; both skip clauses pass; gate would mandate unsliceable capture) | FIXED: STOP-if-unsliceable closes as SKIP-BY-MEASUREMENT; D1 rewritten |
| 3 | MAJOR | HISTORICAL | CONFIRMED (empty capture would pass A2 vacuously) | FIXED: non-empty capture falsifier (judge's live ward-slice test produced rows) + derivation-printed-before-subset rule |
| 4 | MAJOR | HISTORICAL | CONFIRMED (no host literal) | FIXED: host literal embedded |
| 5 | BLOCKER | CENSUS | CONFIRMED (DHC H3 = OCCUPANCY STATUS; tenure = H4) | FIXED: H4 family (H4_001N/002N/003N/004N) with labels; H3 never-tenure rule |
| 6 | MAJOR | CENSUS | CONFIRMED (2010 H004001=Total, H004002=owned w/ mortgage, H004003=owned free clear, H004004=renter) | FIXED: four variables, correct labels |
| 7 | MAJOR | CENSUS | CONFIRMED (unset key => blocked close cannot pass A1) | FIXED: BLOCKED-KEY-UNAVAILABLE close = valid outcome; A1 NOT-APPLICABLE-BLOCKED; CSV-after-blocked-close = falsifier |
| 8 | MINOR | BOTH | CONFIRMED (asymmetric outbound boundary) | FIXED: census A5 gains outbound falsifier |
| 9 | MINOR | HISTORICAL | CONFIRMED (53 BGs not 51; non-blocking) | Noted; the "different number" disclaimer already covers it |
| POI 2 | — | CENSUS | — | FIXED: call form for=tract:*&in=state:17+county:031 embedded |
| POI 3-5 | — | BOTH | — | FIXED (format verification wording, derivation print, vacuous-grep rule) |
