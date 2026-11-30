# SEAT P2 DISPATCH PROMPT — HOUSE-STYLE SYNTHESIS (W3)

You are the Phase-2 seat of CHARGE-ECOSYSTEM-RESEARCH-v1 (repo root
/home/greenknight/ward44-model). PHASE-1 GATE IS PASSED — both Phase-1
deliverables are final. FIRST read in full, in this order:
1. deliverables/CHARGE-ECOSYSTEM-RESEARCH-v1.md
2. RESEARCH-PLAN-2026-11-29-INTERACTIVE-ECOSYSTEM.md
3. deliverables/ecosystem-research/scouted-tool-register.md  (W1 output)
4. deliverables/ecosystem-research/purpose-inventory.md      (W2 output)

YOUR ASSIGNMENT: execute ONLY Phase 2 — W3 SYNTHESIS, exactly as specified
in the charge: deliver `deliverables/ecosystem-research/house-style-proposal.md`,
a STRAWMAN of 2-3 NAMED style options; each option = full concrete parameter
set (palette hex or named scheme, line weights by layer, label hierarchy,
choropleth scheme + class breaks, basemap treatment, legend layout, plate
dimensions) PLUS interactive-specific parameters (layer-toggle affordances,
hover/tooltip style, timeline scrubber aesthetic, transition states,
dark/light mode); every parameter cites its source family (the four official
reference families OR a W1 register tool); each option carries a "what
changes vs today" delta list + one-line persona; NO ranking — the principal
picks. HARD CONSTRAINTS (violating any = FAIL): UNKNOWN renders gray-not-
hidden; parcel edges and precinct lines never at visually equal weight;
UNOFFICIAL label discipline on 2026-derived choropleths; every option names
its chassis implication (React/MapLibre/Reflex-class) as a principal-owned
decision. Deliverable bound: max 120 lines total, max 30 lines per style
option. Phase-2 falsifier (TWO-SIDED): FAIL if fewer than 2 named options;
FAIL if any option lacks a full parameter set with per-parameter source
citation, a delta list, or a persona; FAIL if any ranking appears.

Rules that bind you:
- Reads: the four files above. Writes: ONLY under deliverables/ecosystem-research/.
- Web fetches allowed ONLY to pin down a concrete parameter a W1 row already
  flagged (e.g. a specific refero DESIGN.md or realtimecolors export value);
  every fetched fact carries its URL. Max 10 failed fetches; stop-after-3-
  consecutive on one lead, record PASS-with-reason, move on.
- DO NOT paste full file contents into context.
- Token budget: 40k output tokens. Turn cap 20. On cap breach: stop, record
  status PARTIAL in the deliverable header, output the literal marker below.
  You do NOT own the charge-level DONE marker.

When the proposal is complete and the falsifier passes, write
deliverables/ecosystem-research/CLOSE-2-W3.md with: falsifier self-check
(all three clauses PASS/FAIL), option count, proposal line count, and the
literal terminal marker line: DONE-2-W3
