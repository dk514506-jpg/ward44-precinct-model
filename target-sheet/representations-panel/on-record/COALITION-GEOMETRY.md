# ON-RECORD REPRESENTATION — COALITION-GEOMETRY

NAME: COALITION-GEOMETRY.

FORMAL OBJECT: Each unit (precinct or block-group) is a vector
v(i) ∈ R^5 of expected per-plank support intensity; the campaign holds a
plank-weight vector w; the target object is a CONFIGURATION S ⊆ units
scored by a set function F(S) = Σ planks k of min(coalition mass on k,
threshold_k) — a covering/conjuncture objective, not a sum. Optimization
is over configurations (Pareto set over plank marginals), not individuals.

DECISION SERVED: Which bloc-composition to build: plank-emphasis
portfolio per territory; sequencing of which constituency is
constituted first. Answers "what combination of blocs makes the
platform's majority", not "who is closest to us".

DATA BINDING: tables/w44_factions.csv (6 factions A–F, accepted
strawman); tables/w44_precinct_master.csv; tables/w44_institutions.csv
(41 orgs, verbatim boundaries); attribution/analysis/p1-construction-
series/p1-value-series.csv (corridor classes); tables/w44_acs_precincts.csv
(tenure/renter share); vp1-assessed-panel.csv aggregated to precincts.
Factions carry the ACCEPTED-WITH-RESIDUALS caveat (safe-streets
crime-proxy blur; PASS-2 cell separations unverified).

HYPOTHESIS INTERFACE (TESTABLE): (H1) plank marginals are separable —
housing-intensity and safety-intensity vary independently by geography;
(H2) conjuncture thresholds exist: a plank's coalition mass must exceed
a geographic threshold before vote-yield jumps; (H3) configuration
optimization beats scalar ranking in simulated allocation replays.

FALSIFIER: If plank marginals are highly collinear (one latent factor
explains >X% of cross-plank variance), the 5-vector collapses to a
scalar and this representation is mis-specified — then SCALAR-UPGRADED
is the correct reduction.

FAILURE MODE: Faction taxonomy is a 2026 strawman; latent-support
projection onto material interest is FORBIDDEN as assumption but
available as tested hypothesis; threshold_k unknowable without
measurement — the representation can be unfalsifiable in practice if
thresholds never get estimated.

LINEAGE: Multi-objective optimization/Pareto; covering models (facility
location); spatial conjuncture analysis. [checkable: named methods,
standard OR literature]

AGGREGATION GRAIN: Precinct primary, institution-catchment secondary.
DECLARED DEFECT: faction cells are provisional separations; all
coalition-mass claims inherit that imprecision by label.
