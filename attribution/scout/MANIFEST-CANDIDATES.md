# MANIFEST-CANDIDATES — attribution scout (CHARGE-ATTR-SCOUT-v1)

Assembled by the orchestrator (Silvey) at gate, 2026-11-25, from the three
seat manifests + closes (all gated at disk: 11/11 items verdicted, none
silent; each seat confined to its stage). Seat manifests are the evidence of
record; this file is the synthesis + capture-priority ranking.

| seat | manifest sha256 |
|---|---|
| A | 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca |
| B | 03e5f847 (full sha in close-scout-B.md) |
| C | 2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d |

## Verdict census (11 items)
E1 PROBED | E2 PROBED | E3 PROBED | E4 DECLARED-GAP | E5 PROBED |
E6 PROBED | E7 PROBED | E8 PROBED | E9 composite (a BLOCKED / b PROBED /
c PROBED) | E10 PROBED w/ name-search sub-item BLOCKED | E11 composite
(3 feeds PROBED, Crain's BLOCKED)

## TIER 1 — high-value, cheap capture (recommend first)
- E1 MAILING-ADDRESS SUPPLEMENT — 3723-97qp @ datacatalog.cookcountyil.gov
  (county portal, unauthenticated; captured before). Full mailing STREET
  address columns exist (mail_address_full/city/state/zip + owner_*). Select
  list named in manifest-A. UPGRADES address-level clustering over the
  5,133-pin universe; same $select/substring(pin,1,10) chunk pattern as
  SLICE-B. Estimate: modest (457K rows).
- E2 LOBBYIST GIFTS — p9p7-vfqc @ data.cityofchicago.org, verified on-host
  w/ field list (employer/recipient/amount/date). Small; a distinct
  organized-money evidence class keyed to committee names.
- E11 NEWS FEEDS — Block Club (RSS), Sun-Times (Atom), Connect CRE (RSS)
  all live + fresh; route through blogwatcher. Crain's feed paths 404
  (blocked w/ trail).

## TIER 2 — verified, sized
- E3 BACP LICENSES — uupf-x98q @ data.cityofchicago.org, ~52,998 active
  rows, ward column, legal_name/DBA/address fields. NO officer columns
  (registry-proxy limitation settled). Links individuals to entities at
  addresses.
- E5 BUILDING PERMITS (full) — ydr8-5enu, 853,832 rows county-wide,
  contact role/name fields. SIZE GATE ~0.3-0.4GB name-bearing: capture
  MUST be ward-filtered or column-sliced (manifest-A names the fields);
  we hold the 2,010-row wrecking/demolition slice for reference.
- E6 TIF REDEVELOPMENT AGREEMENTS — access path = City Clerk eLMS
  Legislation API (manifest-B carries the exact calls; developer/vendor
  name fields + PIN/address references).
- E7 LEGISTAR OFFICIAL RECORD — PROBED via eLMS Legislation API (Legistar
  proper is the harder surface; the API path is the working lane).
  Introduced-legislation + zoning docket + committee memberships.

## TIER 3 — verified but special-handling
- E8 CRS DEED/TRUST CHAINS — full cookie-jar + __RequestVerificationToken
  recipe documented (FullSearch/AddressSearch -> ResultByPin; trust lane
  via collapse7; /Document/Detail exposes grantor/grantee, trust numbers,
  PIN free — payment is images only). Cadence-limited, targeted per-PIN
  queries only. THE route through trust opacity. Note 5-vs-7 doc-count
  discrepancy recorded as ambiguity.
- E9(b) OPENCORPORATES — API verified; officers/UBO schema capability yes;
  free tier 200 req/month = TARGETED entity list only (tens of entities,
  not bulk). IL officer-record coverage UNMEASURED (mirror rule).
- E10 COURT DOCKETS — public host is WAF'd but passes in a real browser;
  name search sits behind reCAPTCHA + tarpit (3 attempts, blocked).
  Mechanically infeasible for bulk; manual/session-only lane.

## GAPS / BLOCKED
- E4 ZONING DOCKETS — DECLARED-GAP on the data portal (only boundary
  layers; nifi-zqag lacks petitioner/PIN/status). The channel lives in
  E7's Legistar path instead.
- E9(a) IL SOS — blocked (504s this pass; prior 403 record stands as the
  declared gap). Registry lane = OpenCorporates targeted + BACP proxy.

## Recommended capture order (pending principal's order)
1. E1 (unlocks address-level clustering — highest structural value)
2. E2 + E11 (small, immediate)
3. E3 + E6 + E7 (verified access paths, modest sizes)
4. E5 (size-gated: ward-filtered capture spec needed first)
5. E8 targeted (post-capture, per-PIN for cluster disambiguation only)
6. E9(b) targeted (post-capture, for named shell entities only)
