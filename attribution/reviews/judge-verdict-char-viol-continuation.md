# JUDGE VERDICT CONTINUATION — CHARGE-ATTR-CAP-E13E14-CHAR-v1 + CHARGE-ATTR-SCOUT-VIOL-v1 (AMENDMENT-1 fold verification)

Date: 2026-11-25. Disk-only, no network. Continuation of
`attribution/reviews/judge-verdict-char-viol.md` (verdict
DISPATCH-READY-WITH-AMENDMENTS, 2026-11-25). Scope of this seat: verify the
eight AMENDMENT-1 folds landed verbatim and mutually consistent; no new disk
measurements beyond 5 spot-verifies of prior findings; then rule per charge.

## Hash pin (continuation-judge time)
Post-fold dispatch reference, pinned by the continuation order and verified
by sha256sum this seat:
- `attribution/captures/CHARGE-ATTR-CAP-E13E14-CHAR-v1.md` sha256
  `4d40a132aca6d7b413de9736aa4d922d20cc16a59ea74a59dfdc401cf0b6cb2c` — MATCH
- `attribution/scout/briefs/CHARGE-ATTR-SCOUT-VIOL-v1.md` sha256
  `3692143ca16794ff8c0020b0cbd058822059595dc7e3f8b3da64ae44156e4adb` — MATCH
Both differ from the prior verdict's judge-time pins (`fa591d0c…`,
`85323461…`) — expected: the files changed when the amendments were folded.
Those pre-fold pins are superseded; dispatch must pin the post-fold hashes
above.

## Spot-verify ledger (budget 5)
1. sha256 of both charge files vs the continuation order's pins — MATCH both
   (one measurement, both files).
2. `attribution/analysis/clark-characteristics/` resolves on disk —
   meta-x54s-btds.json present and carries the authoritative unprefixed
   columns (tax_year, year_built, building_sqft, num_apartments,
   repair_condition, site_desirability, construction_quality, renovation);
   meta-csik-bsws.json also present. Supports the A-SCHEMA delegation and the
   A-SKILREF repoint.
3. `query_census.txt` carries BOTH keypin trap forms on disk: the bare-14
   query (`14201040060000`, the silent-zero trap) and the dashed-17 query
   (`14-20-104-006-0000`, the working form). Supports A-SKILREF and
   independently evidences the keypin fact behind A-KEYPIN.
4. `verified/stage-5/R1-311.csv` Building Violation rows = 652 — exact match
   to the A-311BASE fold's figure.
5. `dossier-2e/slices/work/universe.json` = 5,137 distinct pin10 / 5,230 rows
   / 11 chunks (sizes read directly: 10×500 + 137) — exact match to the
   A-UNIV fold's figures.

Budget: 5/5 used. No other disk measurements taken this seat; fold checks
are textual comparisons of the two charge files against the prior verdict's
amendment text.

## Fold verification (one line per amendment)
- A-KEYPIN — FOLDED-VERIFIED — E14 spec §2 filter now
  `substring(replace(keypin,'-',''),1,10) IN (<chunk of 500 pin10s>)` with the
  A-KEYPIN tag and the unknown-column rationale verbatim; matches the
  amendment expression exactly; the dashed-17 trap prose and the composed
  filter no longer contradict.
- A-T1 — FOLDED-VERIFIED — "## Checkpoint blocks (AMENDMENT-1 A-T1)" carries
  every required element: per-chunk cadence; chunks done / cumulative rows /
  HTTP statuses / retries / target line count / `usage-turns:` /
  `usage-estimate:`; destination e13e14-close.md; burn-rate CAP-BREACH-STOP
  against cap 35. Verbatim against the amendment.
- A-SIZEGATE — FOLDED-VERIFIED — "## SIZE-GATE-STOP (AMENDMENT-1 A-SIZEGATE)"
  carries the bands verbatim (>20,000 E13 / >5,000 E14, "pin filter is not
  binding"), stop-at-count-stage, both figures, capture nothing; and defines
  the ROW-DELTA-STOP trigger (pagination total != recorded per-chunk count ->
  STOP, both figures verbatim, deliver nothing else, end) — ASCII-ized from
  the verdict's ≠/→, semantics identical. Closes the L2 vocabulary gap.
- A-UNIV — FOLDED-VERIFIED — universe line now 5,137 distinct pin10s / 5,230
  rows / 11 chunks with the A-UNIV note verbatim (5,133 = E1/SLICE-B
  source-observed; E13/E14 observed counts will differ and carry verbatim);
  figures confirmed on disk (spot-verify 5). NOTE: the multiplication sign is
  encoded as the literal escape `10\u00d7500` — a byte-level artifact of the
  fold tooling that parses to 10×500 + 137; no number or rule affected.
- A-SCHEMA — FOLDED-VERIFIED (variant, recorded) — the amendment said
  "replace the char_*/vacancy description with the actual columns (per
  meta-x54s-btds.json)"; the fold instead adds the A-SCHEMA rider declaring
  meta-x54s-btds.json the authoritative column list and the header-verbatim
  census the field record, retaining the old char_* prose explicitly
  subordinated to that authority. The protective intent (L1: the census is
  not second-guessed) is achieved, and the delegation resolves on disk
  (spot-verify 2). Variant noted, not a defect.
- A-SKILREF — FOLDED-VERIFIED — citation repointed verbatim to the on-disk
  evidence ("attribution/analysis/clark-characteristics/ metas +
  query_census.txt, which carry both dataset ids, field names, and the
  pin-format trap"); the repoint branch of the amendment (sha-pinning the
  absent skill-record file not needed); both targets resolve on disk
  (spot-verifies 2-3). No dangling citation remains.
- A-311BASE — FOLDED-VERIFIED — Purpose now carries the full correction
  verbatim: R1-311 DOES contain a Building Violation SR class, 652 ward-44
  rows / 24 months / rank 11; KNOWN BASELINE not a discovery; the scout ranks
  Buildings-department candidates AGAINST it; the Purpose still holds (no
  pinned retrieval source exists). The 652 figure confirmed on disk
  (spot-verify 4).
- A-READONLY — FOLDED-VERIFIED — SHARED RULES broadened verbatim:
  "count/limit-1 probes, group-by counts, and catalog metadata reads — all
  read-only", tagged A-READONLY, in the section where the defect lived;
  rules now align with scope §1 (group-by enumeration) and §2 (catalog
  metadata search). Note: the deliverables bullet still reads "Read-only
  probes (count + limit=1)" — it describes the scope §2 id-verification
  probes and does not re-impose the narrow rule; no seat-facing
  contradiction.

## Mutual consistency
- A-KEYPIN × trap prose: discovery-basis prose (dashed-17 keypin, bare-14
  silent zero) and the composed E14 filter now agree; both trap forms are
  independently evidenced in query_census.txt.
- A-SIZEGATE × A-KEYPIN: the size gate guards exactly the "filter not
  binding" failure the keypin bug would have produced; both present.
- A-SIZEGATE × acceptance vocabulary: ROW-DELTA-STOP remains a vocabulary
  token and is now defined — the vocabulary is fully specified.
- A-T1 × SHARED RULES: "write-first cadence after every chunk" unchanged; the
  checkpoint block names the file (e13e14-close.md, already a declared
  deliverable — no new writable target) and the fields; CAP-BREACH-STOP
  appears in both the checkpoint block and the vocabulary.
- A-UNIV × capture spec: the per-chunk EXPECTED-sum flow is untouched (the
  amendment's own premise); EXPECTED remains per-chunk measured.
- A-SCHEMA × deliverables: "header verbatim as the field record" appears in
  both the rider and the census deliverable.
- A-311BASE × Purpose: baseline acknowledgment and "no pinned retrieval
  source" coexist exactly as the amendment structured them.
- A-READONLY × scope: no tension remains between the rules and scope §1-§2.
- Cross-charge: the folds added no new writable targets on either side;
  outputs remain disjoint (capture: e13-*/e14-*, e13e14-chunk-log.csv,
  e13e14-close.md, e13e14-source-manifest.csv append; scout:
  manifest-candidates-VIOL.md, close-scout-VIOL.md).

## Verdict
All eight AMENDMENT-1 folds landed: the four required amendments (A-KEYPIN,
A-T1, A-SIZEGATE on the capture; A-311BASE on the scout) verbatim; the four
cosmetic/minor amendments folded with two benign variants recorded above
(A-SCHEMA authority-delegation rider instead of literal column-list
replacement; A-UNIV \u00d7 escape for ×). The variants preserve the
amendments' protective intent and introduce no new defects; no further
amendment round is warranted. The post-fold hashes pinned above are the
dispatch reference.

CHARGE-ATTR-CAP-E13E14-CHAR-v1: DISPATCH-READY
CHARGE-ATTR-SCOUT-VIOL-v1: DISPATCH-READY
