# ANSWER-x-tc2rework-2 (V-lit under merge-7: 257 STORE + 632 STORE + 550 SERVE-reclass + 1193 STORE)

LANE lanes/x-tc2rework. BASE 8deb6b13 (stock = dc7d85b5 + TC2N=0; trial = dc7d85b5 default). ORACLE oracle_probe. TAKES mb_takes, takes-frame m0 absolute. BEDS tmp/xm1/b2_vlit.py + b2b_550.py + b4_tc4.py. ZERO port/src. Lift-scan (port-trace holders) NOT run; substituted oracle-side KO@W causality (answers same question: does oracle read W?).

## ask-1: re-bed trio vs merge-7 (oracle-from-W / port-from-W / lcp / KO@W)

- s04 W257 (laneQ607): oracle take#46 (607,0,3,350) S=257. stock-from-257 NONE. trial-from-257 NONE. lcp(257,607)=3. KO@257: ntakes 23929->23931 firstdivs[46,47..], from-257 GONE. Port covers Q607 in takes #44/45/46 (598/604/609), never serves 257. VERDICT: genuine STORE-miss, persists stock+trial. #46 = cell first-div.
- s03 W632 (laneQ1027): oracle take#107 (1027,0,3,395) S=632. stock NONE. trial NONE. lcp(632,1027)=3. KO@632: ntakes 3842->3839 firstdivs[51..] (W632 also feeds earlier takes), from-632 GONE. Port take#106 (1024,1,3,1013) covers. VERDICT: genuine STORE-miss, persists stock+trial. #107 = cell first-div.
- s07big W550 (laneQ942): oracle-from-550 NONE anywhere. lcp(550,942)=0 (not a candidate at lane-Q). Takes at Q942: oracle has NO take at 942 (#77 ends 945, next #78 at 973); port stock+trial #78 = (942,0,3,654) S=288 (port-EARLIER-Q OVERFIRE, cf Q-x-e09bulk-1 census o(973,31,3,874) vs p(942,0,3,654)). KO@550: firstdivs[28..] (early-region effect, not first-div class). VERDICT: RECLASSIFIED Y/query-side (finder-floor overfire at 942), NOT V-lit. Lane-frame "V" label was frame artifact (takes-frame has no take@942 oracle-side; A-w-consume-2 already flagged 550 unmapped).
- s07small W1193 (Q1263, tail #115): oracle take#115 (1263,0,3,70) S=1193. stock NONE. trial NONE. lcp(1193,1263)=3. KO@1193: ntakes 686->684 firstdivs[115,116..] exact, from-1193 GONE. Port take#114 (1260,10,3,549) covers both envs. VERDICT: genuine STORE-miss (V-lit datum #4). #115 = trial first-div.
- Y controls: s03 W1459 + s13 W689: oracle-from-W NONE, port-from-W NONE anywhere; KO firstdivs far ([491..], [215..]), not first-div class. V/Y separator holds oracle-side: V served-from-W at first-div + KO-causal-there (3/3: 257/632/1193); Y never-served + KO-far (2/2).

## ask-2: serve-fix pattern per cell (does storing the single off2 heal takes?)

- Single-off2 graft-store not directly runnable black-box (no force-store knob). Substituted full-store bed (trial+TC4, stores all TC skips incl V-lit): s04 #46 HEALED (c4fd[3592,5611,12387], takes 23885->4), s03 #107 HEALED (c4fd[3215], takes 3147->1), s07small #115 HEALED (c4div 0, takes 511->0, byte-IDENT). 3/3 V-lit first-divs heal under store-more. Takes-deltas = the heal attribution.
- s07big-550 needs NO store (query-side; fix = finder-floor at Q942 if pursued, out of TC2 scope).
- con1 per-cell verdict: 257/632/1193 all STORE-leg; no query-side dominance (lcp 3/3, KO-causal 3/3, port-underfire 3/3).

## ask-3: s07-n4095 post-merge status

- Still DIV e09 (residue-listed): o2395/s2397/t2399. First-div stock take#15, trial take#115. Leg STORE (V-lit W1193; TC4-IDENT proves stores-sufficient, no finder/framing companion needed).

## verdict

STORE 257 + 632 + 1193 (bedded 3/3: oracle-reads + port-misses + lcp3 + KO-causal + TC4-healed). SERVE 550 (reclassified: lcp0 + port-overfire@942, no oracle take there). s07small DIV leg = STORE. No per-cell serve-fix needed beyond the full bit2 rule (HINT-TC4FULL-M1X banks all three tails at once).
