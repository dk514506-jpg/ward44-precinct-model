# close-scout-B.md — CHARGE-ATTR-SCOUT-v1, seat SCOUT-B

**Seat:** SCOUT-B (deepseek-v4.1-flash, cap 36). **READ-ONLY scout.**
**Status:** COMPLETE. First run cap-hit after E6+E7 (both complete and written).
**This run resumed at E8**, appended E8 + E10 to the manifest incrementally, and
wrote this close. Prior E6/E7 sections were **not re-probed and not rewritten**.

**Probe date:** 2026-11-25 (session clock). Intermediates in /tmp only.
**Witness to scope:** no downloads, no captures, no API writes, no git writes,
no deletes, no dollar figures. Only files written:
`attribution/scout/manifest-candidates-B.md` (append) and this close file.

---

## Per-item status (4 items assigned: E6, E7, E8, E10 — 0 silent)

| item | verdict | one-line |
|---|---|---|
| **E6** TIF redevelopment agreements | **PROBED** | City Clerk eLMS Legislation API; 318 `AGREEMENTS \| Redevelopment` matters, 213/318 titles carry a street address; developer name in title; no PIN field (PDF-only) |
| **E7** Legistar official record | **PROBED** (via eLMS) | Legistar host **SCOUT-BLOCKED** (19-byte "Invalid parameters!" on every ASPX; WebAPI `chicago` client dead → 500); official record served by Clerk eLMS API: alderman `Lawson, Bennett R.` (personId 1628D550-…), 367 sponsored / 130 filed, 1,035 zoning matters, 19 committee seats |
| **E8** CRS deed/trust chains | **PROBED** | full session flow re-verified from cold start; PIN + trust routes work; `/Document/Detail` exposes grantor/grantee names + Trust# + PIN free; `dId`=base64(doc id), `hId`=opaque hash; paging column tokens named |
| **E10** Court dockets | **PROBED** (+ sub-item SCOUT-BLOCKED) | public host = `casesearch.cookcountyclerkofcourt.org` (F5 WAF; browser passes JS challenge); 8 modules; Civil form = division dropdown + CaseNumber/Name + **reCAPTCHA**; name-search execution blocked by CAPTCHA + WAF tarpit (3-attempt trail in manifest) |

### Gate-value notes for manifest assembly
- **E6/E7 are one source.** Legistar is retired for Chicago at the HTTP layer;
  the Clerk eLMS API (`api.chicityclerkelms.chicago.gov`) is the working official
  record and is **richer** (attachments with direct blob URLs, sponsor/body
  membership). Do **not** re-open a Legistar capture seat for Chicago.
- **E6 PIN joins are not API-doable** — PINs live only inside attachment PDFs;
  eLMS `search` tokenizes loosely (a PIN-shaped query returned 8,923 unrelated
  hits). Treat E6 as title/address-level; PIN-level is PDF-reading work.
- **E8 is the trust-opacity route.** `/Document/Detail` yields
  PIN ↔ grantor/grantee NAMES ↔ trust numbers with **no payment** (payment = images
  only). This is the only measured route through the trust layer.
- **E10 is captcha-gated for automation.** The public lane exists, but the Civil
  submit carries `g-recaptcha-response`; a capture seat cannot run name searches
  without solving CAPTCHA. Plan E10 as a **human/browser-assisted** lane, not bulk.
- **Policy flag (E8):** `crs.cookcountyclerkil.gov/robots.txt` sets
  `Content-Signal: ai-train=no,use=reference` and **Disallow:/ for named AI
  crawlers (ClaudeBot, CCBot, Google-Extended, …)** while `User-agent: *` is
  `Allow: /`. A capture charge must record this and run a modest sequential
  client (≤1 req/s). Usage-policy constraint, not an auth wall.

---

## AMBIGUITIES

- **B-1 (E6):** developer/vendor name has **no schema field** — it is parsed from
  free-text `title` (318/318 have a title; 213/318 have a street address). The
  parse recipe is a convenience, not a guarantee. PIN presence in PDFs unmeasured.
- **B-2 (E6/E7):** attachment links are Azure blob URLs (`occprodstoragev1…
  /matterattachmentspublic/{guid}.pdf`, anonymous, HEAD 200 `application/pdf`).
  Metadata is free; **PDF text/PIN extraction is out of scout scope** and would be
  the capture seat's download phase.
- **B-3 (E7):** `sponsorType` on this install is only ever `Sponsor`; a
  `Co-Sponsor` probe returned 0 corpus-wide. Hence "sponsored" = 367
  (sponsors-collection), "filed" = 130 (`filingSponsorId`). If the install later
  adds co-sponsor rows, the 367 is a floor, not a ceiling.
- **B-4 (E8):** same PIN → **5** documents on `/Search/Result` (FullSearch) vs
  **7** on `/Search/ResultByPin`. Site guidance ("for best search results …
  retrieve recordings by PIN") makes **ResultByPin authoritative**; the cause of
  the difference (primary-slot vs any-slot indexing) is unverified.
- **B-5 (E8):** `hId` lifetime / session binding unmeasured (worked within one
  jar). Assume harvest-and-use must stay in one session.
- **B-6 (E8):** no rate-limit headers exist to read; cadence policy is inferred
  from robots.txt + Cloudflare behavior, not from a published limit.
- **B-7 (E10):** the Civil **Name-search field set was never rendered** (postback
  requires a WAF-cleared session; CDP headless failed the challenge). Whether a
  **business/organization name** field exists is the deciding fact for
  LLC-string search and is **unmeasured**.
- **B-8 (E10):** **party-name display in results unverified** — no search was
  executed (reCAPTCHA gate). Do not assert party-name exposure until one
  human/browser lookup is run.
- **B-9 (E10):** CCC Portal is restricted to justice partners/Illinois-licensed
  attorneys (measured registration notice) — **not** a public alternative lane.

---

## HANDOFF

### Files
- `attribution/scout/manifest-candidates-B.md`
  sha256 **03e5f847006337e898dadccbd735856359035031a6c0aea46d4224a01a4b913f**
  (469 lines; sections E6, E7, E8, E10; every item ends in a three-way verdict;
  S-A4 access paths present per item)
- `attribution/scout/close-scout-B.md` — this file

### Item census
- Assigned: **4** (E6, E7, E8, E10).
- Written with verdicts: **4** / silent skips: **0**.
- PROBED (headline): **4** (E7 resolved via eLMS, with Legistar host
  SCOUT-BLOCKED as a documented sub-finding; E10 carries one SCOUT-BLOCKED
  sub-item: name-search execution).
- DECLARED-GAP: **0** for this seat (E9/E11 belong to other seats).
- Bounded-attempt compliance: E10 sub-item stopped at 3 (trail in manifest);
  CRS/E6/E7 were not blocked and did not need the cap.

### Reproduce-a-probe pointers (no rediscovery)
- E6/E7: `GET https://api.chicityclerkelms.chicago.gov/swagger.json` → spec;
  `/matter`, `/person`, `/body`, `/search`, `/export/matter`. No auth.
- E8: recipe block at the end of the E8 section (jar + `__RequestVerificationToken`
  + exact `submitButton` values; then `/Search/ResultByPin` → `/Document/Detail`).
- E10: browser-only (F5 JS challenge); field names in the E10 section; reCAPTCHA
  on submit. Throttle hard — the host tarpits.

### Seat line
SCOUT-B: **COMPLETE**, pending orchestrator gate (gate runs after all seats exit).
