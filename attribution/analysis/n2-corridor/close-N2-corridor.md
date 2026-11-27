# Close — N2 corridor axis + re-cut leg

status: COMPLETE
seat: N2 (corridor axis construction + five pin-level re-cuts; single station; zero network fetches)
charge: attribution/CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md
charge_sha256: 6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a
charge_sha16_pin: 6a1faa206288b278 (MATCH — verified as first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Gate verification

- Charge sha256 `6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a`; sha16 pin `6a1faa206288b278` MATCH, computed as the FIRST ACTION before any read of analysis content. Mismatch would have been STOP/NOT-DONE; none arose.
- Frozen input 1 `attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv` `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b` MATCH (18,187 rows).
- Frozen input 2 `attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv` `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697` MATCH (841 wave-1 rows; 0 blank recorded_dates).
- Frozen input 3 `attribution/analysis/condition-transitions/e19-renovation-onsets.csv` `2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126` MATCH (600 FIRST-YES-PIN + 30 ONSET-YEAR roll-up rows).
- Frozen input 4 `attribution/analysis/t13l-lag/t13l-pin-join.csv` `ce05f7ad7654cf5048a7e5013a50909057910dc32124ad024e6fdf503ad584ae` MATCH (97 pin10).
- Frozen input 5 `attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv` `4771ca49b55b776d6f2f206c0c20d6fc8dce7e069c333aaac1b0785c53a47c4b` MATCH (192 pairs).
- Frozen input 6 `attribution/analysis/t13f2-flippers/t13f2-flip-pairs.csv` `78aec6d4ec4ad8bf80628e64d404e942b35a61722e238dc11b7284c48d947deb` MATCH (192 pairs).
- Frozen input 7 `attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv` `32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a` MATCH (509 bridge rows).
- `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` measured at gate and again at close: EQUAL.
- All seven frozen inputs re-measured after computation: 0 drift. Parent artifacts byte-unchanged. No STOP condition arose.

## NO-FETCH law

Zero network requests. Persisted cmd-lane session `3cb4504c-1d70-4a1c-ad2b-450682a67b7d.jsonl` audited at close: 84 records; tool-use events `shell_command` 24, `read_file` 2, `read_directory` 1, `grep` 1, `write_file` 6, `edit_file` 13; **0** `web_fetch`, `web_search`, `curl`, HTTP/browser/search tool events. The only CRS host string in outputs is the charge's own frozen-data citation; no request was issued. `chunk-log.csv` sha equality asserted above.

## CORRIDOR AXIS DEFINITION — applied as written, never re-tuned

- Uppercase; strip trailing unit tokens after the final street suffix in {AVE, ST, PL, DR, PKY, BLVD, RD, CT, WAY, TER, LN, CIR}; segment = preceding word + suffix, matched verbatim against 4 commercial + 16 residential canonical strings. Hyphenated unit forms such as `ST-1` are unit tokens, not a `ST` suffix — verified on pin `1428118053` (`2930 N SHERIDAN RD ST-1`), where the independent verifier's first regex pass wrongly saw `RD ST`; the token strip rule governs and the verifier was corrected to agree with the charge, not the reverse.
- Strip-count distribution: POST-0 4,777; POST-1 13,209; POST-2 135; POST-3 0 (EMPTY); POST-4+ 0 (EMPTY); post-suffix total **13,344** (matches charge measured count); NO-SUFFIX 66; blank address 1. All sums to 18,187.
- Pin-grain census (5,133 distinct pin10): CORRIDOR-COMMERCIAL 745, RESIDENTIAL-STREET 2,170, OTHER 2,196, UNCLASSIFIABLE-ADDRESS 22. Row-grain cross-check (18,187 address rows): commercial 2,022, residential 7,358, other 8,741, unclassifiable 66. Both bidirectional.
- Multi-row pins (>1 address row): 1,051 (charge measured 1,051). Commercial-precedence wins on multi-row pins: 106; winning-street census across all commercial pins: BELMONT AVE 161, HALSTED ST 146, CLARK ST 248, SOUTHPORT AVE 190. Commercial won despite a residential segment present on 4 pins and despite an OTHER segment on 5 pins; reported, never silent.
- [SS] caveat pinned in a leading `#` header line of all six CSV outputs; no year-of-address claim made.

## Re-cut findings (facts only, R-B3)

- Deeds: 841/841 wave-1 rows conserved as the `(pin10, doc_number)` multiset (650 distinct pairs, 191 repeats); `key_ordinal` makes every row identity unique. Decade cells by corridor and per-cell consideration-presence rates are in `n2-summary.md`; every empty cell is `0 (EMPTY)` / `EMPTY`. Consideration is never imputed.
- Wrecking: 509/509 bridge `permit_id` identities conserved, all labeled `509-BRIDGE-BASIS`. The two T13M time bands re-read unretuned on this basis: 2006–2008 = 130/509 (T13M 130/512), 2012–2015 = 148/509 (T13M 148/512). ORCHESTRATOR RULING (NQ verdict N2-A9): the 3 T13B token placements (44016=1, 44019=2) are excluded — their pin10s are not enumerable from any named input. 512-vs-509 delta = 3 token permits, minuted in the summary; basis contradiction closed pre-dispatch, not at runtime.
- Onsets: 600/600 FIRST-YES-PIN rows conserved; 403 in the 1999 `FIRST-SNAPSHOT-ARTIFACT` band + 197 in `OBSERVED-2000-2026`. The 30 ONSET-YEAR rows are the file's own year roll-up/checksum and were never re-cut. 1999 is a censoring marker, never a wave peak.
- Lag: 97/97 pin10 conserved; primary = `lag_first_yes` (earliest-wrecking convention); latest-wrecking columns carried alongside, never substituted. Primary buckets LE0 51, 1-3 0, 4-7 0, GT7 3, NO-INTERSECTION 43 (sum 97), matching T13L.
- Flips: 192/192 `(pin10, d1_doc_number, d2_doc_number)` conserved against both frozen flip tables (bidirectional); tagged by the parcel's class only; buyer/seller residence geography out of scope (defect ledger 4).

## Acceptance

- Independent verifier `verify_n2_corridor.py`: **INDEPENDENT-PASS CLEAN — 0 mismatches** (axis cell-by-cell independent rebuild plus all five re-cuts with bidirectional key conservation, bucket and band checks, EMPTY declarations).
- Determinism: two full builder passes produced byte-identical output shas (0 sha drift). Falsifier not triggered.
- Zero network fetches: no fetch/search tool event; chunk-log sha equal at gate and close.
- No corridor inference beyond the four declared classes; no captures, no memo edits, no N1 narrative claims.

## PINS reconciliation

- METERING: `T1 turns=42/70 proj=46` (turns = assistant turns measured in the persisted session at close-authoring time; peak below cap; no silent breach).
- READ-ORDERING: charge and all frozen input shas read/verified first; wave-manifest tail and close headers read before computation; no raw corpus loaded where an index answered the question; no source file re-read after its first use.
- BATCHING: sha checks, schema surveys and diagnostics batched into single shell calls; no turn spent on a lone `wc`/`sha`.
- WRITE-FIRST: skeleton `n2-summary.md` and `close-N2-corridor.md` written to disk before computation; sections completed in order; this completion marker written last.
- TIERING: flash tier; R-B3 facts-only.
- COST ACCOUNTING: session PERSISTED; `usage.costUsd` **42 records, sum $0.025947308** measured from the cmd-lane session jsonl at close-authoring time (not estimated).
- CONTINUATION: no cap death; no re-dispatch needed.

## Deliverables (sha256)

- `n2-corridor-axis.csv` — 5,133 rows — `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79`
- `n2-deeds-by-corridor.csv` — 841 rows — `662b2d1645f07eb6fb4669dd75e3d1b3a989c9d436b1b9c7d9b5f54aace55026`
- `n2-wrecking-by-corridor.csv` — 509 rows — `56ec6ad4b6aa2ade73d0b4a307c5556970be8556bba47e88781dcd34f15dca09`
- `n2-onsets-by-corridor.csv` — 600 rows — `f900fb9d4d2dbc47d8841ff196d6b54a8e99b3dea2ed1a02f49a67d7fd54e982`
- `n2-lag-by-corridor.csv` — 97 rows — `9ef9e92ec8c15d9699a6662c2057712a60d4a917764f37895c8d17fb7d0dee94`
- `n2-flips-by-corridor.csv` — 192 rows — `1852bbf76af56d040170a37f25ab4b3dd8c343cb9feaea012d8ce190fce068ea`
- `n2-summary.md` — 150 lines — `7e16fdc65b4c86c81791ea2ceb286953a42afbcc0fd38354c46cdf02d907cc3f`
- `build_n2_corridor.py` — `161effda00d5273bf2d505d8d2b9f811291ad54134612955142e92d255a76e64`
- `verify_n2_corridor.py` — `e1341cd37ba1ae0dc8deb36c11409082cce3292b240255bd7a1a41494286287d`

A ledger.md row and wave-manifest rows for every output are appended after this close is written.

DONE-N2
