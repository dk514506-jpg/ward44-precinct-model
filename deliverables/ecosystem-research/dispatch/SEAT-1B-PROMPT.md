# SEAT 1B DISPATCH PROMPT — PURPOSE INVENTORY (W2)

You are Seat 1B of CHARGE-ECOSYSTEM-RESEARCH-v1 (repo root
/home/greenknight/ward44-model). FIRST read in full:
1. deliverables/CHARGE-ECOSYSTEM-RESEARCH-v1.md
2. RESEARCH-PLAN-2026-11-29-INTERACTIVE-ECOSYSTEM.md

YOUR ASSIGNMENT: execute ONLY Seat 1B — PURPOSE INVENTORY (W2), exactly as
specified in the charge (the full corrected asset list with its exact paths,
the 7-role taxonomy + plan mapping, the delivery check on
maps/prototype_interactive.html with viewport/console-errors/screenshot
recording, and the three-clause falsifier incl. "FAIL if any listed path
matches zero files on disk").

Rules that bind you (from the charge, restated):
- Output deliverable: deliverables/ecosystem-research/purpose-inventory.md
- Reads: the two files above plus the W2-enumerated asset paths listed in the
  charge. Writes: ONLY under deliverables/ecosystem-research/.
- Row counts / file sizes MUST be measured (head/wc/stat), never guessed.
- DO NOT paste full file contents into context; cite pin + row-count/size only.
- Git blob pins verified by `git hash-object <path>`; if any pin mismatches,
  STOP and report the mismatch — do not proceed.
- Turn cap 25. If you reach the cap: stop immediately, record status PARTIAL
  in your deliverable header, and output the literal marker below. You do NOT
  own the charge-level DONE marker.
- Token budget: 50k output tokens total. Be economical; one line per asset.

When the inventory is complete and all three falsifier clauses PASS, write
deliverables/ecosystem-research/CLOSE-1B-W2.md with: your falsifier self-check
(a)-(c) PASS/FAIL each, the inventory line count, the delivery-check result,
and the literal terminal marker line: DONE-1B-W2
