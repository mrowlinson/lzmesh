# COMPVERIFY-R20 FLUSH3 — u6x-legs + primes (M36)

## u6x-acceptance legs (task 3)
- R10-47-byte replay (47 valids thru port dec + lane dec, agree?
  byte-identical?): WALL-BLOCKED both halves. Bytes out-of-wall
  (added_r10.log/vectors live in fuzzdec/round10, only FUZZDEC-R10.md
  in allow); lane-dec contact FORBIDDEN (would = STOP + report).
  NOT attempted. M36-T5 47/47 ACCEPT ret==raw carried SECOND-HAND.
- REV-8-byte replay: same, WALL-BLOCKED (bytes + lane). M36-T5 8/8
  refused carried SECOND-HAND.
- Port-dec-vs-lane-dec byte-identity: WALL-BLOCKED (no lane contact).
- Port-side acceptance proxies (FIRST-HAND):
  - B2 over-long: REFUTE (0/9 replicas + 4/29 twin-diverges — M36
    dec accepts LESS on oracle-accepted bytes; see FLUSH2).
  - B1 trio + edge 94..131: HOLDS, ONLY 96 (0-flip vs R19/M35).
  - o79 79B + L0cap n=62880/1/2/65535 79B: all ACCEPT SELF-exact
    (M22 79B-at-4-sizes holds; u6x L0cap ARM did not break L0).
  - P0 refuse legs (trunc/badEND/garbage/CLI/floors): all rc10.
- Blind Q1-Huffman forging NOT attempted (port enc emits no Huffman;
  Q1 key-model bytes out-of-wall; malformed-forge risk uninformative).
  GAP carried: T5-FROZEN (AUDIT-R26 T5) + R11 must add B2 over-long
  battery (never re-proofed on M36 anywhere — M36-T5 has no B2 leg).

## Primes re-check (task 4): BLOCKED, no definitions in wall
- Allow-list regex search (r0l|r3c|x8vo) over specfinal/ (v2 body +
  appendices E-H) + R19 + AUDIT-R26 + FUZZDEC-R10: 3 hits, ALL
  meta-mentions of BLOCKED/ZERO (R19 §5 + appendix-H folds).
  DECISIONS M1-M36: ZERO hits. Zero DEFINITIONS anywhere.
- Verbatim reads (AMENDLOG 1393L full, DECISIONS 1421L full, R19,
  R26, R10, SPECFINAL S1-S4): no prime shape bytes, no claim-set
  pointer. R19's absence finding EXTENDS to M36-era docs.
- Port-side proxy (reported, NOT substitute): 236 POST-COMP ALL
  SELF-exact, 0 crash, 0 nondet, all veto/refuse/edge directions
  hold except the B2-REFUTE. Oracle half wall-blocked.
- NEED (unchanged): prime shape definitions (bytes) or claim-set pointer.

Next: ledger + COMPVERIFY-R20.md verdict.
