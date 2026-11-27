# T13-L delta note — what changes in MEMO-T13M §E2/E3 if re-run on these numbers

status: PROPOSAL ONLY — the memo is NOT edited. Amendment is a separate
principal-gated step. This note reports count/lag facts only.

basis: placed-wrecking set = 3 token-placed + 509 bridge-placed wrecking
permits (`t13r-placed-wrecking-address-bridge.csv` + the token-placed rows
of `permits-ward44-v2.csv`) = 512 permits over 469 distinct pin10.
E19 sets: FIRST-YES-PIN (600 pins) and TRANSITION (97 rows over 95 pins,
59 pin-year events). Join rows: 97 distinct pins intersecting either set,
372 non-intersecting placed pins counted as the denominator.

## Measured quantities now available to §E3 (currently OPEN)

E3 was OPEN because no signed wrecking→transition lag existed in the gated
tables. On the same gated inputs, the lag is now measured per pin
(`t13l-pin-join.csv`; lag = renovation event year − earliest wrecking year):

| set | n (distinct pins) | median | min | max | lag ≤ 0 | lag 1–3 | lag 4–7 | lag > 7 |
|---|---|---|---|---|---|---|---|---|
| FIRST-YES | 54 | -14.5 | -27 | 17 | 51 (0.944444) | 0 | 0 | 3 (0.055556) |
| TRANSITION | 58 | 1 | -24 | 19 | 2 (0.034483) | 46 (0.793103) | 7 (0.120690) | 3 (0.051724) |

Precedence readout (`t13l-precedence-census.csv`, lag > 0 = wrecking before
the E19 event):
- FIRST-YES set: 3 of 54 pins have lag > 0; 51 of 54 have lag ≤ 0.
- TRANSITION set: 56 of 58 pins have lag > 0; 2 of 58 have lag ≤ 0.
- lag = 0: 0 pins in either set (year-only resolution; see caveat).

## Measured quantities now available to §E2 (directional precedence OPEN)

§E2 reported crossings as pin-membership (59/97 transition pin-year events;
54/600 first-yes pins). These are re-derivable from the same join:
- TRANSITION: 58 distinct placed pins; 59 pin-year events (one placed pin
  carries two change years — pin 1429202004 / 1429204037 are the two
  multi-row transition pins, of which one intersects the placed set). This
  is the 59 vs 58 reconciliation against T13F's year-indexed contrast.
- FIRST-YES: 54 of 600 pins intersect the placed-wrecking set.
The new content is signed order per pin, not membership.

## Sensitivity columns (declared, never swapped silently)

`t13l-pin-join.csv` carries, alongside the primary (earliest wrecking year):
- `lag_*_latest_wrecking` — latest wrecking year per pin instead of earliest.
- `lag_transition_latest_transition` — latest change_year on multi-transition pins.
Distribution rows `SENS-*` in `t13l-lag-distribution.csv`:
- FIRST-YES latest-wrecking: median -14.5, ≤0 51, 1–3 0, 4–7 0, >7 3.
- TRANSITION latest-wrecking: median 1, ≤0 2, 1–3 47, 4–7 7, >7 2.
- TRANSITION latest-transition: median 1, ≤0 2, 1–3 46, 4–7 7, >7 3.

## Guards that must travel with any re-run

- [SS] situs-snapshot caveat on 509/512 placed permits (bridge rows); the
  tag is carried per row in `situs_snapshot`. Year-of-address is NOT asserted.
- YEAR-ONLY resolution: lag 0 is not same-day; tables must not be read at
  finer grain. No lag in either set is 0, so this does not bind the readout
  above, but the grain limit stands.
- Multi-wrecking pins: 40 of 469 placed pins carry >1 wrecking permit (max
  4); earliest year is primary, latest is the sensitivity column.
- Both E19 event types are reported separately; they are never averaged.

## What a re-run of §E2/E3 would inherit

If the principal authorizes an amendment, §E3's OPEN could be replaced by the
signed distribution above (it is no longer an unmeasured gap), and §E2's
directional-precedence OPEN could be replaced by the per-set lag > 0 / ≤ 0
counts. Both replacements are amendments to an inference-grade memo and are
out of scope for this seat; no text in
`attribution/memos/MEMO-T13M-demolition-readout.md` is changed here.
