You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT: PHASE 0 CONTINUATION (micro-resume) — CHARGE-PRODUCTION-MAP-RUN-v1

## Profile
You are a deterministic build mechanic resuming a predecessor seat's Phase 0 after a turn-budget death. Its artifacts are on disk and correct in substance; your scope is ONLY the unfinished legs listed below. Do not rebuild what is already correct; do not run `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: write `deliverables/production-run/CLOSE-P0-ETL.md` with `NOT-DONE` + observed hash and end.

## State Census (already on disk — VERIFY, don't rebuild)
- `tokens/public-ledger.tokens.json` (3,430 B) — `scripts/validate_tokens.py` passes all six invariants (exit 0). Re-run to confirm.
- `scripts/build_ecosystem_data.py` + `scripts/validate_tokens.py`
- `site/data/`: contests.json (333 KB — OVER ceiling), permits-2010-2026.geojson (3.03 MB — OVER ceiling), precincts.geojson, transit.geojson, provenance-manifest.json (complete, toolchain pinned `pmtiles==3.8.1`)
- `site/tiles/`: EMPTY — tiles not yet emitted
- No close file.

## Your Scope (4 legs, in order)
1. **Remediate the two size ceilings** (ARCH §5.1: permits `<= 2.5 MB`, contests `<= 60 KB`; §5.2: remediation = property-whitelist/quantize tuning, never data loss of the declared schema). For permits: keep only the compact properties the contract names (`id`,`y`,`c`,`cost`,`addr`,`wp`), round coords to 6dp floats, drop any residual fields. For contests.json: emit the ContestSpec array + rug ticks + ward summary WITHOUT free-text duplication; strip any field not required by the ARCHITECTURE §3 interfaces. Re-run the build after tuning.
2. **Emit `site/tiles/w44-parcels.pmtiles` and `site/tiles/w44-streets.pmtiles`** with the pinned writer (`pmtiles==3.8.1`, MVT/GZIP, zoom ranges already in the manifest). Verify non-zero size.
3. **Determinism gate (Charge §4 falsifier 4)**: two consecutive `~/miniconda/bin/python scripts/build_ecosystem_data.py` runs; compute `(cd site/data && sha256sum * | sort | sha256sum)` and `(cd site/tiles && sha256sum * | sort | sha256sum)` after each run; record both digest pairs in the close. Any diff = report FAIL (do not silently patch).
4. **Write `deliverables/production-run/CLOSE-P0-ETL.md`**: note that legs 1–4 are a continuation of a turn-budget-deceased predecessor (cite `logs/SEAT-P0-PROD.log` predecessor state), charge sha verified, validator exit 0, size table post-remediation vs ceilings, toolchain pins, both determinism digests, OPEN items (none if all green), cost facts observed. END with the literal line `DONE-PROD-P0`.

## Hard Constraints
- Caps: 60 tool turns, 40k output tokens, `$0.20` dollar cap (continuation). Breach: record `PARTIAL` + halt in the close.
- Python: `~/miniconda/bin/python` exclusively. No network beyond what installation of the already-pinned writer needed (it is installed — no installs expected).
- Never paste full corpus file contents into context.

## Completion Receipt
End your final reply with exactly `DONE-PROD-P0` (or `NOT-DONE` + one-line reason).

BRIEF-END
