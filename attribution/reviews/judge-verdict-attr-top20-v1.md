# Judge Verdict — CHARGE-ATTR-TOP20-REDUCTIONS-v1

charge_path: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-TOP20-REDUCTIONS-v1.md
judge_brief_path: /home/greenknight/ward44-model/attribution/reviews/brief-judge-top20-v1.md
close_report_path: /home/greenknight/ward44-model/attribution/behavior/close-report-attr-behavior.md
verdict: DISPATCH-READY-WITH-AMENDMENTS

## L1 ACCEPTANCE INTEGRITY

status: PASS

A1: workable. Both frozen inputs are pinned with sha256; the close will
re-verify. A1 falsifier "recomputed sha differs" is executable.

A2: workable. R1 "Take rows 1-20" plus tie-break by owner_name ASC byte order
makes exactly 20 primary rows deterministic even if a tie crosses the 20/21
boundary.

A3: verified and reproducible from the frozen table alone. Disk spot-verify:
- dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv contains 39,209
  data rows (measurement: 39,209).
- Maximum of `reduction_mailed_to_certified_dollars` = 243,968,125.00
  (measurement: max float 243968125.0).
- Top-ranked owner by the rule is "CLARK APTS LLC" with that value.
The gate can recompute the column MAX independently and compare to the #1
row; falsifier is direct.

A4-A7: falsifiers are direct (byte-match, named-sibling lookup, grep-list hit,
block presence). All A-items carry workable falsifiers.

## L2 METHOD MECHANICALITY

status: PASS with amendment required

R3: The five-column byte-identity rule is fully specified inline, but the charge
cites attribution/behavior/close-report-attr-behavior.md as the source of the
"co-owner-cluster-in-disguise signature". The close report does not contain
any section describing such a signature (grep for "co-owner", "cluster",
"signature" returns 0 matches in the file). The signature is sound as a
mechanical heuristic because the five columns are explicit, but the provenance
sentence in CHARGE line 55 ("the co-owner-cluster-in-disguise signature from
close-report-attr-behavior.md") should be removed or corrected.

R5: The street-pattern screen is a non-exclusionary note ("No name is altered or
excluded"). The pattern "<N> <DIRECTION> <STREET> ..." is sufficient for a
mechanical regex screen; because it only adds a flag column, judgment in
tuning the regex does not affect the ranking.

R1/R2/R4/R6: No judgment calls; full-universe sort, literal column pass-through,
lexicographic collapse, and a single falsifiable WHERE-clause check.

## L3 BOUNDARY

status: PASS

The charge stays within the per-owner frozen table and explicitly lists
re-aggregation from the decision capture, per-parcel work, and address-level
clustering as NON-GOALS (CHARGE lines 99-101). R5 is an in-name string pattern
screen, not address clustering; the top-20 is full-universe with no filter
beyond the ranking.

owner_year.csv is declared as a frozen input but is not actually consumed by
R1-R6 as written; this is not scope creep, only a harmless unused input.

## L4 DATA SAFETY

status: PASS

The charge requires "facts only" (CHARGE line 27) and inherits the 14-term
grep list from CHARGE-ATTR-APPEAL-BEHAVIOR-v2 (attribution/CHARGE-ATTR-APPEAL-
BEHAVIOR-v2.md lines 58-61). The deliverables are numeric CSVs plus a
constraints block; no characterization language is introduced. The inherited
zero-hit list is adequate for this analysis.

## L5 EXECUTABILITY

status: PASS

The work is: sha-verify two CSVs, sort one table, compute five-column identity
clusters, apply a regex street-name note, and write two CSVs plus a close
markdown. 12 turns is realistic; the cap is not tight.

## OVERALL VERDICT

DISPATCH-READY-WITH-AMENDMENTS. The charge is mechanically executable and
properly scoped. The only required amendment is to remove or correct the R3
provenance citation to close-report-attr-behavior.md, which does not contain
the cited signature.

JUDGE VERDICT COMPLETE
