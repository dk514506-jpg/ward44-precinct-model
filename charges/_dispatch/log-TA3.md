DONE-TA3

Verdict at `attribution/reviews/verdict-TA3.md` (226 lines, 14 patch-ready amendments, JUDGE-COMPLETE last). Charge sha re-verified unchanged (`ae9971b2…77c12`) before and after; no charge edit, no sibling verdict read, no network fetch.

**Header verdict: SOUND-WITH-AMENDMENTS** — route is right, EFFICIENCY LAW is inverted in two load-bearing places.

The architect findings that matter most:

- **Diff-against-disk saves exactly 0 fetches.** The 318-record `e6-details` base is 318/318 `AGREEMENTS | Redevelopment` with **zero** Tunney/Lawson sponsorship and zero overlap vs E7-FILED, E7-SPONSORED, E7-ZONING. Net-new will be 100% — correct and expected, but the charge frames the diff as the saving, so the seat will misread the right answer as a failure (TA3-3).
- **EFFICIENCY LAW 2 has the field truth backwards.** `finalActionDate` *is* list-carried (9/49 non-null, null only when pending) while `sponsors[]` and `actions[]` are null 49/49. As written the charge forces a pointless detail per enacted row and demands a co-sponsor column that no list row can supply (TA3-4).
- **The filter is unnamed and it's a 2.8× swing** — filing-sponsor 130 vs sponsor-membership 367 — and the acceptance roster falsifier is unsatisfiable under the recall-safer route (third-party filing sponsors measured) (TA3-1).
- **The ≤60 budget self-adjusts from the measured count**, so it cannot fail; under a per-row detail requirement the Lawson leg alone (87 pending) breaches it (TA3-2).
- **ELMS re-files matters**: 2/8 of the Tunney probe (25%) are re-filings keyed by `legacyRecordNumber`. recordNumber-only dedup inflates the alderman's record — the precise output-quality harm the EFFICIENCY LAW forbids (TA3-5/TA3-12).
- **The declared zoning title patterns match 0/318 disk and 1/367 sponsored titles**, missing 5 of Lawson's 6 real zoning amendments, which are `matterCategory` "…| Title 17" (TA3-6).

Measured cost: 36 records, **$0.0859516** (session `0aa2b117-a97f-4b70-85f8-148de59123f9`, cmd/GOAT). 28/150 turns.
