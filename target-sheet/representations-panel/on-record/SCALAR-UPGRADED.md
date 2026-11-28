# ON-RECORD REPRESENTATION — SCALAR-UPGRADED

NAME: SCALAR-UPGRADED (the typical targeting index, repaired).

FORMAL OBJECT: Per-unit scalar utility index U(i) = w_p·P(i) + w_q·Q(i) +
w_r·R(i) − w_c·C(i), where P = propensity (measured), Q = persuadability
reframed as an ESTIMATED treatment-effect interaction (message × voter),
never a fixed trait; R = reachability; C = cost; plus a BOUNDARY TERM B(i)
for no-history electors (new residents, first-timers) assigned via
material-interest priors, so the optimum covers the electorate's edge,
not only its interior.

DECISION SERVED: Allocate the next contact capacity unit to argmax U;
ranked walk-list production; budget drawdown order.

DATA BINDING: tables/w44_precinct_master.csv (precinct grain, N=21);
tables/w44_factions.csv; tables/w44_acs_precincts.csv; turnout
2026 precincts (provisional); tables/swing_bch_to_surcharge.csv as
mechanism-split evidence; g1-demographic-panel.csv for no-history
priors. NOTE: no individual voter file exists on disk — P/Q/R/C bind at
precinct or block-group grain; pin/pin10-grain assets (vp1, x1, t1,
p1-value-series) enter only via precinct aggregation.

HYPOTHESIS INTERFACE (TESTABLE): (H1) historical switch-rate predicts
plank-approval response, after mechanism-split controls; (H2) boundary
term B contributes marginal votes at ≥ parity with interior U spends;
(H3) scalar U's ranking is stable under plank emphasis rotation
(stability = the representation is not message-dependent).

FALSIFIER: A canvass sample where treatment-effect estimates are
plank-dependent (interaction term dominates main effect) kills the
scalar form — the index is then mis-specified, not merely noisy.

FAILURE MODE: Silently reinstates the endogenous-persuadability and
fixed-electorate assumptions if Q and B are fit casually; ranking
becomes a self-confirming artifact of past campaigns' treatments.

LINEAGE: Malchow/AAPC scorecard tradition; Downs allocation; Gerber–
Green field-experimental tradition; heterogeneous-effects framing
(Imai–Ratkovic). [checkable sources: named methods, standard
literature]

AGGREGATION GRAIN: Precinct primary; block-group secondary. DECLARED
DEFECT: precincts are measurement devices, not deciders — ecological
inference risk carried on every cell (the R1 2,277-unassigned class).
