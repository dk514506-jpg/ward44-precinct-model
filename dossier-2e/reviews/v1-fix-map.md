# v1 → v2 fix map — CHARGE-2E-DONOR-DOSSIER
Judge: tencent/hy4-flash (OpenRouter), verdict NOT-CONFORMANT, 2026-11-24.
Orchestrator machine-verified the judge's factual claims at disk before amending.

| # | Sev | Disposition |
|---|-----|-------------|
| 1 | BLOCKER | FIXED — read_only_inputs repointed: stage-8 parcel data = tables/w44_parcels_stage8.csv (verified 5,231 lines incl. header); no verified/stage-8 exists. Plan §1 corrected likewise. |
| 2 | BLOCKER | FIXED — stage: and all write rules repointed to /home/greenknight/ward44-model/dossier-2e/; git ownership stated (seat never runs git, orchestrator commits). Plan §5 corrected. |
| 3 | BLOCKER | FIXED — A7 rewritten as a provenance gate: bulk census in tables/ is allowed; the requirement is every row's source ref resolves to a manifest capture or dated URL, and non-cited third-party donor data is not copied into committed artifacts. |
| 4 | BLOCKER | FIXED — dossier gains a mandatory RESOLUTIONS section (Peak, JBJ, every ABSENT-DECLARED entity) + mandatory tier-2 appendix; A6 amended to require both even when empty; A3 requires the dossier paragraph, not just the roster row. |
| 5 | MAJOR | FIXED — new G0 SOURCE MANIFEST LOCK artifact (source_manifest.csv: endpoint/query/fields/timestamp/sha) + A9 gate (manifest precedes captures; no capture outside it). |
| 6 | MAJOR | FIXED — roster declared the canonical variant table; A4 falsifier re-anchored: orchestrator re-runs the seat's printed join code against manifest-locked captures. |
| 7 | MAJOR | FIXED — A1 rewritten: census rows carry census_basis PRIMARY|FALLBACK; fallback reconciles against the fallback's own published totals; unreconcilable fallback = declared gap. |
| 8 | MAJOR | FIXED — G1 flag rule made mechanical (enumerated token list + LOBBYIST-GIFT source kind); client-relationship inference explicitly forbidden. |
| 9 | MINOR | FIXED — A6 grep list expanded (upscale, displac, speculat, patronage, shady, scheme, tied to, linked to, bought the alderman, capture) + quoted-verbatim carve-out. |
| 10 | MINOR | FIXED — A5 gains the 403/bot-block branch: UNVERIFIED-RESOLUTION + curl transcript + demotion to tier-2. |
| 11 | MINOR | FIXED — A3 absence trail minimums (>=3 sources, >=5 string variants, query date); close report path + schema defined (G6: dossier-2e/close-report-2e.md). |
| 12 | MINOR | FIXED — related_plan path corrected. |
| M1-M8 (WHAT IS MISSING) | — | Covered: M1=G0/A9, M2=G6, M3=RESOLUTIONS schema, M4=roster-as-variant-authority, M5=git ownership stated, M6=tier-2 appendix rendering rule, M7=p9p7 unreachability handled in A1/G1 fallback logic, M8=SUPERSEDED BY MEASUREMENT: R5/R6/R3 carry no owner strings at all (headers verified 2026-11-24) — the charge no longer claims an ownership-string join against verified data; attribution routes through NEW retrieval S6 (permit applicant fields), deeds optional/declared gap (D5). This is a stronger correction than the judge's fix: the v1 join was unexecutable, not merely unmapped. |

New measure introduced post-review: verified files carry NO owner/applicant
columns (R5/R6/R3 headers checked at disk). Reflected in charge front matter
(measured_constraints), plan §1/§3/S5/S6, and defect D5.
