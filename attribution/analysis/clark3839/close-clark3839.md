# CLOSE — Seat C3839 (capture + dossier)

Status: COMPLETE (skeleton written first; sections appended as completed; marker last)

Charge: `attribution/CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1.md`
Charge sha256: `55d3347b16936943e133163bf837e451ea340b33096294f15cb5b8d04b1fbf23` — pin `55d3347b16936943` verified first action (sha256sum).

Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Outputs

- `attribution/analysis/clark3839/dossier-clark3839.md` — DOSSIER-COMPLETE
- `attribution/analysis/clark3839/timeline-clark3839.md` — TIMELINE-COMPLETE (21 provenanced rows)
- `attribution/analysis/clark3839/permits-3839-n-clark.csv` — capture 1, 6 address-scoped permit rows
- `attribution/analysis/clark3839/isbe-d2-allperiods/` — capture 3, 15 out-of-window D-2 PDF+TXT pairs plus `allperiods-manifest.csv`
- `attribution/analysis/clark3839/donations-mangan-certified.csv` — 8 Mangan contribution rows with verbatim blocks and file/line refs
- `attribution/analysis/clark3839/source-manifest-clark3839.csv` — fetch date 2026-11-26, source URLs and sha256 for all parsed outputs
- `ledger.md` — appended C3839 row

Capture 2 (CRS deed chain) was gated and is cited, not re-fetched:
`attribution/analysis/targeted-clark/entity-resolution-clark.md` (§RESOLUTIONS, §MECHANISM-STATEMENTS, §LANE 3A, §ADDENDUM).

## Acceptance checklist

- [x] Timeline table: every date traceable to a fetched row (Socrata row id, ISBE D-2 file+line, or gated artifact section) in `timeline-clark3839.md`. No unprovenanced dates.
- [x] Donation record: committee 38699, all 17 D-2 periods (2022-08-26 → 2026-09-30), every Mangan variant + LLC strings + Northside Properties searched. 8 rows asserted, each with a filing row; two provisional misattributions corrected with the adjacent donor's verbatim block; no backfill.
- [x] Counts two-sourced: permits 6 rows = Socrata `count(1)` 6 (same `$where`); CRS 24 doc-detail files on disk = 24 stated in gated artifact; D-2 17 enumerated = 2 in-window + 15 fetched, 15/15 `%PDF-` verified.
- [x] Framing quotes the principal's fixed framing verbatim; no claim of wrongdoing introduced; outcome label only.
- [x] Determinism: parsed outputs derive from retained raw files; fetch date and source sha256 recorded in the manifests.

Key measured findings: outcome **DONATION-FOLLOWS-SERVICE**; certified total $4,500 across 8 Mangan rows; baseline **SINGLE-CASE**; the charge's "zero 3839 N Clark rows in e5 ward-44 capture" baseline is contradicted by disk (all six permit IDs present with `ward=44`).

## Metering / PINS reconciliation

`T1 turns=34/80 proj=34` — seat-observed assistant-turn count read from the persisted session ledger; no independent meter was available to this seat, and projection is linear at close. No cap breach; write-first held (skeleton existed before capture, sections appended, marker last).

1. METERING — checkpoint value above; `80` is the standing turn cap used by the prior capture seats for this wave (no different cap in the seat brief). No silent overrun, no scope expansion.
2. READ-ORDERING — `wave-manifest.csv`, `isbe-source-manifest.csv`, `e5-source-manifest.csv`, `isbe-filing-index.csv`, and gated artifact read before raw texts; `register.csv` never loaded; `register-index.csv` used for the 29-row MANGAN cross-check. No file re-read after its first read this run.
3. BATCHING — permit pull, count query, ISBE fetch loop, line-ref verification, and ledger inspection were each bundled into batched shell calls; no turn spent on a lone `wc`/`sha`.
4. WRITE-FIRST — close/dossier/timeline skeletons were on disk before capture; each was completed in place; this marker is appended last.
5. TIERING — seat ran on cmd/GOAT lane per brief; no advisory/judge pass requested; no router used.
6. COST ACCOUNTING — session persisted (no `--no-session`); measured `usage.costUsd` below.
7. CONTINUATION OVER RE-DISPATCH — no cap death occurred; no re-dispatch or re-submission of fetched data.

## Cost accounting

Measured from `~/.commandcode/projects/home-greenknight-ward44-model/efd17039-43cf-4258-96ed-05b9d362e780.jsonl`
(session id `efd17039-43cf-4258-96ed-05b9d362e780`, ledger sha16 `ba0160b41def9ecd`, snapshot at close-authoring time):

- `usage.costUsd` records: 34
- `usage.costUsd` sum: **$0.02948692**
- last recorded `usage.costUsd`: $0.000836119

No estimated cost is asserted. Model/tier per brief: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan.

## Completion marker

C3839-COMPLETE
