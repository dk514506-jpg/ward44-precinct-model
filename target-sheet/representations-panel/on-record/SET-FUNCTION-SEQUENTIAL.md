# ON-RECORD REPRESENTATION — SET-FUNCTION-SEQUENTIAL

NAME: SET-FUNCTION-SEQUENTIAL (adaptive allocation).

FORMAL OBJECT: Allocation as a sequential decision process over a
contact network G: state = contact history + response evidence per
node; action = (next contact target, channel, plank emphasis); reward =
confirmed vote-margin contribution net of volunteer-hour cost. The
objective is submodular (diminishing returns per covered node), so
greedy allocation carries a near-optimality guarantee; responses update
per-node beliefs (a bandit, not a list).

DECISION SERVED: Not "where to knock" once, but the POLICY — which
allocation rule under uncertainty, with early canvass waves treated as
information purchases that re-rank the remainder.

DATA BINDING: tables/w44_institutions.csv + w44_factions.csv for
network priors (org catchments as edges); attribution/captures/transit-
v1/t1-pin-station-distance.csv (walkability of contact); tables/
w44_precinct_master.csv for capacity pools; x1-delinquency-panel.csv
and p1-value-series.csv only as territory-intensity covariates. No
individual contact graph exists on disk — G is a prior over org-to-
territory edges, to be refined by canvass observation.

HYPOTHESIS INTERFACE (TESTABLE): (H1) responses exhibit increasing
returns locally (neighbor effects) — the submodularity assumption
itself is testable; (H2) early-wave response data re-rank later waves
better than the static rankings of the other representations; (H3)
volunteer-hour marginal cost is convex in distance from org anchors.

FALSIFIER: If response rates show no treatment-information content
(later-wave re-ranking does not beat a frozen list under replay), the
sequential apparatus is pure overhead and the static forms win.

FAILURE MODE: Heaviest lift; requires volunteer-capacity telemetry the
campaign must begin collecting now; mis-specified network priors
misdirect early waves (the information-buying can buy the wrong
information).

LINEAGE: Influence maximization (Kempe–Kleinberg–Kumar, submodular
greedy); multi-armed bandits / Thompson sampling; adaptive
experimentation (sequential testing). [checkable: named methods,
standard CS/OR literature]

AGGREGATION GRAIN: Org-catchment network primary; precinct pools
secondary. DECLARED DEFECT: the network is hypothesized, not observed —
edges are priors with declared uncertainty, never treated as data.
