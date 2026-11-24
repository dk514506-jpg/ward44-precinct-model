# Seat C — INPUT SHA VERIFICATION (first action)

Date: 2026-11-24. Contract: CHARGE-2E-DONOR-DOSSIER-v2 (sha 8295b498...).
Method: `sha256sum` at disk against the HANDOFF blocks of close-a.md and
close-b.md (§13, updated after GAP-1 closure §14).

| input | expected sha256 | measured sha256 | match | rows |
|---|---|---|---|---|
| a-census/tables/donor_census.csv | e205c25d25b6378ffd0444ee7f40f7b960159f8c2de00f7a76db1effd2e4a5bd | e205c25d25b6378ffd0444ee7f40f7b960159f8c2de00f7a76db1effd2e4a5bd | YES | 1032 |
| a-census/tables/donor_entity_roster.csv | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | YES | 95 |
| b-crossmatch/donor_property_hits.csv | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | YES | 137 |
| b-crossmatch/donor_tier2_unverified.csv | 9c9f2669bdb0e39da684e051cffb07ff34a9338b85ea9ba8b745dc18c13815d0 | 9c9f2669bdb0e39da684e051cffb07ff34a9338b85ea9ba8b745dc18c13815d0 | YES | 46 |
| b-crossmatch/matched_pin_history_context.csv (support) | 3bfb550513158eeb70abda8e443507e97dfe0ee70949c74c1b8c5db9442c7078 | 3bfb550513158eeb70abda8e443507e97dfe0ee70949c74c1b8c5db9442c7078 | YES | 25 |

RESULT: all five reproduce. Line counts confirm 1032+header, 95+header,
137+header, 46+header, 25+header (wc -l = one greater each). PROCEED.
