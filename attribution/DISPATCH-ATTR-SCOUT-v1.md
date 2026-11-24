---
dispatch_id: DISPATCH-ATTR-SCOUT-v1
charge_contract: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-SCOUT-v1.md
  (THE CHARGE WINS; judge review recommended before dispatch)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
status: STAGED — three seats launch CONCURRENTLY only on the principal's
  explicit dispatch order
stage: /home/greenknight/ward44-model/attribution/scout/

## SHARED RULES (embedded verbatim in every seat brief)
- You are a READ-ONLY SCOUT: no downloads, no captures, no API writes. Your
  only writable files are attribution/scout/manifest-candidates-<seat>.md and
  attribution/scout/close-scout-<seat>.md (absolute paths). Never git write;
  never rm/delete; no cost figures; intermediates in /tmp only.
- Every item ends in a three-way verdict: PROBED / SCOUT-BLOCKED (<= 3
  bounded attempts, trail recorded) / DECLARED-GAP (measured reason).
- Socrata: verify every id via GET /api/views/<id>.json ON THE NAMED HOST;
  field presence from METADATA ONLY (sample rows omit all-null columns);
  record count(*) hard values where obtainable; name the PIN/address key
  fields and the ward-scope filter path for any later capture.
- No principal-named entity sampling; no entity-name queries beyond what an
  item requires. Facts-only outputs. Never stall; record and move on.
- On-disk context you must CITE, not re-derive (from
  attribution/RETRIEVAL-SCOUT-TODO.md): the mailing capture currently carries
  NAME strings only (owner_address_name / mail_address_name); the ward
  universe is 5,137 pin10; sales 35,985 rows w/ buyer_name/seller_name;
  BOR 120,697 + Assessor 42,070 decision rows; TIF 5+18.
- Close file per seat: close-scout-<seat>.md with per-item verdicts,
  AMBIGUITIES, HANDOFF block (paths + shas + item census).
