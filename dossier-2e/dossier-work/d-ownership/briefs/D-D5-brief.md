DISPATCH — MICRO-SEAT D5

YOUR TODO ITEM (verbatim from the campaign todo list):
See campaign todo D5; your goal: G5 ratios (2022-2026 sales vs same-year mailed/certified/board; SLICE-A year strings mixed int/float — normalize, count unnormalizable; print exclusion counts) + G6 class shifts (2022-2026 R6 class column; tax-relevance = measured direction of assessed value around the shift year). Output: sale_ratios.csv + class_shifts.csv + close-D5.md.

YOUR MODEL: tencent/hy4-flash (cmd/GOAT).

SHARED RULES (verbatim):
- You are one micro-seat of an assembly line executing ONE goal of
  CHARGE-2E-SEATD-OWNERSHIP-v1 (read it first via absolute path; THE CHARGE
  WINS). Your todo item, success criteria, and writable paths are stated below.
- FIRST ACTION (all builder seats): G0 sha verification of every frozen input
  (charge table + pinned R6 sha 75d7bc96... and stage8 sha 24775f4d...); print
  the 12-line table; any mismatch = STOP and report NOT-DONE.
- Writable scope: ONLY your named output files under
  /home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/ .
  Never git write; never rm/delete; no cleanup; no cost figures. Absolute
  paths only.
- Facts-only grep list (charge-inline, ZERO hits) applies to your outputs:
  [gentrif, corrupt, pay-to-play, kickback, upscale, displac, speculat,
  patronage, shady, scheme, "tied to", "linked to", "bought the alderman",
  capture]
- Record ambiguities in your close file under AMBIGUITIES; never resolve
  silently; never stall.
- Compute: /home/greenknight/miniconda/bin/python; chunked reads on the 88MB
  BOR capture and 457K-row SLICE-B; write intermediates to disk as produced.
- Read prior close files in the same directory for inherited definitions
  (rollup, de-dup, exclusion rules) - inherit, never re-derive or alter.
- Close file per seat: close-<todo>.md with per-task status vs the success
  criteria, AMBIGUITIES, and a HANDOFF block (paths + sha256 + row counts).
- Do NOT write cost figures. Do not touch other seats' files.

