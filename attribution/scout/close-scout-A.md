# CLOSE — SCOUT-A (E1–E5)

Read-only discovery seat. Verdict vocabulary: PROBED / SCOUT-BLOCKED /
DECLARED-GAP. No downloads, no captures, no API writes, no git writes, no
deletions, no dollar figures, no principal-named entity queries. All catalog
searches were restricted to the named host's domain. Every item has a verdict;
no silent skips.

## PER-ITEM VERDICTS

- E1 MAILING-ADDRESS SUPPLEMENT — PROBED (carried from prior run segment).
  `3723-97qp` verified on `datacatalog.cookcountyil.gov`; 18 metadata fields
  confirm `mail_address_full/city_name/state/zipcode_1` and the
  `owner_address_*` counterparts; `count(*) = 50,672,323`; keys `pin` (pin14)
  and `pin10`; ward path `$where=substring(pin,1,10) IN ({chunk_pins})` (or
  `pin10 IN ({chunk_pins})`); later-capture select of 11 columns stated;
  ~8.4 GB full / ~75 MB repeat ward slice. Prior section untouched here.
- E2 LOBBYIST GIFTS — PROBED (carried). `p9p7-vfqc` verified on
  `data.cityofchicago.org`; 10 fields (recipient, amount, lobbyist names/id,
  contribution/period dates); `count(*) = 9,315`; no ward column and no
  employer column; committee-side path is text `recipient`. Prior section
  untouched here.
- E3 BUSINESS LICENSES — PROBED (carried). `uupf-x98q` verified on
  `data.cityofchicago.org` (filtered active view; source `r5kz-chrr`);
  37 fields, legal/DBA name and address/status columns; `count(*) = 52,998`;
  ward path `$where=ward = 44`. Prior section untouched here.
- E4 ZONING DOCKETS — DECLARED-GAP. No ZBA-case or zoning-change-request
  dataset serves either subitem on `data.cityofchicago.org`. Three bounded
  domain-filtered catalog rounds returned only boundary/unrelated datasets;
  `nifi-zqag` verified on-host as a 10-field OUTDATED boundary layer with no
  petitioner/PIN/status fields. Reason is measured catalog absence, not an
  unattempted probe; no federated hits used.
- E5 BUILDING PERMITS (full) — PROBED. `ydr8-5enu` discovered by
  domain-filtered catalog search and verified on `data.cityofchicago.org`;
  123 metadata fields (117 native + 6 computed) including 15
  `contact_N_name` / `contact_N_type` role pairs; `count(*) = 853,832`;
  `count(pin_list) = 387,265`; `count(ward) = 781,420`; ward path
  `$where=ward = 44`; size gate anchored on the 2,010-row / 580,243 B stored
  demolition slice (≈289 B/row) → ≈247 MB for a comparable 16-column full
  capture, ≈0.3–0.4 GB with three contact name/type pairs. One aggregate
  attempt failed on an invalid `address` column (no rows fetched); the retry
  succeeded, for two attempts total.

## AMBIGUITIES

- E1: `pin` is pin14 while `pin10` is a separate column; the stored SLICE-B
  capture used `substring(pin,1,10)`. Both forms are present, so the filter
  path is unambiguous but the key form must be named at capture time. The
  ~8.4 GB figure scales from the stored SLICE-B bytes per row, not a full
  capture.
- E2: no employer field exists in this view; gifts are attributed by
  `lobbyist_id` plus lobbyist first/last name, not by employer.
- E3: `uupf-x98q` is a filtered active view (`AAI` status, expiration after
  2026-11-24); the full source `r5kz-chrr` count was not measured under the
  one-aggregate-per-item rule. No license-holder INDIVIDUAL name column
  exists beyond `legal_name` / `doing_business_as_name`.
- E4: catalog `resultSetSize` values include non-dataset resource types; the
  dataset-level hits were boundary layers or unrelated programs. The current
  boundaries id `7cve-jgbp` is named in `nifi-zqag` metadata but was not
  probed: it is a boundary layer, not a docket.
- E5: there are no literal permittee/applicant/owner columns; role is encoded
  in `contact_N_type` beside `contact_N_name`. `pin_list` is sparse, so PIN
  joins need the address/bbox path. The source description says 2006–present
  excluding voided/revoked permits; the measured 853,832 is the live view's
  count at probe time.

## HANDOFF

- Deliverable: `attribution/scout/manifest-candidates-A.md` — sha256
  `34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca`
  (197-line manifest; E1–E3 carried verbatim, E4/E5 appended).
- Close file: `attribution/scout/close-scout-A.md` — self-hash omitted by
  self-reference; recompute with `sha256sum` after the final write.
- Cited on-disk context (cited, never re-derived):
  - `attribution/RETRIEVAL-SCOUT-TODO.md` — sha256
    `ca6fcbb34518375286da8b84a338dc06059c8ba8c72071f4d9f0b58440ac49a5`
  - `dossier-2e/slices/source_manifest.csv` — sha256
    `0c90cd6fd6132fc7b46265966259808f39e1c55e2e25183d8e9b354021e6671d`
    (rows PRE-LOCK-PROBE-B / SLICE-B: 3723-97qp on the county catalog host;
    SLICE-B select carried only `*_name` columns and 457,565 rows)
  - `dossier-2e/reviews/judge-slices-stderr.log` — sha256
    `07958e83b381bc1814c7459ae7902d0cb66ed68d9752411b5163bce891f9cc6a`
  - `dossier-2e/slices/context/slice-e-demolitions.csv` — sha256
    `d91cae594c5e3607326ed3786937c1c3d25408a1a9df4cc04ebea10685e592e5`
    (2,010 rows, 580,243 B; hash also recorded at line 290 of
    `dossier-2e/dossier-work/judge-seatd-stderr.log`, sha256
    `9f4216d3a1fbd4690b46213b4cafba4453d2d7ab93bc26690b603e413c132944`)
  - `dossier-2e/GATES-2e.md` — sha256
    `2b3fc8e29ff9d91c21109282ad5997f00b3876f05cc26e9ab93a4f6dbd196144`
    (line 46: 2,010 demolition rows)
  - `dossier-2e/CHARGE-2E-PARCEL-SLICES-v1.md` — sha256
    `3c52f7d26c161cfc39632fb77aa45edaf86631b4b2fcebbf759bd0023e90e75c`
    (lines 65–66: SLICE-E id `ydr8-5enu`, demolition-type + bbox template)
- Item census: 5 of 5 items closed — E1 PROBED, E2 PROBED, E3 PROBED,
  E4 DECLARED-GAP, E5 PROBED. Totals: 4 PROBED / 0 SCOUT-BLOCKED /
  1 DECLARED-GAP / 0 silent skips. Next seat: use the E1 select list, E3
  ward path and E5 role/contact fields for capture planning; do not treat E4
  as available on this domain.
