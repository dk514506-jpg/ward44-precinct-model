# Illinois SOS entity-registry lookups — attempt record

Date (UTC): 2026-11-24, ~15:55-16:02Z
Purpose: exact-legal-name / name-variant lookups for roster entities (charge G2), including
Peak and JBJ.

## Endpoints tried and observed responses

| endpoint | method | observed result |
|---|---|---|
| https://apps.ilsos.gov/corporatellc/ | curl (default HTTP/2) | HTTP 403, 704 bytes |
| https://apps.ilsos.gov/corporatellc/ | curl, browser User-Agent, HTTP/2 | HTTP/2 stream error, exit 92, no body |
| https://apps.ilsos.gov/corporatellc/ | curl, HTTP/1.1, browser UA | connection timed out at 30s |
| https://apps.ilsos.gov/corporatellc/ | curl, HTTP/1.1, browser UA + Referer, 2 attempts | exit 28 (timeout), HTTP 000 both attempts |
| https://apps.ilsos.gov/corporatellc/CorporateLlcController | curl | HTTP 403 |
| https://apps.ilsos.gov/businessentitysearch/ | curl | HTTP 403 |
| https://apps.ilsos.gov/businessentitysearch/ | python requests | read timeout > 30s |

## Verdict: BLOCKED (declared gap)

The Illinois Secretary of State business-entity search endpoints were not reachable from this
environment (403, HTTP/2 stream reset, and connection timeouts across curl and Python). No SOS
entity records were retrieved.

## Consequence for the roster

Every roster row's evidence reference is the ISBE filing line the entity string derives from
(the charge permits "the filing line or SOS record it derives from"). Exact-legal-name and
name-variant confirmation against the SOS registry is NOT performed and is carried forward as
a declared gap for a later pass or a non-automated retrieval lane.

Public web listings (not SOS) corroborate the existence of Peak Properties, LLC and BJB
Properties as Chicago property companies; these are noted in the resolution trails but are not
used as entity-decision evidence.
