# V1 write-first skeleton — gate state (written before any derived output)

- Charge: `attribution/CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md`, sha256
  `44f5cd816e611edad8e575a6d263f5735265cdf6a9885d77c27f68ade2405acf`;
  sha16 pin `44f5cd816e611eda` verified FIRST ACTION — MATCH.
- Frozen inputs 1-6 sha256-verified at gate BEFORE any computation (e14,
  e22 panel, e22 build script, M5 blocks, n2 axis, e22 close): 6/6 MATCH,
  0 mismatches.
- Frozen input 7 (R1 crosswalk): present at
  `attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv`, sha256
  `4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671`,
  equal to the sha recorded at R1's gate in `close-R1-rent.md`. R1 is gated
  (`DONE-R1`); grain verified as 12-digit block-GROUP geoid (R1-A1).
  DEPENDENCY GUARD satisfied.
- Gate chunk-log sha256: `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv`
  = `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  (MATCH). Re-measured at close in the close artifact.
- Lane / billing (verbatim): this seat runs on the opencode lane via
  OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT,
  not Nous, not Xiaomi.
- NO-FETCH LAW: zero network requests; every input read from disk.
- Derived outputs follow this skeleton; the completion marker is written
  LAST, in the close artifact only.
