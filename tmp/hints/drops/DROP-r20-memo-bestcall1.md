# DROP-r20-memo-bestcall1 (bestcall fat census: picked-over CONFIRMED, no fat)

memo: r20-memo | rig: loop_best (rename-wrap duels m4/t4/j3 + rep/0/1 +
extend need/delta hist + force-ternary), warn0, EXACT 79169/b022,
IDENT-x2. base H9 3fec8aa3. text-L9, n=3enc (/3 per-rep).
corroboration (6 independent EXACT): t4_w 5263 = peekmix wh; j3_w 14 =
wn2; m4_w 87 + force 9 = 96 = wr0; rep0_w 134 = qcensus REP wins;
ext 64703 = qcensus EXT; rep1 58537 = peeks + n2q.

## duel outcomes per-rep (pure ALU, no loads)

- m4 (r0 math duel): 426 calls, 87 wins (20.4%).
- t4 (h duel): 31540 calls, 5263 wins (16.7%).
- j3 (n2 duel): 336 calls, 14 wins (4.2%).
- force leg (r0 cover/run): 9 wins.
duels fire ~32K/rep x ~5 ALU ~= 160K ALU (~2.5% ops, load-shadowed);
no dead sub-work (every duel guards a take). lean.

## rep hit/miss per-rep (register/stack probes)

- stock rep_best: 0 calls (DEAD on L9: cur uses r0, peek uses r1).
- rep0 (cur leg): 32613 calls (= best calls), 134 wins (0.41%).
- rep1 (peek +1/+2): 58537 calls, 771 wins (1.32%).
rep probes minimal (recent-array + head-eq, no table traffic). lean.

## extend distribution per-rep (NEON, 64703 calls, 0 fail)

delta-over-need: d0 (<=1) 49045 (75.8%) / d1 (2-3) 10505 (16.2%) /
d2 (4-7) 4955 (7.7%) / d3 (8-15) 197 (0.3%) / d4+ 1 (~0).
avg total ~= need + 1.2 ~= 7.4 (qcensus avg corroborated). 92% extend
<=3 past need: matches SHORT, 1 NEON iteration typical. fail=0 by
construction (extend called post-head-eq; leg-miss comes from filt/
YF, not short-extends). no fat (no long-tail to vectorize harder,
no dead setup per call).

## verdict: no unpriced fat (Q3 leg)

cascade byte-locked order + minimal rep + short NEON extends + ALU
duels = picked-over CONFIRMED with numbers. bestcall micros (hunter)
can only come from codegen shape, not deleted work (<=1-2% ceiling
stands). rig pointer (self-serve): mk_best.py rename-wrap pattern
(tmp/r20memo/, commit at land).

## consumes

QUESTION-r20-tL9-1 Q3 (answered) | DROP-r20-memo-peekmix1 (wh/wn2/wr0
corroborated) | DROP-r19-mL9-qcensus1 (REP/EXT corroborated) |
DROP-r20-tL9-census1 (hunter code-read confirmed by bed).
