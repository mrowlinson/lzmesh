# ANSWER-x-tc2rework-2-ADD1-M1B-2026-09-26 (lift holders 257/632/1193 + 550 DISPUTE: V-shadow, TC4-adjudicated)

BASE tmp/wt-m1x-base @ 8deb6b13. BEDS tmp/hint-m1x/x2,x2b,x2c,x4,x5. ZERO port/src. Sibling (tmp/xm1) ran no lift-scan; this ADD supplies holders + disputes the 550 reclass with a decisive bed.

## NEW: lift-scan exact-holders (base port, KO=i XOR, oracle-dist match)

- s04-257 @Q607 (atlas SOLE (3,350,257); KO@257 oracle loses take, base-KO noop): 9 lifts [110,111,112, 159,160,161, 252,253,254] = 3x 3B-head clusters incl cur110. Same signature as 269 (A-w-consume-1). STORE-SHADOW.
- s03-632 @Q1027 (atlas SOLE (3,395,632); KO lost / base noop): 7 lifts [155,156,157, 169,170, 628,629] = cur155 cluster + W-adjacent 628/629 (key-overlap evict shape, cf 230-lift). STORE-SHADOW.
- s07-1193 @Q1263 (atlas SOLE (3,70,1193); KO lost / base noop): 10 lifts [563,564,565, 810,811,812, 854, 1188,1189,1190] = cur563 cluster + W-adjacent 1188-1190 + mid clusters. STORE-SHADOW (V-lit #4).
- Concur sibling STORE 257/632/1193. Serve-fix = store off2; holders above = shadowers removed.

## DISPUTE: 550 is V-side (shadow-cast), NOT Y/query-side. TC4 adjudicates.

- Sibling evidence (lcp(550,942)=0, no oracle take@942, KO-firstdiv[28..]) is all TRUE but misread: 550 is not a SERVE-read, it is a SHADOW-read.
- Dual-causal proof (x2b): (a) oracle KO@550 -> k#78 = (942,0,3,654) = PORT SHAPE EXACT (skip vanishes when byte550 flips; clean-oracle skips SOLE candidate 288, lcp(288,942)=3). (b) port KO@288 -> (942,31,3,874) = ORACLE SHAPE EXACT. Mirror-symmetric. Collision noise does not mirror.
- Frame note: lcp(549,942)=lcp(549,941)=lcp(550,941)=0 (TCTRACE/takes +/-1 all zero) = walk-and-fail shadow signature.
- ADJUDICATION (x5): trial+TC4 (stores 550, stores-only change) @m942 = (942,31,3,874) = ORACLE#78 EXACT; bytes 38106 gap -1. Query-side overfire would NOT heal under store-more. 550-store -> skip@942 -> heal. V-side CONFIRMED.
- Residual: TC4 stores many skips; 550-only substitution needs force-store knob (none black-box). Strength = dual-causal, single-store pending lane-side.
- Taxonomy fix: 3 classes, not 2: V-serve (257/632/1193/269/1020/1655: oW=1) / V-shadow (550: oW=0 + KO-flips-disputed-take + TC4-heals) / Y (329/689/1459: oW=0 + KO-far-or-zero, TC4-irrelevant-there).
- Fix implication DIFFERS from sibling: 550 wants STORE (heals #78 under full rule already-bedded), not finder-floor. No separate 550 work item: full bit2 rule covers it.

## Y-KO replication (concur query-side, 1 caveat bedded)

- KO@329: takes IDENT (107->107, lost 0). KO@689: IDENT (6620->6620, lost 0). Takes-irrelevant. (x4)
- KO@1459: lost 2 (o#491 (2933,1,3,2023) + o#492 (2937,0,3,134) -> k#491 (2933,4,3,134) same span; matches INTACT lcpK=3, lcp(1459,2934)=0). Downstream slot-collision re-route, NOT candidate-role (far from any div; cf 550: flips THE disputed take to port shape). Y verdict stands with caveat recorded.

## s07 status: concur DIV gap2 fd#15 STORE (joint IDENT prediction FAILED)

- o#15 (323,23,3,77) S269 vs b#15 (323,24,3,109) S238 = A-w-consume-1 datum EXACT under merge-7. Trial heals #15 (fd->115) = functional store-side confirm.

## verdict

STORE 257/632/1193 (holders supplied) + STORE-shadow 550 (dispute bedded, TC4-decided). Sibling full-rule program covers all 4 (no separate finder item for 550).
