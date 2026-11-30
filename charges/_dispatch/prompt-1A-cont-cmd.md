You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT 1A CONTINUATION (micro-resume) — Verification & Close

## Profile
You resume a predecessor renderer seat that died on its turn budget AFTER emitting all artifacts. Do not re-render unless a verification leg below FAILS. No `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: STOP and report `NOT-DONE`.

## State on disk (verify, don't rebuild)
- `scripts/render_plates_d2.py` (34 KB) — the predecessor's last log line said it was about to "check the runoff plate and fix the duplicated turnout caveat". INSPECT for that duplication: the P3 turnout ward plate's caveat/dedup logic.
- All 27 plates exist under `deliverables/production-run/plates/` (`ward/` 6, `precincts/` 21).

## Your scope
1. Re-run the renderer ONLY if you find the duplication defect or a verification failure; otherwise leave the 27 PNGs untouched. Record which you did.
2. Run Charge §4 falsifier 5 mechanically with `~/miniconda/bin/python` + PIL and record RAW output:
   - exactly 27 files, every `(3600, 2400)`;
   - blank check: no image ≥99% single color;
   - badge check on 2026 ward plates: ≥200 px `#fef3c7` + ≥50 px `#9a5b13` in the top band region;
   - `grep -c '#[0-9a-f]\{6\}' scripts/render_plates_d2.py` — report any hardcoded data hexes (badge-test constants excepted).
3. Write `deliverables/production-run/CLOSE-1A-PLATES.md`: charge sha, lineage note (predecessor turn-death + log path), verification raw outputs, plates table, defect-fix note (or none-found), OPEN items, and END with literal line `DONE-PROD-1A`.

## Caps
40 tool turns · 20k output tokens · $0.20. Breach → `PARTIAL` + halt in close.

## Completion Receipt
End with exactly `DONE-PROD-1A` (or `NOT-DONE` + one-line reason).

BRIEF-END
