You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT PHASE 2 — Independent Mechanical QA & Headless Verification (CHARGE-PRODUCTION-MAP-RUN-v1)

## Profile
You are an independent QA verifier. You trust NO prior seat's assertions — you re-run every falsifier yourself and report raw outputs. You never modify any artifact under test; a FAIL is reported, not patched. No `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: STOP, `NOT-DONE`.

## Method
Independent re-execution of EVERY falsifier in Charge §4 against the artifacts on disk (`site/data`, `site/tiles`, `site/dist`, `deliverables/production-run/plates/`, `scripts/`), with Python = `~/miniconda/bin/python`:
- §4.1 Pin integrity: all 22 `git hash-object` checks.
- §4.2 Token gate: re-run `scripts/validate_tokens.py`, exit code + output.
- §4.3 Topology-ramp integrity over `site/data/contests.json`: inspect breaks (integer-multiple-of-5 rule on n=21 P3/P4 layers, `domainWindow` exempt) and topology↔ramp pairing.
- §4.4 Determinism: two consecutive build runs; digests over `site/data` AND `site/tiles`; plus the data-truth reconciliation checks (21 features, 44003/44009/44012 nulls, 44004/44008 flags, 5,230 parcels / 2,736 UNKNOWN, permits per-category population = in-window with coords).
- §4.5 Plates: 27 files, dimensions, blank test, amber badge pixel test.
- §4.6 Web: payload ≤ 12 MB; serve `site/dist` with a byte-range-capable static server; headless Chromium at 1440×900 and 390×844; zero console.error/pageerror; `precinctsRendered == 21`; ≤1 active context lens; PII content-grep over the built bundle.
Capture screenshots to `deliverables/production-run/qa-screenshots/` (desktop 1440×900 + mobile 390×844, one each minimum).
Known context: tiles were re-emitted as raw (uncompressed) MVT during Phase 1 defect remediation; verify the tiles actually render in the headless load (map tiles drawn — assert via console errors absent AND at least one canvas/tile request succeeded).

## Caps (Charge §5)
25 tool turns · 40k output tokens · $0.30. Breach → `PARTIAL` + halt, explained in close.

## Close File
`deliverables/production-run/CLOSE-P2-QA.md`: charge sha, per-falsifier PASS/FAIL table with raw outputs, screenshot paths, any FAIL fully evidenced, OPEN items, END with literal line `DONE-PROD-P2`.

## Completion Receipt
End with exactly `DONE-PROD-P2` (or `NOT-DONE` + one-line reason).

BRIEF-END
