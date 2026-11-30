# PANEL REVIEW PROMPT — CHARGE-ECOSYSTEM-RESEARCH-v1

You are a review-seat panelist. Read: deliverables/CHARGE-ECOSYSTEM-RESEARCH-v1.md
(same directory tree, repo root /home/greenknight/ward44-model). Context:
RESEARCH-PLAN-2026-11-29-INTERACTIVE-ECOSYSTEM.md is the plan of record.

Review the charge on FOUR axes. For each axis, verdict PASS or FINDINGS:

1. QUALITY ASSURANCE — are falsifiers two-sided, sha pins correct in form,
   terminal marker requirements mechanical, gates unambiguous?
2. TOKEN EFFICIENCY — are token budgets mechanically enforced in the charge
   text (turn caps, bounded deliverable formats), or merely hoped for?
   Propose specific mechanical enforcement lines if missing.
3. COST-EFFECTIVE PRACTICES — lane correctness, cap sanity vs. expected
   billing, dead-spend avoidance (precedent: 14 failed probes ~$0.015),
   any redundancy a cheaper mechanism could replace. Mechanically enforceable?
4. TOTALITY / BLAST RADIUS — does the charge encapsulate the totality of its
   potential? Missing work, missing inputs, missing outputs, dependencies on
   items the charge forgot (e.g. the folium delivery check, GitHub Pages
   hosting preference, second-model seat option)?

OUTPUT FORMAT (strict, no preamble, no praise):
Per axis: "AXIS n: PASS" or "AXIS n: FINDINGS" then numbered findings, each:
- FINDING: <one line>
- SEVERITY: BLOCKER|MAJOR|MINOR
- PATCH: <exact text to add/change in the charge, one line>
End with exactly: PANEL-REVIEW-COMPLETE
