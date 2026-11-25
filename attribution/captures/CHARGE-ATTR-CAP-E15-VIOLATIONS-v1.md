# CHARGE-ATTR-CAP-E15-VIOLATIONS-v1 — Buildings ordinance violations, ward 44, all-time (pure capture against LOCKED scout source)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Discovery basis (LOCKED — cite, don't re-decide)
Source `6br9-quuz` (Ordinance Violations) is the LOCKED RANK-1 retrieval
source per `attribution/scout/close-scout-VIOL.md` (gate 70c61e1) and
`attribution/scout/manifest-candidates-VIOL.md` Section 4 RETR-1:
- endpoint `https://data.cityofchicago.org/resource/6br9-quuz.csv`
- native numeric `ward` column; ward-44 all-time count measured **8,713**
  (scout W1, gate-verified live re-query 2026-11-25); 24-month 102
- 100% of ward-44 rows carry `issuing_department='Buildings'` (measured
  redundant filter — capture WITHOUT it, record the department column)
- time depth 2000-04-11 → 2026-09-15 (~2-month publication tail is a
  measured property of the source, recorded not corrected)
- daily cadence; 17 select columns per the locked sketch
- DO NOT probe other datasets: `22u3-xenr` is UNLOCKED (polygon-join scope
  decision pending, orchestrator-owned); the scout's REJECTED list is
  settled.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. A0 first: git HEAD + full `git status --short` into the close file.
2. Format probe `$limit=1` shape row quoted verbatim (the scout's shape row
   is the reference; column drift since scout = STOP-and-report).
3. EXPECTED-COUNT: `$select=count(*)&$where=ward=44` measured by YOU at
   capture time (call it E_t). Scout says 8,713 as of 2026-11-25; daily
   cadence means E_t may drift upward — that is EXPECTED and fine: the
   acceptance comparison is against E_t, with the scout figure recorded as
   the prior. AMENDMENT-1 A2: E_t BELOW the scout prior 8,713 is NOT
   expected drift — record both figures verbatim and REPORT as a revision
   signal; do not silently accept. Paginated rows must equal E_t exactly (ROW-DELTA-STOP
   otherwise, both figures verbatim).
4. Capture: `$where=ward=44`, `$select=` the 17 locked columns
   (id,docket_number,nov_number,address,street_number,street_direction,
   street_name,street_type,ward,issuing_department,hearing_date,
   case_disposition,imposed_fine,admin_costs,last_modified_date,
   violation_date,violation_code — plus violation_description,respondents,
   latitude,longitude = 21 columns total; AMENDMENT-1 A1: 21 = the locked 17
   + 4 native address-component fields (street_number, street_direction,
   street_name, street_type) — flagged addition to the LOCKED sketch), `$order=:id&$limit=50000&$offset`
   paginate until short page. Single capture, no chunking (size gate: any
   count > 20,000 = SIZE-GATE-STOP, both figures verbatim, capture nothing).
5. Retry ladder: 15s/60s; third failure = STOP with the blocker recorded.
6. No joining, no filtering beyond `ward=44`, no interpretation.

## Deliverables
- `attribution/captures/e15-ordinance-violations-ward44.csv`
- `attribution/captures/e15-close.md` (A0 first; format-probe row; census)
- `attribution/captures/e15-source-manifest.csv` append (row id E15-VIOL,
  schema as `dossier-2e/slices/source_manifest.csv`)
- Census: sha256; row count vs E_t (delta verbatim; scout 8,713 as prior);
  page sum; distinct `id`; date min/max; empty-field census per column;
  `case_disposition` + `violation_code` value censuses (raw counts only);
  header verbatim as the field record.

## Acceptance (verdict vocabulary)
CAPTURE-CLEAN (rows == E_t exactly; probe row quoted; census complete) |
ROW-DELTA-STOP | SIZE-GATE-STOP | FORMAT-MISMATCH-STOP | CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first after the download completes and again after the census; batch
shell per turn; cite-don't-probe (the source decision above is settled); no
exploration beyond the locked endpoint; do not tidy anything outside
attribution/captures/ (except the source-manifest append); no git commits;
no deletions; off-manifest findings REPORTED, never acted on; checkpoints
are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 15.
