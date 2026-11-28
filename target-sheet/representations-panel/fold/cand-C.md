# IDEAL-TARGET REPRESENTATIONS — SEAT [REDACTED] (POLITICAL-THEORETIC LENS)

INTENDED: GAME,DISTRIBUTION,MECHANISM,PROCESS/POLICY

DECLARED MAY-READ (estate files, headers + row-counts only; no panel CSV >1MB read whole):
1. tables/w44_factions.csv
2. tables/w44_institutions.csv
3. tables/w44_precinct_master.csv
4. tables/w44_acs_precincts.csv
5. tables/w44_signals_precincts.csv
6. attribution/analysis/n2-corridor/n2-corridor-axis.csv

## CANDIDATE 1
CLASS: GAME
NAME + FORMAL OBJECT: OPPOSITION-RESPONSE EQUILIBRIUM (ORE). A finite-horizon extensive-form game: the campaign chooses a territory emphasis profile; a rival chooses a counter-emphasis profile; payoffs are pivotality-weighted vote responses plus a governability term. The ideal target is the campaign's equilibrium emphasis profile — a mutual-best-response object, not a best-response-to-a-frozen-electorate object.
THE DECISION IT ANSWERS: Which territory emphases survive contact with an adaptive opponent — what the campaign should lead with where the ward's rival will contest — and which Tuesday wins place the governing coalition in a positional trap. Within HYPOTHESIS INTERFACE only, a cycle may propose plank-prioritization hypotheses (TESTABLE); outputs never rank planks, targets, or blocs.
DATA BINDING: tables/w44_precinct_master.csv (21 precincts); tables/w44_factions.csv; tables/w44_institutions.csv (41 orgs); tables/swing_bch_to_surcharge.csv (mechanism split); tables/turnout_2026_precincts.csv (provisional); attribution/captures/demographic-panel-v1/g1-demographic-panel.csv (3,000 cells); attribution/analysis/n2-corridor/n2-corridor-axis.csv. GAP: no rival-response telemetry exists; opponent actions are hypothesized, never observed.
HYPOTHESIS INTERFACE: (H1) TESTABLE: precincts where historical switch rates concentrate predict where counter-messaging will be deployed. (H2) TESTABLE: emphasis profiles robust to that counter-move outperform non-robust profiles in post-election expectation-keeping. (H3) TESTABLE: a hypothesized plank-prioritization cycle can be stated and rejected on expectation-keeping data. Material geometry generates these only as tests, never as latent-support assumptions.
FALSIFIER: Mirrored canvass comparisons in which the rival's counter-emphasis changes no vote response reject the game's central claim — the opponent is not strategic at this grain, and the equilibrium apparatus collapses to ordinary allocation.
FAILURE MODE: Reinstates fixed-electorate thinking if the rival and the ward are modeled as static background; invents an omniscient opponent. Mitigation: rival move set is declared, finite, and auditable, and beliefs about it are revisable by observation.
PROVEN LINEAGE: Spatial competition (Hotelling, 1929; Downs, 1957); extensive-form game theory (von Neumann–Morgenstern; Kuhn, 1953). Checkable in standard literature; no invented citation.
AGGREGATION GRAIN: Precinct primary (candidacy territories); faction cell secondary. DECLARED DEFECT: each precinct aggregates many decision-makers into one player; ecological inference risk carried on every payoff claim.

## CANDIDATE 2
CLASS: DISTRIBUTION
NAME + FORMAL OBJECT: COALITION-PARTY DISTRIBUTION (CPD). For each precinct, a probability distribution over the six faction labels (A–F) as measured by w44_factions.csv, plus a Ward-44 entropy functional H_i = −Σ p log p. The ideal target is a Ward-44 profile matching a declared coalition-partition template: which faction mixtures the campaign must hold to win and to govern, stated as a distribution, not a point assignment.
THE DECISION IT ANSWERS: How much compositional ambiguity the campaign allocates to each territory — whether a precinct should be cultivated as a faction anchor, held as a mixed swing distribution, or used as a participation base — and what electorate the campaign is helping to bring into being by that choice.
DATA BINDING: tables/w44_factions.csv (21 rows, accepted-with-residuals strawman); tables/w44_precinct_master.csv; tables/w44_acs_precincts.csv (tenure structure); attribution/captures/value-panel-v1/vp1-assessed-panel.csv aggregated from 457,565 rows to precinct grain before use. GAP: faction labels are provisional point codings, not measured membership distributions; the distribution form is the hypothesis, and the labels' uncertainty is carried as fuzz, never laundered as membership data.
HYPOTHESIS INTERFACE: (H1) TESTABLE: precincts with high H_i show more plank-emphasis elasticity under canvass rotation than low-H_i anchor precincts. (H2) TESTABLE: template-matched distributions outperform point-assigned factions in durability projections. (H3) TESTABLE: a hypothesized plank-prioritization pattern may be stated against the distribution and rejected if anchor precincts do not respond differentially. No material-geometry cell is asserted as support outside these marks.
FALSIFIER: If response data show no heterogeneity by H_i and faction cell — empirical distributions concentrate at point mass identically everywhere — the distributional apparatus is inert and the point assignment it replaces is sufficient.
FAILURE MODE: Reinstates aggregation error if distributions are read as membership rosters; treats a strawman taxonomy as science. Mitigation: entropy never licenses individual classification, and every distribution claim cites the factions.csv caveat.
PROVEN LINEAGE: Information theory (Shannon entropy, 1948) applied to mixture models / latent-class analysis (Lazarsfeld–Henry, 1968; Hagenaars & McCutcheon). Named methods, standard literature.
AGGREGATION GRAIN: Precinct (distribution unit); block-group secondary via g1-demographic-panel.csv. DECLARED DEFECT: faction precision is block-level projection onto precincts; no pin-grain membership is asserted, and the 2,277-unassigned R1 class stands as the visible remainder.

## CANDIDATE 3
CLASS: MECHANISM
NAME + FORMAL OBJECT: TRUST-INTERMEDIATION MECHANISM (TIM). The ideal target is a mechanism: a set of institution-mediated recruitment rules that map precincts to intermediary organizations (block clubs, tenant associations, neighborhood orgs) and specify who speaks, who listens, and whose assent counts. Formally, a bipartite mapping realized as an institutional sequence, not a walk list.
THE DECISION IT ANSWERS: Which institutions the campaign asks to convene the ward, and through whom legitimacy flows if the campaign wins — whether the governing coalition is delivered through existing civic bonds or imposed over them. This defines the ward the campaign constitutes: convenor or supplicant.
DATA BINDING: tables/w44_institutions.csv (41–42 orgs; verbatim boundaries; mapped_precincts); tables/w44_factions.csv; tables/w44_precinct_master.csv; tables/w44_signals_precincts.csv (311/crime/permits as service-expectation record); tables/w44_acs_precincts.csv. GAP: no institutional contact-volume or endorsement data on disk; intermediation capacity is unobserved and the mapping is hypothesized, not measured.
HYPOTHESIS INTERFACE: (H1) TESTABLE: institution-anchored precincts show higher repeated-contact cooperation than non-anchored precincts under equal contact budgets. (H2) TESTABLE: canvass responses sequenced through intermediaries persist longer than direct-contact responses (panel follow-up). (H3) TESTABLE: the legitimacy-channel a win flows through predicts post-election 311 contestation rates. Outputs never rank planks, targets, or blocs; a plank-prioritization hypothesis may be proposed inside the interface only.
FALSIFIER: Institution-anchored and direct-contact precincts showing no cooperation or persistence difference rejects the mechanism — intermediation adds ceremony, not causal force.
FAILURE MODE: Reinstates non-substitutable path-dependent resources as free inputs if org capacity is assumed; capture risk if one intermediary becomes the whole coalition. Mitigation: capacity treated as testable, and no single intermediary may carry more than a declared share.
PROVEN LINEAGE: Mechanism design (Hurwicz–Myerson; Myerson, 1981) and principal-agent theory (Jensen–Meckling, 1976); interest-group brokerage (Browne–Wilson). Named methods, standard literature.
AGGREGATION GRAIN: Org-catchment (institution boundary) primary; precinct secondary. DECLARED DEFECT: verbatim boundaries do not equal behavioral catchments; attribution of precinct responses to orgs is ecological, and mapping_method differences are carried, not harmonized away.

## CANDIDATE 4
CLASS: PROCESS/POLICY
NAME + FORMAL OBJECT: AGENDA-SYNTHESIS PROCESS (ASP). The ideal target is a procedural rule set: a sequence of ward forums, testimony rounds, and delegate selection steps that converts scattered material-interest geometry into a plural, co-authored agenda. The campaign's representational act is the process design; the target is constituted by participation in agenda-formation, not discovered in a file.
THE DECISION IT ANSWERS: In what order and by whose voice the ward's claims enter the platform — which constituencies are heard first, how dissent is recorded, and what kind of public the campaign convenes. A target defined by who authored its agenda has legitimacy properties no score can mimic.
DATA BINDING: tables/w44_institutions.csv (convening sites); tables/w44_factions.csv (constituency seats); tables/w44_precinct_master.csv (21 precincts as forum territories); tables/w44_acs_precincts.csv; attribution/analysis/n2-corridor/n2-corridor-axis.csv (corridor situs as forum-topic backdrop, aggregated); attribution/captures/crime-panel-v1/c1-tract-year-counts.csv (tract grain, aggregated to precinct). GAP: no forum-attendance or deliberation data exist; participation patterns are designed, not observed.
HYPOTHESIS INTERFACE: (H1) TESTABLE: forum-sequenced precincts show higher agenda-ownership responses ("this campaign speaks for us") on follow-up surveys than canvass-only precincts. (H2) TESTABLE: plural-authored agendas reduce expectation conflict (311 contestation) after victory. (H3) TESTABLE: a plank-prioritization hypothesis may be proposed and defeated if forum participants reject it. Material geometry enters only as forum input, never as assumed support.
FALSIFIER: No agenda-ownership advantage for forum precincts over matched canvass-only precincts rejects the synthesis claim — the process is ritual, and its legitimacy dividend does not exist.
FAILURE MODE: Reinstates endogenous persuadability if forum attendance is treated as given; micromanages the ward into a self-confirming preference artifact. Mitigation: open entry, recorded dissent, and attendance itself treated as endogenous.
PROVEN LINEAGE: Deliberative democracy (Habermas, theory of communicative action; Fishkin, 1995); participatory agenda-formation (Mansbridge, 1980). Named theory, standard political-science literature.
AGGREGATION GRAIN: Precinct (forum territory); institution-catchment secondary. DECLARED DEFECT: precincts are convening jurisdictions, not deliberating minds; ecological risk attaches to every forum-effect claim.

## COMPARISON (≤100 words per candidate)
C1 vs four on-record: The game makes the rival an explicit, move-choosing player; the four dossiers allocate against a frozen, background electorate. SCALAR-UPGRADED answers argmax U, COALITION-GEOMETRY a covering configuration, SET-FUNCTION-SEQUENTIAL an adaptive policy, COALITION-DURABILITY a post-election cost. None models mutual best response; ORE alone asks what survives the counter-move.
C2 vs four on-record: The distribution represents faction membership as a Ward-44 probability profile with an entropy functional — ambiguity itself is the object. The four dossiers assign each unit a point score, vector, or configuration. CPD refuses point assignment at the measurement grain where labels are fuzzy, and asks what electorate that refusal constitutes.
C3 vs four on-record: The mechanism maps precincts to named intermediary institutions as a legitimacy rule set — who convenes and whose assent counts. The four dossiers score units, configurations, policies, or durability-corrected configurations; none specifies the institutional channel through which support becomes governing authority.
C4 vs four on-record: The process represents the ideal target as a deliberative rule set that co-authors the agenda, legitimating by participation. The four dossiers optimize some objective (score, covering, bandit reward, durability-adjusted yield); ASP optimizes no objective — it designs the procedure that makes the ward author of its own representation.

## CHECKPOINT
Turn-40 checkpoint (turns used / files read / bytes read): turns 13; files read: CHARGE, SCALAR-UPGRADED, COALITION-GEOMETRY, SET-FUNCTION-SEQUENTIAL, COALITION-DURABILITY, CHARTER, KNOWLEDGE-MAP Layers A–B (7 MUST-READ) + 6 declared MAY-READ headers + COVERAGE-MATRIX; bytes read approximately: MUST-READ 35,665 + MAY-READ header/count scans + coverage matrix ≈ 45,000. Skeleton complete BEFORE MAY-READ confirms write-first discipline. All four candidate skeletons drafted and now filled.

COMPLETE-[REDACTED]
