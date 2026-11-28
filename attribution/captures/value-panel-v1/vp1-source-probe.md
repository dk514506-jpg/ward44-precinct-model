# VP1 source probe — value-panel capture seat

Probe time: 2026-11-28T02:21:03Z–02:22:57Z. Charge:
`attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md` (sha256
bbc3e95138dc27fa72c364fcc5ff7df536ebc924d94c0771676317c6fb96c194;
sha16 pin bbc3e95138dc27fa verified FIRST ACTION). This file is written
byte-stable BEFORE any bulk fetch; no later edit. Every HTTP attempt is in
`chunk-log.csv` (probe rows). Hosts touched: ONLY
`datacatalog.cookcountyil.gov` and `crs.cookcountyclerkil.gov`. The Socrata
catalog search returned one certified-named dataset on a foreign host
(`yeqp-u7bx`, "Asmt - Certified", `data.wcad.org`, Williamson County TX) —
NOT fetched, gate-FAIL by the pinned host ladder; recorded as a rejected
candidate, not a source.

## Resolution rows (host / dataset id / format / size ceiling / PIN-join verified on sample)

| leg | host | dataset id | format | size ceiling per chunk | PIN-join field (sample-verified) | sample sha256 |
|---|---|---|---|---|---|---|
| certified (ASSESSED) | datacatalog.cookcountyil.gov | uzyt-m557 "Assessor - Assessed Values" | Socrata CSV | 50,000 rows / 5 MB | `substring(pin,1,10)`; pin is 14-char plain (`32213210090000` → `3221321009`) — sample rows 1–5 | ab4b7e4579aafc04b6c65c2300d32b0e235464ac9374005e168329b9ec377900 |
| market (E14) | datacatalog.cookcountyil.gov | csik-bsws | Socrata CSV | 50,000 rows / 5 MB | `substring(replace(keypin,'-',''),1,10)`; keypin dashed 18-char (`14-20-104-023-0000` → `1420104023`) — sample rows 1–5 | f319ef6d4f29505c5b7c4bfe712e5017b85c0e9083605dca498246b53eb20507 |
| residential char (E13) | datacatalog.cookcountyil.gov | x54s-btds | Socrata CSV | 50,000 rows / 5 MB | `substring(pin,1,10)`; plain 14-char pin — sample rows 1–5 | be55c40db834df5e57bce310e0c663c114c08f8a5e60f2c8c90134351f35e42b |
| parcel addresses (ladder seed; not used by value panel) | datacatalog.cookcountyil.gov | 3723-97qp | Socrata CSV | 50,000 rows / 5 MB | explicit `pin10` column — sample rows 1–5 | deaecac3393289fa669cce8e57f550e636991b79c87c5e27219ab57e27871c7e |
| parcel geometry (ladder seed; not used by value panel) | datacatalog.cookcountyil.gov | 77tz-riq7 | Socrata metadata / GeoJSON resource | metadata only | pin geometry layer, metadata resolved | 32885743b075083bec44ac2078e69e6363b70332e8d600bb90ff48b292853c67 |
| sales (recorded deeds) | crs.cookcountyclerkil.gov | `/Search/ResultByPin?id1={pin14}` + `/Document/Detail?...` (T13D/N3 route of record) | HTML (stdlib-HTMLParser) | one PIN result page per fetch; detail pages as published | pin14 query param; sample body contains queried pin14 `14201130030000` (6 occurrences) | 2d82a5590fa6ebdc48409acdde4110865b81f8072e896af52fe9f964205a86bc |

License/attribution lines: Cook County Assessor's Office (uzyt-m557, x54s-btds,
3723-97qp); Cook County Assessor's Office (csik-bsws commercial valuations);
`SEE_TERMS_OF_USE` / Cook County Clerk (CRS surface). Source counts pinned at
probe: x54s-btds 30,656,402; csik-bsws 109,409; 3723-97qp 50,672,323
(count-body shas in chunk-log rows DC-*-COUNT). Countywide tables are NOT
captured; only axis pin10 chunk queries are issued in bulk.

## Reachable year window per surface (declared, never silently narrowed/assumed)

- CERTIFIED (uzyt-m557): `1999–2026`, 28 plain year values
  (`"1999"…"2026"`, probe body sha c44118f95b92eb0855b7d71b6697bdf2a3be0567b9c030db8ee3323cf540f5f6).
- MARKET (csik-bsws): `2021–2025` (2021, 2022, 2023, 2024, 2025 — probe body
  sha a89e8619b5458c5af64e14fccfe31fd724b7aa4bb0ea887170e8d99ccf1d7227).
  The frozen on-disk E14 holds only `2021` (761 rows) and `2024` (792 rows),
  744 pin10, 1,437 distinct (pin10,year). The source offers three further
  years (2022/2023/2025); the reachable window is `2021–2025` and the market
  panel refresh-fetches ONLY axis (pin10,year) cells absent at disk — on-disk
  values remain authoritative where present. No year is widened by assumption.
- RESIDENTIAL CHAR (x54s-btds): `1999–2026` with documented MIXED FORMAT —
  30 plain years plus float-strings `2024.0`, `2025.0`, `2026.0`
  (probe body sha cf26d9ed9b6e45d270c3d5b7ffd6ba53df84f9667b6e3c629703e7c462c124fb),
  matching the charge's 74,748 plain + 8,840 float-string finding. Year
  normalization rule pinned in the close before parsing: `YYYY.0` → `YYYY`.
- SALES (CRS): `1985–2026` measured on the wave-1 surface (841 dated rows,
  min 1985-07-30, max 2026-11-16); pre-digital depth is era-limited — carried,
  not narrated.

## Certified-value availability verdict: RESOLVED (source found; assessed leg NOT empty)

The HARD STOP test is resolved AFFIRMATIVELY on the allowed host:
`uzyt-m557` (Cook County Assessor, "Assessor - Assessed Values", 1999–present,
parcel-level) exposes per-PIN `certified_bldg`, `certified_land`,
`certified_tot`, `certified_hie` alongside `pin`, `year`, `township_code`,
`township_name`, `class` (19 columns; metadata sha
2fa9b30db0a19c65f36f9a6e7a4739feaea476f2a0f75f3e1cfe188c3a3e4fa0).
This is the "Assessor certified-value archive or equivalent" the charge
names. It is NOT the block-group panel (e22), NOT market value, NOT sale
price. Therefore `vp1-assessed-panel.csv` is captured per the ladder:
PIN × year → `certified_tot` as published, with township/year basis noted.
The 1,544 no-value-row class at disk concerns E13/E14 only and stays a
first-class close figure; certified capture does not silently fill it with
market value (assessed ≠ market ≠ sale price — defect ledger 1). Archived
`tnes-dgyi` and `y282-6ig3` were metadata-checked as alternate certified
surfaces but `uzyt-m557` is the current, longer-window source of record
(metadata shas ad652bb5… and 663e72bd… in chunk-log).

## Universe declaration

5,133 axis pin10 (`n2-corridor-axis.csv`, sha256
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79;
99xx aggregate pins excluded from the universe, reported in the census).
Every capture row's pin10 ∈ this set. At disk the E13∪E14 value surfaces
reach 3,589 axis pins; 1,544 axis pins have NO E13/E14 value row and are
reason-coded `NO-VALUE-ROW-ON-E13E14-AT-DISK` (corridor/precinct composition
in the close). The certified refresh is keyed to the same 5,133-pin axis;
the sales panel uses all 841 wave-1 rows (all 841 pin10 ∈ axis, row-ordinal
identity).

## STOP-until-resolved status

All rungs above resolved before any bulk: certified source, both market
surfaces, CRS route, join fields on samples, year windows, universe. Bulk
fetch begins only after this file is on disk and byte-stable.
