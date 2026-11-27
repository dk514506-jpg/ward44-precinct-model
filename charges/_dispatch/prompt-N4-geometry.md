You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat N4 (parcel-geometry capture leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
Charge sha16 pin: 3dce3d22da55bae3 — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are the N4 seat: the Cook County parcel-geometry capture. Verify the
charge sha and every frozen-input sha FIRST; STOP on any mismatch.

1. SOURCE PROBE PRECEDES BULK: write n4-source-probe.md FIRST (resolved
   route, host, dataset id/URL, format, size, license line, PIN-join
   field verified on a sample, downloaded-source sha256). Bulk download
   only after the probe receipt; the receipt is byte-stable thereafter.
2. FETCH LAW (this is a capture seat — NO-FETCH does not bind, the
   FETCH LAW does): only the source-ladder host(s) named in your probe
   receipt. Any other host = gate FAIL. chunk-log.csv one row per
   fetch; bounded retries (3) then declared.
3. Execute the charge's ANALYSIS section exactly under
   /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/
   (probe → geometry → dedup readout → per-precinct table → close;
   write-first skeleton, marker last). Geometry-dedup method declared,
   never guessed.
4. Conservation is binding: every one of the 5,133 axis PINs accounted
   matched-or-unmatched-with-reason; per-precinct physical counts sum
   to the ward total with the tax-PIN delta enumerated.
5. Determinism byte-identical re-runs of the derived CSVs (falsifier:
   sha drift). Parent artifacts byte-unchanged. R-B3 facts-only.
6. Close at captures/parcel-geometry-v1/close-N4-parcel-geometry.md
   with metering lines and session `usage.costUsd`. Append a ledger.md
   row; wave-manifest rows for each output.
7. When the close is written, reply DONE-N4 and stop — no new audits.
BRIEF-END
