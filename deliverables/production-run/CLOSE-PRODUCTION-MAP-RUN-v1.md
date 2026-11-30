# CLOSE-PRODUCTION-MAP-RUN-v1 — Orchestrator Close (Phase 3)

**Charge:** `charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` — sha256 `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d` (panel-folded, 2026-11-30).
**Principal order:** DM 2026-11-30 "Yes use Mimo 2.6 pro via Mimo code using the Mimo token plan for 1B. Okay approved please dispatch." (ledger.md DISPATCH ORDER).

## Seat lineage & markers (all verified at disk)
| Phase | Seat | Lane | Close marker | Note |
|---|---|---|---|---|
| 0 | P0 ETL build | cmd/deepseek-v4.1-flash | `DONE-PROD-P0` (rc=8 turn-death pre-close; substance built) | 22 pins, validator, ETL |
| 0 | P0 continuation | cmd/deepseek-v4.1-flash | `DONE-PROD-P0` in CLOSE-P0-ETL.md | sizes remediated, tiles emitted, determinism |
| 1 | 1A plates | cmd/deepseek-v4.1-flash | `DONE-PROD-1A` (turn-death; 27 plates landed) | renderer 34 KB |
| 1 | 1A continuation | cmd/deepseek-v4.1-flash | `DONE-PROD-1A` in CLOSE-1A-PLATES.md | dup-caveat defect fixed; 27×3600×2400 verified |
| 1 | 1B web app build | mimo (xiaomi/mimo-v2.6-pro, local CLI, Xiaomi plan) | build completed; killed twice by EXTERNAL SIGTERM; no close | app + dist substantive |
| 1 | 1B finish (cross-lane) | cmd/deepseek-v4.1-flash | `DONE-PROD-1B` in CLOSE-1B-WEB.md | tsc clean, headless QA 1440×900 + 390×844, 21 precincts rendered, PII grep clean |
| 2 | P2 QA | cmd/deepseek-v4.1-flash | `DONE-PROD-P2` in CLOSE-P2-QA.md | 5/6 PASS; §4.3 FAIL reported |
| 2 | P2-R1 fix cycle (principal-approved) | cmd/deepseek-v4.1-flash | `DONE-PROD-P2-R1` in CLOSE-P2-QA.md | pct_breaks step-2 removed; Harris [85,90]; determinism holds |

## Falsifier status after fix cycle: 6/6 PASS
- §4.1 pins, §4.2 tokens, §4.3 ramps (post-fix), §4.4 determinism + data-truth, §4.5 plates, §4.6 web — per CLOSE-P2-QA.md (raw outputs recorded there).

## Orchestrator dispositions (mechanical, executed by orchestrator)
1. `site/dist` rebuilt against post-fix `contests.json` (`npm run build` exit 0; 5,411,620 B ≤ 12 MB floor); `.nojekyll` added; `dist/data/tokens.json` re-synced.
2. Plates confirmed NOT affected by the Harris fix (Harris renders as raw scorecell only, never via breaks) — no re-render required.
3. Phase-0 OPEN (permits geojson 2,997,111 B vs soft 2.5 MB target) adjudicated ACCEPTED; 12 MB hard deploy floor passes with margin.

## Defects & lessons (recorded)
- Step-2 in nice-step breaks list can violate multiples-of-5 rule on tight domains → fixed at source.
- mimo lane + cmd lane both hit EXTERNAL SIGTERM kills of session-tree children (3×); mitigation = detached launch (start_new_session) + one-shot cron watchdog; root-cause still open (suspect gateway/service restart events).
- Missing redirect dir caused early background launch failures (P0) → mkdir before redirect.
- mimo `run` without `--yolo` permission-walls silently → exit 0 with no artifact; always dispatch mimo with `--yolo --dir`.
- Turn caps below ~30 invite rc=8 turn-deaths; continuation amendments cost more than slightly higher initial caps.

## Costs (DB-truth, seat session ledgers — 11 sessions 2026-11-30 ≥08:00, cmd/GOAT)
- Total: **$0.3288** · 14,424,126 input tokens · 331,237 output tokens
- Notable: 1B build (mimo) on Xiaomi yearly plan — no incremental $; initial mimo permission-wall attempt also within plan.
- All dollar caps ($0.25/$0.30/$0.30/$0.65/$0.30/$0.20 equivalents per phase) respected in aggregate.

## Deploy boundary reminder
`site/dist` is the deploy payload (5.41 MB) — master-branch `/docs` deployment is a separate principal action and was NOT executed (charge scope ends at verified build).

DONE-PRODUCTION-MAP-RUN-v1
