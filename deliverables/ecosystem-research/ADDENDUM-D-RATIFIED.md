# ADDENDUM-D — HOUSE STYLE RATIFICATION (supplements house-style-proposal.md)
**STATUS: RATIFIED by principal 2026-11-29 ("your recommendations are approved").
Supersedes the A/B/C pick decision; A and C parameters are the parents, B
rejected as a palette, retained only where a shared-hard-constraint source.
This addendum is the BINDING STYLE SPEC for the production-run charge.**

## D — "THE PUBLIC LEDGER" (working name; principal may rename)
Light-editorial fusion of Option A ("Assessor's Desk") + Option C
("Cartographer-Neutral"), with NYT-election-results-page FUNCTIONAL
GRAMMAR (night-of clarity without night-of colors) and a
progressive-disclosure layer architecture carrying social-scientist
contextual depth.

### 1. PALETTE (ratified)
- Canvas: warm cream #faf9f6 (A); paper white #ffffff for map canvas (C).
- Surfaces/panels: #f1eee9 (A); terrain tints #e8e4dc / #cfc7b8 (C);
  water #a9c6d9 (C) where basemap shows it.
- Ink: #111111 (A) for headlines/docent; #1a1a1a (C) for map ink; hairlines
  #dedbd6 (A) / #b9b2a6 (C) by surface.
- ACCENT ROLE ASSIGNMENT (ratified resolution #1):
  - **Navy #1f3a5f = INTERACTIVE/ACTIVE STATE ONLY** — every element showing
    "currently engaged by the user" (see §4). NEVER encodes data.
  - **Signal red #c62828 = POLITICAL EMPHASIS + the UNOFFICIAL stamp**
    (see §5). NEVER a UI state color.
- Data ramps: cream→navy sequential (A) for static-page choropleths;
  muted-earth sequential (C) acceptable for non-political context lenses;
  Okabe-Ito categorical (A) for categorical parcel/designation layers.

### 2. LINE WEIGHTS + GEOGRAPHY (ratified; hard constraints carried)
- Parcel edge 0.25–0.4 px, hairline color [A/C]; street casing+fill
  0.8–5.0 by class [OSM/C]; precinct boundary 1.6–2.8 px ink or signal
  red where emphasis applies — ALWAYS heavier than parcel edge (the ~10 m
  accepted source-layer offset). Dashed-where-projected / solid-where-
  official distinction (C) carries.
- UNKNOWN = hatch /// over grey, outside every data ramp [C; resolution #3
  — hatch ratified over A's solid grey].

### 3. TYPOGRAPHY (ratified, one definition — resolution #5)
- Serif display (title, docent headlines) / sans for data labels / mono
  for ids and figures. Label hierarchy per A §labels: street 5.4 pt serif,
  precinct ids 6 pt mono, plate title 16 pt serif; interactive labels ≥14
  zoom (OSM discipline).

### 4. INTERACTIVE/ACTIVE STATE — NAVY #1f3a5f DOMAIN (ratified)
Navy is the single visual answer to "what is the user currently touching."
It encodes engagement, never data:
- Layer-toggle in its ON state (checkbox/chip filled navy) [A rail / C chip
  row — both ratified as progressive-disclosure controls].
- Hover highlight on a region, parcel, street, or map feature.
- The focused/selected region under an open callout or tooltip (tooltip
  card: white/cream, 1 px hairline rule, source line — per C).
- Timeline scrubber handle at the current year (era bands as the LENS,
  year ticks 2010–2026 as the CONTROL — ratified resolution #4).
- Links, docent footnotes, "show more" affordances.
- Loading/transition: 150–200 ms fades, grey skeleton staging [A]; navy
  reserved for the active element during the transition.

### 5. POLITICAL LAYER — SIGNAL RED #c62828 DOMAIN (ratified)
The political layer is the ward's electoral result, rendered to NYT
election-results grammar:
- Source: tables/w44_precinct_master.csv — 2024/2026 results and turnout
  by precinct (21 precincts), choropleth in 5 classes (Jenks, A) on
  cream→navy ramp; precinct BOUNDARIES in ink; the winning-margin/emphasis
  treatment in signal red.
- UNOFFICIAL discipline: bordered stamp [C] in #c62828 on every
  2026-derived view until proclamation is verified
  (cboeprod.blob.core.usgovcloudapi.net/prod/2026-11/Proc-2026-11-03.pdf).
- Callout annotations: NYT-style boxed labels with leader lines, placed on
  the 2-3 precincts that carry the story; annotation text cites its source.
- Legend: NYT grammar — full-width bottom band (A) with class labels,
  class breaks, turnout note, UNOFFICIAL stamp, source line + date.
- CONTEXT LENSES (social-scientist depth, progressive disclosure — NEVER
  on by default beyond one): parcel/unit-band temporal lens (renovation/
  demolition/new-construction via parcel-master.csv), violations lens
  (2020p join + honest unmatched disclosure), docent lens (era-band
  narratives, S*-census provenance), ownership lens. One context lens may
  be pre-selected; the default view is NYT-minimal (political + geography
  only) [ratified resolution #1 — density mechanism].
- Scrubber: era bands (pre-war / post-war / recent) as the contextual
  lens band [C]; year ticks as the fine control [A]; 200 ms fades, texture
  cross-dissolve between eras [C]; bookofshapes textures only as era-band
  backgrounds/dividers, never over data [BOS license: output yours].

### 6. CHASSIS + HOSTING (ratified, principal-owned decision resolved)
MapLibre GL + static HTML on GitHub Pages; PMTiles for parcel/street
tiles; componentry (shadcn-CLI) for the layer rail/chips + tooltip
components; Reflex NOT the v1 chassis (re-evaluate only for a future
docent backend). Dark mode: NOT in v1 (B rejected); a light-inverted
variant may be specified later without reopening this addendum.

### 7. BOUNDS (unchanged from charge)
Register/proposal falsifiers stand; production-run charge renders to THIS
spec; staging never launches — the production run is the FIRST FORMAL
CHARGE and fires only on the principal's dispatch order.

ADDENDUM-D-RATIFIED-2026-11-29
