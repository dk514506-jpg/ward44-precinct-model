# REPRESENTATIONS — SEAT [REDACTED] (DECISION-THEORETIC LENS)

INTENDED: PROGRAM, GAME, MECHANISM, DISTRIBUTION

Lane/billing: opencode lane via OpenRouter, model deepseek/deepseek-v4.1-flash
("1017" variant live-resolved at dispatch). Not commandcode/GOAT, not Nous, not
Xiaomi local CLI.

Gate A: CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md sha256 =
4f108e241668327ddbb2350cfcec6ebdd94380bfff7562651fc4fed3a13bba36 (sha16
4f108e241668327d) — MATCH.

On-record pins verified (sha16): SCALAR-UPGRADED a5d8cec05e0ce295;
COALITION-GEOMETRY f0f58b45ae514c42; SET-FUNCTION-SEQUENTIAL ea1a0e33e7414404;
COALITION-DURABILITY 5661f05985a07a1f. CHARTER.md read whole. KNOWLEDGE-MAP
Layers A–B only read.

MAY-READ DECLARATION (declared BEFORE reading; ≤6):
- tables/w44_precinct_master.csv (header + row-count; 21 precincts)
- tables/w44_factions.csv (accepted-with-residuals strawman)
- tables/w44_institutions.csv (41 orgs)
- tables/swing_bch_to_surcharge.csv (mechanism split)
- tables/turnout_2026_precincts.csv (header + row-count only; provisional)
- attribution/captures/transit-v1/t1-pin-station-distance.csv
  (header + row-count + cited rows only; >1MB)

Comparison vs the four on-record dossiers follows each candidate. Metering
block and completion marker are last.

## CANDIDATE 1 — ROBUST TWO-STAGE CAPACITY PROGRAM

NAME: ROBUST-RECOURSE CAPACITY PROGRAM (two-stage stochastic program with recourse).

CLASS: PROGRAM

FORMAL OBJECT: A two-stage stochastic program. First-stage decision x = standing contact-capacity placement across precincts/org catchments, fixed before any canvass signal. Second stage y_s = recourse reallocation for each scenario s in an explicit ambiguity set S of response maps (scenarios generated from declared material-interest geometry variants). Objective: max over x of the worst-case or CVaR_α value of margin_s(x,y_s) minus cost(x,y_s), subject to total volunteer-hour budget and per-territory capacity. The output is a hedged standing placement plus a scenario-keyed contingency table — a plan, not a ranked list.

THE DECISION IT ANSWERS: What standing capacity to place before any signal arrives, and which reallocation rule to switch on once wave-1 responses reveal the operative scenario. It answers "where do we stand on Tuesday morning before we know, and what do we do when we find out" — a commit-then-adapt policy rather than a one-shot drawdown order.

DATA BINDING: tables/w44_precinct_master.csv (21 precincts; reg_2026, ballots_2026, bch_2024_yes_pct, m203–m208 as scenario-varying measures); tables/swing_bch_to_surcharge.csv (per-precinct swing deltas define scenario spread; APPROX flags on 44004/44008 carried, not smoothed); tables/w44_institutions.csv (41 orgs as capacity anchors via mapped_precincts); tables/turnout_2026_precincts.csv (provisional capacity pools, flagged UNOFFICIAL); attribution/captures/transit-v1/t1-pin-station-distance.csv aggregated to precinct (walk-cost). GAP: no individual contact file and no volunteer-hour telemetry on disk — capacity coefficients are ESTIMATE(declared), never measured; gap declared, never backfilled.

HYPOTHESIS INTERFACE (TESTABLE): (H1) scenario set S is non-degenerate — per-precinct swing dispersion is wide enough that robust first-stage x* differs from the deterministic single-scenario optimum (test by comparing plans); (H2) wave-1 recourse reallocation improves worst-case margin over a frozen plan under replay; (H3) material-interest scenarios are not proxies for latent support — scenario-conditioned margin prediction must beat material-only prediction on held-out precincts, else the latent-support assumption is reinstated and the candidate is invalid.

FALSIFIER: If robust first-stage x* coincides with the deterministic optimum for every plausible S (degenerate ambiguity), the recourse apparatus adds nothing and reduces to a static allocation — record EMPTY-INERT, do not claim robustness.

FAILURE MODE: S is a modeling choice; if built solely from material-interest geometry it can launder the forbidden latent-support assumption into "scenarios." Linear capacity weakly captures non-substitutable path dependence (problem 5). Requires volunteer-hour coefficients the campaign does not yet meter, so the budget constraint is partly fictional until telemetry exists.

PROVEN LINEAGE: Two-stage stochastic programming with recourse (Dantzig; Birge–Louveaux, *Introduction to Stochastic Programming*); robust optimization (Ben-Tal–Nemirovski; Bertsimas–Sim); CVaR optimization (Rockafellar–Uryasev). Standard operations-research literature.

AGGREGATION GRAIN: Precinct primary (21 units); org-catchment secondary for capacity anchors. DECLARED DEFECT: ecological inference at precinct grain — precincts are measurement devices, not deciders; the R1 2,277-unassigned pins are carried as declared assignment uncertainty in scenario generation, never zeroed.

COMPARISON (vs on-record): None of the four is a two-stage recourse object. SCALAR-UPGRADED ranks units; COALITION-GEOMETRY selects configurations; SET-FUNCTION-SEQUENTIAL adapts by bandit but commits no explicit first-stage hedge under a named ambiguity set; COALITION-DURABILITY prices maintenance. This candidate uniquely commits capacity BEFORE information and ships a scenario-contingent re-plan table, making model uncertainty an explicit input rather than a caveat.

## CANDIDATE 2 — ADVERSARIAL ALLOCATION GAME

NAME: OPPONENT-BEST-RESPONSE ALLOCATION GAME (Stackelberg / security-level).

CLASS: GAME

FORMAL OBJECT: A two-player game. The campaign chooses allocation a ∈ A (contact capacity across precincts/org catchments); an opponent (incumbent or status-quo mobilization bloc) chooses b ∈ B. Ward outcome margin M(a,b) is a payoff shaped by material-interest geometry as a PRIOR for hypothesis testing, never as assumed support. The campaign solves max_a min_b M(a,b) (maximin security level) or a Stackelberg variant in which the opponent best-responds to observed emphasis. The object is an equilibrium mixed allocation — a hedge against reaction — not a deterministic ranking of targets.

THE DECISION IT ANSWERS: How to allocate so the plan survives the opponent's best response — where to concentrate where contestation is likely, and where to accept calculated exposure. It answers "what allocation cannot be exploited," the strategic counterpart to "what allocation maximizes expected yield."

DATA BINDING: tables/w44_precinct_master.csv (21 precincts; measure history as payoff priors); tables/swing_bch_to_surcharge.csv (swing deltas as contested-territory proxy); tables/w44_factions.csv (6 factions A–F as opponent-coalition hypotheses, accepted-with-residuals); tables/w44_institutions.csv (41 orgs as opponent mobilization nodes via mapped_precincts); tables/turnout_2026_precincts.csv (provisional participation). GAP: no opponent resource data exists on disk — action set B and its payoff interaction are declared hypotheses, ESTIMATE, never measured; no adversary telemetry; gap declared.

HYPOTHESIS INTERFACE (TESTABLE): (H1) the game is non-trivial — maximin allocation differs from expected-yield allocation for some plausible B (identity means the game collapses to SCALAR-UPGRADED); (H2) swing-heavy precincts are disproportionately contested — swing magnitude correlates with an opponent-attention proxy; (H3) a mixed/hedged allocation beats a pure best-response to a misspecified opponent under replay (robustness to opponent-model error is measurable).

FALSIFIER: If M(a,b) is separable — opponent action does not interact with campaign allocation — the game decomposes into independent single-player problems, this representation reduces to scalar/portfolio forms, and should be recorded mis-specified.

FAILURE MODE: Action set B is speculative; maximin can be needlessly timid, sacrificing expected margin to an imagined threat. Personifying "the opponent" risks a strawman not grounded in evidence. Endogenous persuadability (problem 1) and path dependence (problem 5) must enter only as TESTABLE payoff terms; asserting them invalidates the candidate.

PROVEN LINEAGE: Stackelberg leader–follower games (von Stackelberg); maximin/security strategies (von Neumann–Morgenstern); campaign resource-allocation games (Colantoni, Levesque & Ordeshook 1975, "Campaign Resource Allocations Under the Electoral College," *APSR*). Standard game-theory literature.

AGGREGATION GRAIN: Precinct primary; org-catchment secondary (opponent nodes). DECLARED DEFECT: opponent action set and payoff interaction are hypothesized, never observed — every equilibrium claim is conditional on a declared B; ecological inference at precinct grain carried.

COMPARISON (vs on-record): Only COALITION-DURABILITY introduces a second actor, but as a maintenance-cost counterparty, not a best-responder. This candidate uniquely models an OPPONENT who reacts, yielding a security-level allocation robust to strategic rather than stochastic uncertainty. COALITION-GEOMETRY optimizes configurations; this optimizes against reaction — the only form whose warrant is "cannot be exploited" rather than "maximizes yield."

## CANDIDATE 3 — INCENTIVE-COMPATIBLE ELICITATION MECHANISM

NAME: TRUTHFUL-LOCAL-KNOWLEDGE ELICITATION MECHANISM.

CLASS: MECHANISM

FORMAL OBJECT: A mechanism (message space M, allocation rule g, transfer t). Org leaders, block-club captains, and volunteers hold PRIVATE information about neighborhood plank salience and reachability that no estate table contains. The campaign designs a direct-revelation mechanism mapping reported local intensities through an allocation rule to contact capacity, paired with a proper scoring rule or payment (service priority, recognition) making truthful reporting weakly dominant. The target object is the mechanism itself — a decision PROCEDURE the campaign runs — and its incentive-compatible aggregate, not a support map.

THE DECISION IT ANSWERS: How to structure intake and assignment so local actors reveal what they know truthfully, and how to convert reports into capacity allocation without assuming latent support. It answers "who decides, on what information, and with what incentive to tell the truth" — a governance-of-allocation decision that precedes the allocation itself.

DATA BINDING: tables/w44_institutions.csv (41 orgs; category, status, boundary_description_verbatim, mapped_precincts = reporting agents and their turf); tables/w44_factions.csv (6 factions A–F as candidate reporting coalitions, accepted-with-residuals); tables/w44_precinct_master.csv (21 precincts = allocation units); tables/turnout_2026_precincts.csv (provisional pools). GAP: no report history and no org-capacity ledger on disk — message spaces and payment valuations are ESTIMATE(declared); the mechanism must be piloted, never asserted calibrated; gap declared, never backfilled.

HYPOTHESIS INTERFACE (TESTABLE): (H1) local reports carry information beyond estate covariates — reported plank salience predicts held-out contact response conditional on material features (else reports are noise); (H2) a proper-scoring-rule payment materially reduces strategic misreporting versus an unpenalized survey in a small pilot; (H3) central allocation using elicited reports beats allocation on material priors alone on contact efficiency.

FALSIFIER: If elicited reports are statistically independent of subsequent contact outcomes (zero predictive lift over material priors), the private-information premise fails, the mechanism is ceremony, and it should be recorded EMPTY-INERT with a fallback to programmatic allocation.

FAILURE MODE: Design assumes stable preferences and incentive responsiveness; captured or dissolved orgs (status G rows) may report self-servingly. Payment in "service priority" is a promise the campaign must keep (links to COALITION-DURABILITY's M). Assuming fixed preferences risks reinstating endogenous persuadability (problem 1); the scoring rule must treat preference as reportable state, not fixed trait.

PROVEN LINEAGE: Mechanism design / incentive compatibility (Hurwicz; Myerson–Satterthwaite); revelation principle; proper scoring rules (Brier; Gneiting–Raftery). Standard economic-theory literature.

AGGREGATION GRAIN: Org-network primary (reporting agents, catchments); precinct secondary (allocation units). DECLARED DEFECT: reports are self-interested and unverifiable — honesty rests on the scoring rule, not goodwill; org boundaries are ESTIMATE street-grid polygons (mapping_method), carrying label imprecision.

COMPARISON (vs on-record): No on-record dossier treats information as PRIVATE and strategic. SET-FUNCTION-SEQUENTIAL learns passively from observed responses; this candidate designs the reporting game so agents have an incentive to reveal knowledge BEFORE contact capacity is spent. It is the only form whose object is a procedure for deciding — it governs how the other representations obtain their inputs, rather than producing an allocation directly.

## CANDIDATE 4 — TAIL-RISK MARGIN DISTRIBUTION

NAME: LOWER-TAIL MARGIN DISTRIBUTION OBJECT (CVaR-ordered allocation).

CLASS: DISTRIBUTION

FORMAL OBJECT: The target is the full predictive distribution P(Margin | a) of ward-wide vote margin induced by allocation a, estimated from an empirical scenario ensemble (precinct-measure swings, turnout uncertainty, response-model error). Allocations are compared by a coherent risk functional — lower-tail conditional expectation CVaR_α (α = 0.10) or second-order stochastic dominance — not by mean margin. The decision selects the budget-feasible allocation whose margin distribution is least dangerous in the lower tail, explicitly trading expected yield for downside protection.

THE DECISION IT ANSWERS: Which allocation minimizes the chance of a catastrophic ward-wide loss, even at some expected-margin cost — a risk-budget decision. It answers "how much expected yield do we sacrifice to bound the downside," explicitly refusing the mean-only framing.

DATA BINDING: tables/w44_precinct_master.csv (21 precincts; m203–m208 five 2026 measures plus bch_2024_yes_pct form the empirical margin ensemble); tables/swing_bch_to_surcharge.csv (per-precinct swing deltas as distributional spread; APPROX flags on 44004/44008 inflated as declared); tables/turnout_2026_precincts.csv (provisional turnout = denominator uncertainty, UNOFFICIAL); attribution/captures/transit-v1/t1-pin-station-distance.csv aggregated (reach cost). GAP: no vote-share time series beyond these measures and no individual-level variance on disk — the predictive distribution is ESTIMATE from a small ensemble, not a calibrated posterior; gap declared.

HYPOTHESIS INTERFACE (TESTABLE): (H1) the margin distribution is genuinely fat-tailed at this grain — CVaR-optimal allocation differs from mean-optimal by more than bootstrap noise; (H2) swing dispersion across precincts predicts which allocations carry tail risk (higher-dispersion territories dominate the lower tail); (H3) tail-risk ordering is stable under plank-emphasis rotation (instability means the distribution is message-contingent, not a ward property).

FALSIFIER: If the empirical ensemble is near-degenerate (every scenario yields the same sign by a wide margin), the tail functional is inert, the representation collapses to expected-margin ranking, and it should be recorded EMPTY-INERT with a note that risk management is unnecessary at current signal.

FAILURE MODE: Tail estimates from a handful of ballot measures are fragile; a small ensemble can manufacture false precision. Independence across precincts may understate correlated ward-wide shocks. Aggregation error (problem 3) and fixed-electorate boundary (problem 2) re-enter if the ensemble freezes the 2026 electorate — boundary/edge electors must stay a scenario dimension, never a constant.

PROVEN LINEAGE: Coherent risk measures (Artzner et al. 1999); CVaR / expected shortfall (Rockafellar–Uryasev; Acerbi–Tasche); second-order stochastic dominance (Rothschild–Stiglitz). Standard decision-theory/finance literature.

AGGREGATION GRAIN: Precinct ensemble (21 units) summed to ward margin; block-group variance secondary where ACS MOE exists. DECLARED DEFECT: ward margin requires summing precinct contributions — ecological inference at precinct grain and the R1 2,277-unassigned class are carried as declared uncertainty in the ensemble, never zeroed.

COMPARISON (vs on-record): SCALAR-UPGRADED optimizes an expected-utility scalar; this optimizes a LOWER-TAIL functional of the whole margin distribution, making downside risk the object rather than a penalty. COALITION-DURABILITY prices post-election cost, not electoral variance. Neither SET-FUNCTION-SEQUENTIAL (adaptive policy) nor COALITION-GEOMETRY (configuration cover) orders allocations by a coherent risk measure; this is the only explicitly distributional, risk-averse target.

## TURN CHECKPOINT

Turns used: ~16 of 60 (well under cap; all four candidate skeletons drafted before turn 40 —
no scope breach). Files read: charge (1), four on-record dossiers (4), CHARTER.md (1),
KNOWLEDGE-MAP Layers A–B (1), declared MAY-READ estate files (6). Bytes read (sum of
declared read sizes): charge 14,151 + dossiers (4,041+3,341+3,483+3,548) + CHARTER 3,014 +
KM(A–B partial) 5,976 + precinct_master 11,419 + factions 921 + institutions 10,601 +
swing 1,170 + turnout (partial) 27,227 + t1 (header/rows only) 1,333,443 ≈ 1.42 MB.

## METERING

- session_id: ses_ddc0a7799ffeks4AOXIJEa2BHD
- model: deepseek/deepseek-v4.1-flash-1017 (provider openrouter; live-resolved at dispatch)
- tokens_input: 46032
- tokens_output: 7815
- tokens_reasoning: 9552
- tokens_cache_read: 439296
- tokens_cache_write: 0
- usage.costUsd: 0.018642888000000003 (MEASURED: opencode DB session.cost; not estimated)
- deliverable wc (body, pre-metering): lines=144 words=2217 chars=17770
- deliverable sha256 (body, pre-metering content): 5eb930feb81a4dcfa89515e3f844c53577686ab51bb50cef36f7c2952ad3f9d2
- NOTE: final byte sha256 including this block is recorded in ledger.md and wave-manifest.csv

## COMPLETION

STATUS: COMPLETE — DONE-[REDACTED]. Four candidates, classes PROGRAM/GAME/MECHANISM/
DISTRIBUTION (4 distinct; ≥3 satisfied). No plank/target/bloc ranking emitted. Stance
honored: material-interest geometry used only as scenario/payoff hypothesis basis; all
latent-support links confined to TESTABLE hypothesis-interface fields.

DONE-[REDACTED]
