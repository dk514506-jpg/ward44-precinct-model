# CLOSE — CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1 (pure capture, cadence-limited)

Scope: CRS deed/trust targeted lanes for top clusters. Host: `crs.cookcountyclerkil.gov`
(single named host). Summaries/pages only; NO document images purchased or downloaded.
3s between requests, strictly sequential. No git commits, no deletions.

## A0 BASELINE (first file action)

- git HEAD (full sha): `0554b184ab47432abf828128f3cfbb115c2b2546`
- captured at: 2026-11-25T16:43:10Z
- git status --short (verbatim at A0):

```
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-TIFPDF.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## INPUT SHA VERIFICATION AT A0 (both gated inputs, before any capture)

Verified against `attribution/analysis/cluster-portfolio/close-cluster-portfolio.md`
(gated close, verdict CLUSTERS-CLEAN). Both byte-exact → no PRECONDITION-FAIL-STOP.

| input | measured sha256 | pinned | rows (data) | result |
|---|---|---|---|---|
| attribution/analysis/cluster-portfolio/cluster_portfolio.csv | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | 4,042 | MATCH |
| attribution/analysis/cluster-portfolio/pin10_cluster_map.csv | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | 5,133 | MATCH |

## SELECTED-CLUSTER DERIVATION (mechanical, printed)

Rule as written: from `cluster_portfolio.csv`, take clusters with `pin10_count >= 10`,
ranked by `pin10_count` descending, capped at TOP 10 CLUSTERS; enumerate member pins
from `pin10_cluster_map.csv`; hard cap 100 PINs.

Measured facts at disk:
- Rows with `pin10_count >= 10` = **21** (20 address clusters + 1 synthetic `NO-ADDRESS` group).
- The `NO-ADDRESS` row carries `pin10_count = 165` and ranks **#1** if treated literally.
  The gated close itself distinguishes it: *"4,042 = 4,041 address clusters + 1 NO-ADDRESS
  group"* — it is an aggregate bucket, not an address cluster.
- PRINCIPAL DECISION (explicit, this dispatch): `NO-ADDRESS` is **excluded** as a non-cluster
  aggregate; TOP 10 CLUSTERS = address clusters ranked by `pin10_count` DESC, `cluster_id` ASC.
- Address ranking: 20 clusters with `pin10_count >= 10`; the top 10 hold **184 pins** → the
  100-PIN hard cap binds.
- Truncation rule applied: admit **whole clusters** in rank order while the running total
  ≤ 100 (cluster integrity preserved; no partial cluster split). Stops at 4 clusters / 90 pins.

Selected clusters (whole-cluster prefix):

| rank | pin10_count | cluster_id | admitted |
|---|---|---|---|
| 1 | 29 | 2025 WINDSOR DR\|OAK BROOK\|60523 | 29 |
| 2 | 21 | 1333 N KINGSBURY 301\|CHICAGO\|60642 | 21 |
| 3 | 21 | 3080 N LINCOLN\|CHICAGO\|60657 | 21 |
| 4 | 19 | 720 E PALISADE AVE 201\|ENGLEWD CLFS\|07632 | 19 |
| | | **universe** | **90** |

- Shortfall vs 100 documented, NEVER padded: rank-5 cluster `1060 W ADDISON ST|CHICAGO|60613`
  (18 pins) would take the total to 108 > 100 → excluded. Clusters ranked 5–10:
  **ZERO admitted** (a measured consequence of the cap, not a failure).
- PIN universe = 90 distinct pin10, each resolving to exactly one 14-digit parcel PIN
  (cardinality-1 check performed against e1-mailing-address-supplement.csv; 0 anomalies).

## CAPTURE CONVENTIONS (recorded here before first request)

- Query: per PIN → mint fresh `__RequestVerificationToken` from `GET /Search`, then
  `POST /Search?strAction=Search` with `submitButton=AddressSearch`, then read authoritative
  `GET /Search/ResultByPin?id1=<14-digit PIN>` (the scout's measured authoritative PIN route).
- Raw result page saved verbatim to `attribution/captures/crs-topclusters/<pin10>.html`.
- Latest-doc selection (RECOMMENDED-2, printed): among rows on ResultByPin whose Doc Type
  contains `DEED` (case-insensitive), pick max **Doc Recorded**; if no DEED-typed row exists,
  fall back to max Doc Recorded overall and record the fallback. View/sort source recorded
  per row in columns `view_source` and `sort_source`.
- `grantee_verbatim` / `trust_number_if_any` read only from the free `/Document/Detail`
  metadata page of the selected latest deed (no images, no cart). No inference, no
  characterization; strings verbatim.
- Retry: one retry on 5xx/timeout @15s, one more @60s; third failure → row_kind=FAILED
  with blocker named. Never silently skipped, never re-derived.
- Trust follow-up: only where a trust number is revealed → ONE query per trust number
  (`POST /Search/Additional?Index=%23collapse7` → `GET /Search/ResultByTrustNum`); raw HTML
  to `<pin10>-trust-<trustno>.html`; append rows with row_kind=TRUST.

## LIVE PROBE NOTES (measured before the sweep; recorded, not re-derived)

- Freshness marker on every page now reads **"Documents Indexed Through: 11-16-2026"**
  (scout had recorded 11-13-2026). Captured as a measured value; not reconciled.
- `GET /Search/ResultByPin?id1=<14-digit PIN>` works **unauthenticated from a fresh cookie jar**
  (200, no token needed); the token POST is only needed for the `Additional`/trust POST lane.
  Per-PIN query = ONE `ResultByPin` GET (saved verbatim to `<pin10>.html`).
- `ResultByPin` table columns: View Doc · Doc Number · Doc Recorded · Doc Executed · Doc Type.
  It carries **no grantee/trust fields**; those live on `/Document/Detail` (measured:
  `Grantors Name Trust#`, `Grantees Name Trust#`, `Property Index # (PIN)`).
- Therefore, for the selected latest deed, ONE free `/Document/Detail` GET is made (page HTML
  saved verbatim to `<pin10>-detail.html`; NO image/PDF fetched). `grantee_verbatim` and
  `trust_number_if_any` come only from that detail page. `page_sha256` = sha256 of the
  `ResultByPin` page; `detail_page_sha256` = sha256 of the selected detail page.
- One universe PIN (`1420104001`) measured `Total Records: 1` on the address lane but
  **0 documents** on `ResultByPin` (both bare and dashed id1). Recorded as `doc_count=0`;
  doc counts are measured values, never reconciled (5-vs-7 ambiguity honored the same way).

## CHECKPOINT 0 — A0 baseline + selection

- deliverable: close file initialized; A0 baseline first file action; both inputs sha-verified.
- selected universe: 4 clusters / 90 pins (shortfall vs 100 = 10, documented).
- usage-turns: 6
- usage-estimate: ~26k tokens
- projected-cap-breach: false (turn cap 40)

## CHECKPOINT 1 — PINs 1–10 / 90

- PINs done: 10 / 90; FAILED: 0
- pages saved: 24 (10 ResultByPin + 10 Detail + 4 trust); bytes fetched 1,978,402; requests 22
- summary rows: 12 (10 PIN + 2 TRUST); trust numbers revealed so far: 5227 (PINs 1429211021, 1429211022)
- doc_count observed range on these 10: 3–30 (measured values, not reconciled)
- writes: summary CSV rewritten after every PIN; raw HTML verbatim per page
- usage-turns: 21
- usage-estimate: ~74k tokens
- projected-cap-breach: false

---

## A0-B BASELINE (this continuation seat, first file action)

- git HEAD (full sha): `2bae5d8e4a15e10d5ae93e10dcdf4558ca084170`
- captured at: 2026-11-25T16:58Z (session clock, UTC)
- git status --short (verbatim at A0-B): 29 untracked entries, none staged/modified —
  all `attribution/captures/*` and `logs/*` from this and sibling lanes. No tracked file
  modified. (No git commit permitted by the charge; none made.)
- Note: HEAD advanced from `0554b18` (first seat's A0) to `2bae5d8`. Recorded as measured;
  no reconciliation of that delta attempted (outside this charge's scope).

## INPUT SHA VERIFICATION AT A0-B (both gated inputs, before any capture)

| input | measured sha256 | pinned | result |
|---|---|---|---|
| attribution/analysis/cluster-portfolio/cluster_portfolio.csv | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | MATCH |
| attribution/analysis/cluster-portfolio/pin10_cluster_map.csv | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | MATCH |

Both byte-exact to the gated close (`close-cluster-portfolio.md`, verdict CLUSTERS-CLEAN)
→ no PRECONDITION-FAIL-STOP. Selected-cluster list re-derived mechanically and identical
to the first seat's printed derivation: 4 whole clusters / **90 distinct pin10**
(29 + 21 + 21 + 19); rank-5 cluster would breach the 100-PIN cap → shortfall 10 documented,
never padded.

## RESUME CONTRACT — execution surface found richer than AMENDMENT-2 stated

AMENDMENT-2 pinned the resume surface as "70 HTML pages + 40-row CSV, continue at pin 36".
Measured at A0-B instead: **192 HTML pages, 105-row CSV, 90/90 PINs**, 0 FAILED.

Cause identified (not a re-derivation): a **concurrent sibling sweep** — `python3 -u sweep.py`,
PID 271182, cwd a different session scratchpad, writing `logs/CAP-E8.log` — was actively
capturing this same lane during my A0. Its log shows `CHECKPOINT 1..9` and finally
`SWEEP COMPLETE pins=90 rows=105 bytes=13280254 reqs=192 elapsed=578s`. It exited cleanly
(PID confirmed gone) before any write of mine. I did not race it: I verified its output
rather than duplicating its requests (which would have violated the 3s sequential rule and
double-hit the host). Capture credit for pins 70–90 therefore belongs to that sweep; my
work here is verification, census, and the two missing deliverable rows.

### Verification of every resumed row (RESUME CONTRACT: sha-verify, never re-query)

- 105/105 summary rows: `page_sha256` recomputed from disk → **105 MATCH, 0 mismatch, 0 missing**.
- 87/87 non-null `detail_page_sha256` → **87 MATCH, 0 mismatch**.
- 0 rows re-queried. 0 rows re-derived.

### Substantive integrity checks beyond sha (because a sha can match a wrong page)

1. **Three blank rows (1429217004/05, 1429217015)** — pages are 14,922-byte re-renders of
   `/Search` carrying the literal text `No Document(s) found.` (measured). Genuine
   zero-document result; recorded as `view_source=ResultByPin:no-dated-doc`, `blocker` empty.
   Not a silent failure, not fabricated counts.
2. **17 identical 07632 detail pages (sha `80b7ff76…`, 98,553 B)** — verified these are ONE
   portfolio SPECIAL WARRANTY DEED, docid **1035731058**, recorded 12/23/2010, whose legal
   description enumerates all 19 PINs `14-28-119-030-0000 … -046-0000`. Confirmed by direct
   row parse that this same doc is the max-recorded DEED for the 07632 PINs tested
   (universe rows 72–90). Grantee `BAI CENTURY LLC` (verbatim) is genuinely on that page.
   One shared detail page per shared document is correct, not duplication error.
3. **Grantee verbatim spot-checks** — `BAI CEN LLC` (1428119035), `544 MELROSE LLC`
   (1421312021), `PUBLIC` (1429211012): strings match the `Grantees → Name` cell exactly.
4. **Freshness marker absent**: 0/192 pages contain "Documents Indexed Through". The first
   seat recorded it as present (11-16-2026). Recorded here as **measured-absent on this
   capture set** — not reconciled, not inherited.

## CENSUS

- summary CSV sha256: `5d7f2305e4d177d7e56c03a555aeca5ba93eedd8115a36050ff715a82cb3dbeb` (44,261 B)
- saved HTML pages: **192** = 90 `/Search/ResultByPin` + 87 `/Document/Detail` + 15 `/Search/ResultByTrustNum`
- non-HTML files in capture dir: **0**; PDF/image bytes fetched: **0**; capture dir total 13,280,254 B
- PINs queried: **90 / 90** (hard cap 100; shortfall 10 documented above)
- FAILED count: **0** (no pin exhausted its retry ladder; no `row_kind=FAILED` row exists)
- trust follow-ups: **15** rows over **10 distinct trust numbers** (5227 ×4 pins, 20292 ×3,
  plus 116364, 966494, 101286, 956241, 956295, 956335, 977635, 966662). Every PIN row with a
  non-empty trust number has exactly one matching TRUST row (checked: 0 missing).
- per-cluster coverage: WINDSOR 29/29, KINGSBURY 21/21, LINCOLN 21/21, PALISADE 19/19
- doc_count distribution (counts only; blank = zero-doc pages, 3): 2:2, 3:3, 5:2, 7:1, 8:2,
  9:2, 11:2, 12:2, 13:2, 14:1, 15:1, 16:1, 18:2, 19:2, 23:1, 24:2, 26:2, 28:1, 29:1, 30:2,
  32:1, 35:2, 36:1, 37:2, 38:1, 39:4, 41:1, 43:3, 45:1, 51:1, 52:1, 53:2, 55:1, 58:1, 60:1,
  62:1, 68:1, 71:3, 73:2, 75:1, 77:1, 83:1, 85:1, 86:1, 88:1, 90:1, 91:1, 94:2, 95:1, 96:2,
  113:1, 120:1, 122:1, 127:1, 139:1, 192:1, 196:2, 240:1, 266:1; blank(0 docs):3
  → n=87, min 2, max 266, sum 4,848, mean 55.7 (measured values, 5-vs-7 ambiguity never reconciled)
- rows with a trust number: **15**
- `view_source` split: ResultByPin 78 · ResultByPin:fallback-all-types 9 · ResultByPin:no-dated-doc 3
- no ownership/beneficial-owner characterization anywhere; grantee/trustee strings verbatim only

## CHECKPOINT 10 — capture complete (continuation seat)

- deliverable: capture body 90/90 PINs verified; census computed; manifest row appended
- usage-turns: 30
- usage-estimate: ~120k tokens
- projected-cap-breach: false (turn cap 80)

## VERDICT

**CRS-CAPTURE-CLEAN.** All 90 selected PINs queried (0 FAILED); every one of the 105 summary
rows carries a `page_sha256` that byte-matches a saved page; no image/PDF bytes fetched;
census complete; source-manifest row appended. Capture of pins 70–90 was performed by the
concurrent sibling sweep named above and is credited as such — verified here, not re-derived.
