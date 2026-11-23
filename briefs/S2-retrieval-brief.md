# BRIEF — W44 STAGE 2 RETRIEVAL (execute manifest verbatim)

Read /home/greenknight/ward44-model/manifests/stage-2-manifest.md FIRST.
Download EXACTLY items E1,E1p,E2,E2p,E3,E4,E4p,E5,E6,E7,E6p,E8,E8s into
/home/greenknight/ward44-model/raw/stage-2/ named:
E1-2023-aldermanic-w44.csv, E1p-proc-2023-02-28.pdf, E2-2023-runoff-mayor.csv,
E2p-proc-2023-04-04.pdf, E3-2024GP-isbe.csv, E4-2024GE-isbe.csv,
E4p-proc-2024-11-05.pdf, E5-proc-2024-03-19-bch.pdf, E6-2019-aldermanic-w44-LEGACY.csv,
E7-2019-mayor-LEGACY.csv, E6p-proc-2019-02-26.pdf, E8-2026-detail-export.txt,
E8s-2026-summary-export.txt

## Method
- curl -L --compressed for CSVs (archive serves gzip on wire). E8 is 74MB —
  single curl to disk, then verify byte size; do NOT read it into memory.
- After each: sha256sum, size, line count (CSVs) or byte size (PDFs/txt).
- CSV line counts: use wc -l on the decompressed file.
- Do NOT parse E8's fixed-width content beyond size verification; extraction
  is a later stage. Do NOT fetch anything off-manifest; report findings instead.

## Deliverable
/home/greenknight/ward44-model/deliverables/S2-census.md — per item: URL,
retrieval date, filename, sha256, size, count, anomaly notes; then a
manifest-conformance section; then declared gaps. Write-first: create the
census skeleton immediately, append per-item sections as they complete,
close marker last. Max ~70 tool turns. No cleanup.

Close: last line `S2-OK`.
