# S2 CENSUS — Stage 2 retrieval (execute manifest verbatim)

Manifest: `manifests/stage-2-manifest.md` (locked 2026-11-23).
Seat: Stage 2 retrieval. Run date: 2026-11-23. Seat downloads EXACTLY the 13
manifest items into `raw/stage-2/`; off-manifest = report, never fetch.

Method: `curl -L --compressed` per item. Verification per item: `sha256sum`,
byte size (`stat -c %s`), and line count for CSVs (`wc -l` on the decompressed
file). PDFs and the 2026 `.txt` exports are verified by byte size (+ PDF magic).
E8 (74 MB) is a single curl straight to disk; raw byte size verified only — its
fixed-width content is not parsed in this seat. No file was read into memory
beyond what `wc`/`sha256sum` stream.

## Per-item census

### E1 — 2023-02-28 Aldermanic, Ward 44
- URL: `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/241/57.csv`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E1-2023-aldermanic-w44.csv`
- sha256: `40cd6de2c59ac4ea2fdedd08805187cb8522d4b022b7ce6187639dc39308d8bb`
- Size: 687 bytes (HTTP `size_download` 286 — gzip on wire, decompressed by `--compressed`)
- Count: **22 lines** (21 W44 precincts + header) — matches manifest expectation
- Anomaly notes: HTTP 200. Uncompressed-on-disk 687 B vs 286 B on wire = archive gzip
  encoding as flagged. `registered`/`ballots` recorded as-is (empty in sample rows per
  manifest); no interpretation performed.

### E2 — 2023-04-04 Mayoral runoff
- URL: `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/242/11.csv`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E2-2023-runoff-mayor.csv`
- sha256: `ff0b17a284a5ee77637a96cfed9f3b11a3018bfa72aa345d15a1e2a54590e6d1`
- Size: 48,862 bytes (HTTP `size_download` 20,541 — gzip on wire)
- Count: **1,292 lines** (1,291 precincts + header) — matches manifest expectation
- Anomaly notes: HTTP 200. Citywide mayor race; archive display date is the known
  "4/3/23" typo (manifest/BoE say 2023-04-04). W44 has no aldermanic runoff.

### E3 — 2024-03-19 Primary (ISBE, election 65 / jurisdiction 105)
- URL: `https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/65/65-105-CITY%20OF%20CHICAGO-COOK-2024GP.csv`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E3-2024GP-isbe.csv`
- sha256: `856ea401a5692a9906f9bd31c99cad3997a179f4e4c717a75f6c6287af306f9b`
- Size: 27,786,335 bytes (HTTP `size_download` equal — no on-wire gzip)
- Count: **201,429 lines** (12-col schema; `Ward NN Precinct NN` keys)
- Anomaly notes: HTTP 200. ISBE CSV, offices only — no BCH/referenda (per manifest and
  scout). Manifest set no numeric line bound; measured count recorded.

### E4p — 2024-11-05 Proclamation
- URL: `https://cboeprod.blob.core.usgovcloudapi.net/prod/2024-11/Proc-2024-11-05.pdf`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E4p-proc-2024-11-05.pdf`
- sha256: `7b3c16af750a08fe1794eef24e45b66939c748efa8ff2af851591c86c50c2aab`
- Size: 920,201 bytes
- Count: byte size only (PDF); magic `%PDF-1.6`
- Anomaly notes: HTTP 200.

### E5 — 2024-03-19 Bring Chicago Home canvass
- URL: `https://cboeprod.blob.core.usgovcloudapi.net/prod/2024-04/Proc-2024-03-19_0.pdf`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E5-proc-2024-03-19-bch.pdf`
- sha256: `23487352039cd94b6c3551af3fd1005ac5f97b12623aff413d0a0687920987c4`
- Size: 889,932 bytes
- Count: byte size only (PDF); magic `%PDF-1.6`
- Anomaly notes: HTTP 200 (via `media/834` target URL as manifest). Page count and the
  citywide Yes/No figures are **not** verified in this seat (size/magic only); precinct
  extraction is Stage 2b. Manifest `~30 pages`, 1291/1291, Yes 169,492 / No 184,890
  remain unconfirmed here → noted, not asserted.

### E6 — 2019-02-26 Aldermanic W44 (LEGACY)
- URL: `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/210/56.csv`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E6-2019-aldermanic-w44-LEGACY.csv`
- sha256: `092de232f6c28f1f28df9f8f50ae41e7758cff7e9565425615ae17c0838714a1`
- Size: 2,063 bytes (HTTP `size_download` 1,011 — gzip on wire)
- Count: **42 lines** (41 legacy W44 precincts + header) — matches manifest expectation
- Anomaly notes: HTTP 200. LEGACY keys 44001–44041; must not join to current
  `ward_precinct` except through the Stage 1b crosswalk (charter rule 3).

### E7 — 2019-02-26 Mayor (LEGACY)
- URL: `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/210/9.csv`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E7-2019-mayor-LEGACY.csv`
- sha256: `06c625f429ae65405ed5696f89c2ddfa33b2fe7e1d4e78c7256e1fdc23c4ad65`
- Size: 268,141 bytes (HTTP `size_download` 101,832 — gzip on wire)
- Count: **2,070 lines**
- Anomaly notes: HTTP 200. Precinct-level, legacy keys. Manifest set no numeric bound;
  measured count recorded. Legacy flag applies.

### E1p — 2023-02-28 Proclamation
- URL: `https://app.chicagoelections.gov/documents/proclamations/Proc-2023-02-28.pdf`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E1p-proc-2023-02-28.pdf`
- sha256: `906992cd346215e6bca912054d7c7e1226ad5ffad8994a7763d08a645d785f5b`
- Size: 1,735,208 bytes
- Count: byte size only (PDF); magic `%PDF-1.6`
- Anomaly notes: HTTP 200.

### E2p — 2023-04-04 Proclamation
- URL: `https://app.chicagoelections.gov/documents/proclamations/Proc-2023-04-04.pdf`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E2p-proc-2023-04-04.pdf`
- sha256: `0e0fb387f2441cd20ef5ce3c0cd916ef95d12257dd7000a751504baeff3d7b38`
- Size: 1,029,586 bytes
- Count: byte size only (PDF); magic `%PDF-1.7`
- Anomaly notes: HTTP 200.

### E6p — 2019-02-26 Proclamation
- URL: `https://app.chicagoelections.gov/documents/proclamations/Proc-2019-02-26.pdf`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E6p-proc-2019-02-26.pdf`
- sha256: `ad97df8743a9c48efcf17133719e93c4074bf3c20594418e9f148974f42c1409`
- Size: 568,854 bytes
- Count: byte size only (PDF); magic `%PDF-1.6`
- Anomaly notes: HTTP 200.

### E8s — 2026-11-03 Summary export
- URL: `https://results.chicagoelections.gov/results/SummaryExport.txt`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E8s-2026-summary-export.txt`
- sha256: `5289c87a15182b1601120d6ddf2a185aa9d8740e6d216eb3142819301a548bbc`
- Size: 103,574 bytes — matches manifest expectation exactly
- Count: **378 lines** (fixed-width text; citywide summary, not precinct-level)
- Anomaly notes: HTTP 200. **2026 figures are UNOFFICIAL** until a proclamation posts
  (scout declared gap; no 2026 proclamation available). Not parsed beyond line count.

### E4 — 2024-11-05 General (ISBE, election 66 / jurisdiction 105)
- URL: `https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/66/66-105-CITY%20OF%20CHICAGO-COOK-2024GE.csv`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E4-2024GE-isbe.csv`
- sha256: `cd162ac16213403a2264085a8949d5f3b10a29407f048734ec5500d777eeb072`
- Size: 70,963,027 bytes (HTTP `size_download` 70,963,027 — no on-wire gzip)
- Count: **503,131 lines** (12-col schema, same as E3)
- Anomaly notes: HTTP 200. Large/slow transfer (~448 s at this host); run as a single
  background curl to disk, verified after exit. Offices only (no referenda).

### E8 — 2026-11-03 General, all contests (DetailExport, UNOFFICIAL)
- URL: `https://results.chicagoelections.gov/results/DetailExport.txt`
- Retrieved: 2026-11-23
- Filename: `raw/stage-2/E8-2026-detail-export.txt`
- sha256: `0b438662db06ca6cfed17ebd7e31fd864771b3f0b385b7c6adcc4420d32b49af`
- Size: **73,931,339 bytes on disk** (HTTP `size_download` 3,335,164 — gzip on wire,
  decompressed by `--compressed`) — **exact match** to manifest expected 73,931,339
  (0.000% deviation, well within the 1% tolerance)
- Count: byte size only. Fixed-width content **not** parsed, line-counted, or sampled in
  this seat per brief — extraction is a later stage.
- Anomaly notes: HTTP 200. **2026 figures are UNOFFICIAL** (no proclamation posted).
  Single curl straight to disk; no in-memory read.

## Manifest conformance

`raw/stage-2/` contains **13 files**, exactly the manifest set, named as specified
(`E*.csv` / `E*.pdf` / `E*.txt`):

| Item | Manifest name | Present | Check |
|---|---|---|---|
| E1  | `E1-2023-aldermanic-w44.csv`      | ✓ | 22 lines — **PASS** |
| E1p | `E1p-proc-2023-02-28.pdf`         | ✓ | 1,735,208 B, `%PDF-1.6` |
| E2  | `E2-2023-runoff-mayor.csv`        | ✓ | 1,292 lines — PASS |
| E2p | `E2p-proc-2023-04-04.pdf`         | ✓ | 1,029,586 B, `%PDF-1.7` |
| E3  | `E3-2024GP-isbe.csv`              | ✓ | 201,429 lines |
| E4  | `E4-2024GE-isbe.csv`              | ✓ | 503,131 lines |
| E4p | `E4p-proc-2024-11-05.pdf`         | ✓ | 920,201 B, `%PDF-1.6` |
| E5  | `E5-proc-2024-03-19-bch.pdf`      | ✓ | 889,932 B, `%PDF-1.6` |
| E6  | `E6-2019-aldermanic-w44-LEGACY.csv` | ✓ | 42 lines — **PASS** |
| E7  | `E7-2019-mayor-LEGACY.csv`        | ✓ | 2,070 lines |
| E6p | `E6p-proc-2019-02-26.pdf`         | ✓ | 568,854 B, `%PDF-1.6` |
| E8  | `E8-2026-detail-export.txt`       | ✓ | 73,931,339 B — **PASS** (exact, 0% dev ≤ 1%) |
| E8s | `E8s-2026-summary-export.txt`     | ✓ | 103,574 B — PASS (exact) |

Acceptance items:
- **13/13 files present**, exact manifest names, nothing extra, nothing missing. ✓
- **E1 = 22 lines** ✓; **E6 = 42 lines** ✓ (spot-check gates).
- **E8 byte size within 1% of 73,931,339** → measured 73,931,339 (0.000%). ✓
- All 13 URLs returned **HTTP 200**. ✓
- **No off-manifest fetch** was issued; only the 13 manifest URLs were requested. ✓
- Full per-file sha256 recorded above; re-hashed as a set after all downloads. ✓

## Declared gaps

1. **2026 UNOFFICIAL (manifest-locked).** No official proclamation for the 2026-11-03
   general has posted (`cboeprod .../2026-11/|2026-12/` = 404 per scout). Every 2026
   figure from E8/E8s is labeled **UNOFFICIAL** until a proclamation appears; re-check at
   the Stage 3 gate. No 2026 proclamation is in the 13-item set (none exists).
2. **2024 income-tax advisory — withdrawn, not fetched.** Scout found no such question on
   the 2024 Chicago ballot; the manifest defers it pending a principal ruling. I did **not**
   substitute the 2026 millionaire-surcharge advisory (E8 contest 207) for it.
3. **BCH per-precinct machine extraction = Stage 2b.** E5 is the official canvass PDF; its
   page count (~30) and citywide Yes 169,492 / No 184,890 figures were **not** verified in
   this seat (PDF checked by size + magic only). No public per-precinct BCH CSV exists.
4. **E8 content unparsed.** Only the byte size was verified; fixed-width extraction,
   contest ids (203-208 / 121 / 122-141), and turnout rows are a later stage, per brief.
5. **PDFs size+magic only.** E1p/E2p/E4p/E5/E6p were verified by byte size and `%PDF`
   magic; page counts were not opened in this seat.
6. **E3/E4 are offices only.** ISBE Chicago CSVs contain no Chicago referenda (no BCH) —
   expected, declared in the manifest/scout, not a retrieval defect.

S2-OK
