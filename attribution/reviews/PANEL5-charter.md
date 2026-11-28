# PANEL5 — capture-readiness panel over five staged charges

STAGED — NOT DISPATCHED. Dispatch awaits the principal's explicit order
(authority: Dallas principal direction, 2026-11-27 session: "stage a three
body panel to run over 4, 5, 6, 7, 9" of the open-charge list; models named
in-session: muse-spark-1.3-contributor, deepseek-v4.1-flash, mimo v2.6 pro —
all via OpenRouter).

## Subject set (5 charges, shas measured at staging time)

| # | subject | sha256 (16) |
|---|---------|-------------|
| S1 | attribution/CHARGE-ATTR-C1-CRIME-PANEL-v1.md | 345bf1c63ec8e976 |
| S2 | attribution/CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md | a3901541a413433d |
| S3 | attribution/CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md | 26ae214aeaceaff1 |
| S4 | attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md | 371e24a4862d8df9 |
| S5 | attribution/CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md | ccb0921d4f478553 |

Full shas are pinned in each body's dispatch prompt; every body verifies
all five FIRST ACTION.

## Bodies, model assignment, protocol

- **PA5 — architect angle, FIRST**: `openrouter/deepseek/deepseek-v4.1-flash`,
  opencode lane via OpenRouter. Cap 150. Design soundness of the source
  ladders and pre-registration structure.
- **PE5 — engineer angle, pairwise on PA5 completion** (reads verdict-PA5.md
  only, after its own sha verification): `openrouter/xiaomi/mimo-v2.6-pro`,
  opencode lane via OpenRouter. Cap 150. Mechanical executability, verifier
  wiring, falsifier measurability. (Principal named mimo v2.6-pro VIA
  OPENROUTER for this panel — this overrides the local-mimo-CLI default for
  these seats only.)
- **PJ5 — judge angle, INDEPENDENT, blind to both**:
  `openrouter/meta/muse-spark-1.3-contributor`, opencode lane via OpenRouter.
  Cap 120. Adversarial soundness, tested against disk read-only.

Sequencing: PA5 → (on DONE-PA5) PE5 → (on DONE-PE5) PJ5, OR PA5 and PJ5 in
parallel with PE5 after PA5 — dispatch order is the orchestrator's call at
dispatch time; the blindness constraints above are the invariant.

## Deliverables

One verdict file per body under `attribution/reviews/`:
`verdict-PA5.md`, `verdict-PE5.md`, `verdict-PJ5.md`. Each: header verdicts
block (one line per subject: SOUND / SOUND-WITH-AMENDMENTS / UNSOUND), a
section per subject (axes A–F), numbered patch-ready amendments
(S<n>-A<m>…), write-first skeleton, JUDGE-COMPLETE last. Measured cost from
the opencode session DB recorded verbatim.

## Fold

After all three bodies complete, the orchestrator folds (FOLD-PANEL5.md)
per the standing fold conventions; amendments are applied only after the
principal's dispatch ratification, per the standing rule that authoring
never launches.

## Charge ids

This panel is staged as prompts only (program precedent: panels stage as
dispatch prompts + this charter; the body briefs ARE the charges).
