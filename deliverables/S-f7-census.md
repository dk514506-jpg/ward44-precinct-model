# S-f7 CENSUS — Faction x institution overlay map

Status: COMPLETE. Layer C faction labels are **STRAWMAN / analytical**. 2026 data
are **UNOFFICIAL**. Close marker `F7-OK` is the last line. Run date: 2026-11-23.

## 0. Inputs (pinned)

| input | role | sha256 |
|---|---|---|
| `deliverables/layer-C-strawman.md` | faction member lists (§1.2) | `c16dd757d54a9dcd4831fa54f7b524bf904c3e18a48951095b7577c74c6bb2c4` |
| `tables/w44_institutions.csv` | institution coverage sets + status | `a89ca175cfee844c9101cbaa0028f52e563c4e664540672f069bf41a7055b37c` |
| `tables/w44_transit_points.csv` | in-ward bus/rail overlay | `9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3` |
| `verified/stage-1/M1-precincts-2023-2024.zip` | precinct geometry | `989f6930ae4fed30e51b2eae6401be35dcdb15d0485f00e40f090b969ec4b873` |
| `verified/stage-1/M4-ward44-boundary.geojson` | ward outline | `cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56` |

## 1. Step 1 — faction export and verification

`tables/w44_factions.csv` (21 data rows + header; columns
`ward_precinct,faction_id,faction_label`) was parsed directly from the six rows of
the strawman §1.2 composition table. Labels are verbatim after the em dash.

| faction | label | member precincts | n |
|---|---|---|---:|
| A | Lakefront high-rise shore | 44003, 44004 | 2 |
| B | East Lakeview dense-renter core | 44001, 44007, 44008, 44012, 44015, 44017 | 6 |
| C | Northalsted / central renter corridor | 44005, 44006, 44014, 44018, 44020, 44021 | 6 |
| D | Wrigleyville entertainment-adjacent | 44013 | 1 |
| E | Low-density residential belt | 44009, 44010, 44011, 44016, 44019 | 5 |
| F | Southport/Roscoe detached-home enclave | 44002 | 1 |
| | **total** | 44001–44021 | **21** |

**Diff-check.** The exporter parsed the markdown table, wrote the CSV sorted by
precinct, re-read the CSV, and compared each faction's precinct set to the parsed
source set. Result: **VERIFY PASS** — 6 factions, 21 unique precincts, zero
duplicates, every precinct 44001–44021 assigned exactly once, all exported sets
identical to §1.2, all labels identical. Any mismatch would have halted with STOP;
none occurred.

## 2. Step 2 — render method

`maps/render_f7.py` (PIL-verified; `maps/f7_faction_institutions.png`,
1764×1490 RGBA, dpi=150, Agg).

- **Faction fill.** Six distinct colorblind-safe colours from the Okabe-Ito
  qualitative palette: A `#0072B2` blue, B `#009E73` bluish green, C `#D55E00`
  vermilion, D `#CC79A7` reddish purple, E `#F0E442` yellow, F `#56B4E9` sky
  blue. The legend maps colour → `id — label` for all six factions.
- **Institution outlines.** For each of the five LIVE residential associations the
  union of its F4 `mapped_precincts` precinct polygons is drawn as a white-haloed
  dashed boundary in a distinct colour, labelled with the short name at the union
  representative point (in-polygon centroid proxy, so labels never fall in a hole).

  | short | org | mapped precincts | n |
  |---|---|---|---:|
  | ELVN | East Lake View Neighbors | 44001,44005,44010,44011,44012,44013,44015,44019,44020,44021 | 10 |
  | SELVN | South East Lake View Neighbors | 44003,44004,44006,44007,44008,44017,44018 | 7 |
  | CLVN | Central Lake View Neighbors | 44009,44014 | 2 |
  | SNA | Southport Neighbors Association | 44011,44016,44019 | 3 |
  | WLVN | West Lakeview Neighbors | 44002,44016 | 2 |

  The legend states **ESTIMATE(street-grid)**; the footnote repeats that the
  outlines are unions of street-grid mapped precincts from verbatim descriptions,
  not surveyed boundaries.
- **Chambers.** Three stars at commercial-corridor nodes (ESTIMATE), a marker
  class distinct from rail squares: Northalsted at Halsted & Roscoe
  (41.94370, −87.64945); Lakeview East at Broadway & Belmont (41.93990,
  −87.64431); Lakeview Roscoe Village at Roscoe & Southport (41.94320,
  −87.66360). The first two are corridor midpoints from the published descriptions;
  the third is the Roscoe/Southport commercial node named in the strawman.
- **Transit.** Reuses `render_map.draw_transit` (the f5f / bundle-3 convention):
  in-ward bus stops as small blue circles (n=114) and rail stations as red
  squares (n=4, labelled Addison, Belmont, Southport, Wellington). Overlay sits
  above precinct fills and institution outlines.
- **Labels / framing.** Each precinct is annotated with its `ward_precinct` value
  (text colour chosen for contrast against the faction fill). Title:
  "Ward 44 — Layer C factions x institution coverage". Footnote: STRAWMAN labels
  are analytical; institution boundaries are ESTIMATE(street-grid); 2026 data
  UNOFFICIAL; geometry M1 2023–2024.

## 3. Institutions excluded from outline drawing

All rows below are **listed here as excluded** per the brief; none is drawn.

| org | status | reason |
|---|---|---|
| Lake View Citizens' Council (LVCC) | C | ward-wide umbrella (maps all 21); drawing it would duplicate the M4 ward outline |
| Belmont Harbor Neighbors | G | dissolved 2013/2014, absorbed by ELVN; no boundary |
| Hawthorne Neighbors | G | absorbed 2025-05-20; no independent boundary |
| Sheil Park Neighbors | G | absorbed into WLVN 2006; no independent boundary |
| Triangle Neighbors | G | absorbed 2025-05-20; no independent boundary |
| West DePaul Neighbors | G | GAP, no live organization and no boundary |
| Hamlin Park Neighbors | C | zero Ward-44 overlap (mapped list blank; publisher places it in Ward 32) |
| South Lakeview Neighbors (SLN) | C | zero overlap (mapped list blank; boundary lies west of Racine) |

Business chambers with polygon mappings (Lakeview East Chamber maps 19 precincts,
Lakeview Roscoe Village Chamber maps 2) are **not** drawn as outlines; the brief
calls for chambers as point markers, so they appear as stars at corridor nodes.
Issue/advocacy and anchor rows carry no street boundary and are out of scope for
this overlay.

## 4. Acceptance ledger

| criterion | verdict |
|---|---|
| `tables/w44_factions.csv` verified against strawman (exact match) | **PASS** — set diff zero; 21/21 precincts once |
| six factions present in legend | **PASS** — A–F with id + label |
| ≥4 institution outlines drawn | **PASS** — 5 (ELVN, SELVN, CLVN, SNA, WLVN) |
| transit overlay present | **PASS** — 114 bus stops + 4 labeled rail (Addison, Belmont, Southport, Wellington) |
| chambers as distinct point class | **PASS** — 3 stars, ≠ rail squares |
| ward_precinct labels | **PASS** — all 21 annotated |
| PIL verification | **PASS** — 1764×1490 RGBA, `Image.verify()` |
| excluded institutions listed | **PASS** — §3 |

## 5. Hashes

```
365b7b13fcc728203c3298ea55df857adc302e97964dd2bddec74abfe87e9af3  tables/w44_factions.csv
75b0070241eb2841cbfbf1971d6d656eefcca69335476b7355df0b70d3c0870c  maps/f7_faction_institutions.png
a41bc45f35daecacc8ffeb178545e433cdacacdfb6d2dbdda58344fd409c19c2  maps/render_f7.py
```

## F7 close

F7-OK

## PASS-2 (orchestrator-completed close, 2026-11-23)
- Defect: initial render showed 3/4 in-ward rail stations (Southport absent — label-layer
  collision). Micro seat re-rendered with rail layer above institution label boxes + label
  nudges; died on turn cap AFTER the re-render landed (render_f7.py updated, PNG 312,347 bytes).
- Vision verification (orchestrator): all 4 rail stations present and legible
  (Addison, Southport, Belmont, Wellington); no overlapping labels; 6 factions, 5 institution
  outlines, 3 chamber stars, bus stops, precinct labels all verified present.
- PASS-2 note appended by orchestrator (mechanical documentation only); render + script are seat work.
