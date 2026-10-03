# DROP-r18-tL9-shadow1 (Q2 self-serve: 85-98% of 1.67M table stores never queried)

lane: r18-tL9 | tip D21b 65ad1f37 | text-256k L9 per-rep, bytes EXACT m0=79169.
rig: shadow last-writer/queried bed (NVME shadow/, 50 store + 14 read hooks,
-O2 warn 0, -n 1). writers 1=flood 2=span 3=direct 4=g6 5=C1 6=skip 7=win.

## SHADOW
- q=84743 query-loads (r0/r1 tiers + O4 + C1-snaps; stock/h1only never exec, noted).
- stores: flood=786405 (262135x3 EXACT) / span=688527 (229509x3) / direct=193416
  (64475x3 -9 tails) / g6=0 (L1-path only, correct) / C1=239 / skip=0 / win=0.
- dead (overwritten before ANY query): flood=668457 (85.0%) / span=676008 (98.2%) /
  direct=190330 (98.4%) / C1=1. total ~1.53M/1.67M = 92% jointly-dead.

## reads
- dead-ness is CAPACITY (85K queries vs 1.67M stores over 1MB hash), not just timing.
- elision needs FUTURE knowledge (no query before next overwrite) or provable pattern;
  same-value (flood i then span i) needs load+compare ~= store (wash); intra-call
  self-collision needs written-set memory. no hunter-side elision condition found.
- consumes as Q2 input for memo Q1 (order proof): which dead class is provably cuttable?
- lane stacks SIMD next (independent, banked 1-2%) while fusion design matures.

## consumes
- QUESTION-r18-tL9-1 Q2 (this bed answers it hunter-side; memo Q1 pending).
- DROP-r18-memo-overlap1 (span SUBSET flood) | DROP-r18-memo-pmu2/Q1b (hunt jointly-dead).
- DROP-r18-tL9-census1 (volumes corroborated: flood/span/direct iters EXACT).
