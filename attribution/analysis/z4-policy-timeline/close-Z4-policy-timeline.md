# Close — Seat Z4 (policy timeline assembly + classification)
Status: IN PROGRESS — skeleton written first; sections appended as completed; completion marker appended LAST.
Charge: CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1 (full sha256 896e30c63889b4700e6c41ab995cada988a3291b87335ea7cbf39fe95a33f935; sha16 pin 896e30c63889b470 verified FIRST ACTION, match).

## Verification (measured FIRST ACTION, before any analysis write)
- Charge sha256 896e30c63889b4700e6c41ab995cada988a3291b87335ea7cbf39fe95a33f935; sha16 896e30c63889b470 = pin (match).
- PINS charge CHARGE-ATTR-T13R-PINPLACEMENT-v1 sha256 ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74 = pin (match); PINS 1-7 in force.
- Four frozen inputs re-measured with sha256sum at gate (FIRST ACTION) and again at close-authoring time; no pinned sha stated for them in the charge (declared "re-measured at gate"), so these are gate measurements, not pin comparisons. Z3 index authoring sha16 463fec4830ac21e0 re-produced exactly.
- NO-FETCH LAW: zero network requests this leg; no web_fetch/web_search/curl/HTTP tool event; no PROBE-FETCH. Prohibited corridor cross-reference not performed.
- Parent artifacts byte-unchanged: all four frozen inputs re-hash identical at gate and close (0 drift).

## Frozen-input sha ledger (gate re-measurement; close re-measurement identical)
| # | artifact | sha256 (measured) | note |
|---|---|---|---|
| 1 | attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv | 463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be | 10,898 data rows; sha16 463fec4830ac21e0 = Z3 authoring value |
| 2 | attribution/captures/z3-elms-timeline-v1/z3-diff-census.md | 82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321 | 49 lines |
| 3 | attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md | ec77d79b0adfd1edec9694e4c01b6fba26e7ad9a1e7497f51d88ff8e405d81ab | declared conventions source |
| 4 | attribution/memos/MEMO-T13M-demolition-readout.md | a30a7646e6987ac4e239c416b2823384d703c8abfc23f296c1cb0a22fdf03bcf | demolition-band context source |

## Deliverables (under attribution/analysis/z4-policy-timeline/)
| file | rows | sha256 | role |
|---|---|---|---|
| z4-matter-key-assignment.csv | 5,827 data | dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda | one row per MATTER-KEY; the classification census basis |
| z4-classification-census.csv | 6 data | caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2 | 2 x 3 fully populated census with filter/refil columns |
| z4-zoning-series.csv | 56 data | d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7 | per (tenure, year, zoning, status) matter counts |
| z4-policy-readout.md | 1 | 5a392c0d195cfca693875060e2c93335aa226889af5d044c1e1b5206b1423b3b | timeline readout; context bands; gap declarations |
| build_z4.py | 1 | 93773b3314bda840a52767717963912bc9884a6e52ee31edf3e273c89c7f6993 | deterministic builder source (re-run byte-identical) |
| close-Z4-policy-timeline.md | 1 | see wave-manifest (measured after marker append) | this close |

## Method and declared conventions
- Survivor rule: MATTER-KEY = legacyRecordNumber when non-empty else recordNumber. A row marked REFIL-OF names the survivor record; the marked row is superseded and reported separately (9 such rows in 7 re-filing groups). Classifications are taken from the survivor row; all 7 survivor groups are internally consistent (0 disagreements on anchor/status/zoning/fileYear).
- Tenure: TUNNEY-2003-2023 / LAWSON-2023-2026 by the pinned officeholder on the index row (sponsor_name). Filing rows are a subset of sponsor-membership rows.
- Status classes: ENACTED = FA present AND status 90-Final; PENDING = FA null (EMPTY:FA-NULL-LIST-SIDE) AND non-final status; OTHER = FA/status disagreement (94 MK FA-null+90-Final, 1 MK FA-present+non-final).
- Year basis: ENACTED year = finalActionDate year (FINAL-ACTION); PENDING/OTHER year = filing year (FILING), explicit year_basis column; introductionDate is never used as an anchor.
- ZONING-RELATED: Z3 declared precedence re-applied — structured matterCategory '| Title 17' first, title patterns second; structured and title-only counts reported separately with visible delta.
- Determinism: fixed sort order, fixed headers, LF line endings; no random or time-dependent fields. Derived CSVs re-built byte-identical.

## Acceptance falsifiers (each checked)
- [x] Series conservation: 5,827 index MATTER-KEY = 5,827 assignment rows = 5,827 distinct; every MATTER-KEY appears exactly once; census sum = series sum = 5,827; all 2 x 3 cells populated (23/8/2/5621/80/93). FALSIFIER absent: 0 silent matter, 0 matter in two cells.
- [x] Classifier reproduction: structured 19 route / 12 MK any-row / 11 MK survivor; title-only 35 route / 22 MK; total 54 route / 34 MK any-row / 33 survivor. Counts match Z3 declared precedence re-applied; structured and title-only reported separately, delta visible. The 12th structured MK (O2023-2075) is a REFIL-OF superseded row reported separately. Unclassified 10,844 route occurrences visible.
- [x] Anchor discipline: 0 ENACTED rows with FA null; 0 PENDING rows with FA present; 0 ENACTED rows whose year differs from FA year; 6 of 23 zoning ENACTEDMK shift filing-year→FA-year and are anchored on FA; CL2011-2359 source anomaly (FA 2005 before intro 2011) carried verbatim, not substituted. PENDING rows excluded from enacted series and counted separately.
- [x] Determinism: three derived CSVs re-built byte-identical in a second pass; sha before == sha after (0 drift); record in Deliverables table.
- [x] Zero network fetches: 0 fetch events; no probe; corridor join not attempted.
- NON-GOALS honored: no upzone/downzone direction mining; no corridor cross-reference; no narrative memo; no causal zoning→demolition language (T13M bands context rows only); R-B3 facts only.

## Metering (lane/billing)
- Lane/billing observed from this session's own metadata (NOT transcribed boilerplate): opencode CLI lane → OpenRouter provider; model tencent/hy4-flash (exact session model ID openrouter/tencent/hy4-flash); flash tier. Session ses_de0a84f88ffexk8Hz4BztU0m9m, self-identified in the session DB by this leg's brief and "seat Z4" reasoning. NOT cmd/Command Code, NOT Nous, NOT Xiaomi.
- Cost: `usage.costUsd` measured from the opencode session DB (self-visible), session ses_de0a84f88ffexk8Hz4BztU0m9m: $0.012048859 at close-authoring time (tokens_in 81,410 / tokens_out 16,696 / reasoning 24,833 / cache_read 2,243,123). No estimate fabricated (TOKEN-COST-PINS pin 6). Not EMPTY — the metering surface is self-visible here.
- Checkpoint metering: T1 turns=16/60 proj=22 (post-verification); T1 turns=31/60 proj=40 (post-build, determinism PASS); T1 turns=44/60 proj=50 (close-authoring). Cap 60 not approached. Write-first skeleton, batched shells, index-first reads, no re-reads of unchanged files.

## Completion marker
DONE-Z4
