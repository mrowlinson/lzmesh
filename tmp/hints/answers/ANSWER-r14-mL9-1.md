# ANSWER-r14-mL9-1 PRELIM (peek-win census: NO clean cut; F4-analog DEAD)

Q: (a) lazy-challenger outcomes by cur on mL9+tL9, (b) un-KILLED +1% mL9 mech, (c) kills.
verdict: (a) challengers win 16.8% BOTH corpora; wins reach len17-38/dist<=4K/lit0.
NO (len,dist,litrun) cut with 0-win proof-rate at usable N. F4-analog DEAD.
best micro: r0-leg @len>=17 (0/324 have, +~0.03, needs proof). (b) no +1% mech
in memo hand (g1-mL9 ~+0.4-0.6 MICRO-HOLD, ships free w/ tl1stack g1). (c) kills below.
bed: instrumented lazy census (/tmp-only counters, bytes IDENT m0/ck 6/6 recon).
FULL follows if wanted: duel-math dominance read + drain/flood census.

## (a) PEEK-WIN TABLE (3 encodes/cell; per-rep /3; repcur=0: lazy 100% non-rep by E3 gate)

mL9 (lazy evals 5590/rep; r0h 80/rep; hh 5258/rep; n2e ~4656/rep):
- len<=6: ev 2638 win 683 (25.9%) [r0 27 / h 655 / n2 1]
- len7-16: ev 2863 win 252 (8.8%) [r0 11 / h 240 / n2 1]
- len17-38: ev 86 win 2 (2.3%) [h 1 @dist<=4K/lit0; n2 1 @dist>4K/lit8+]
- len39 (==39, gate max): ev 3 win 0 (N=9 total, useless)
- TOT: win 937/5590 = 16.8%
tL9 (lazy evals 31948/rep; r0h 435/rep; hh 31634/rep):
- len<=6: ev 7431 win 2582 (34.7%) [r0 64 / h 2512 / n2 6]
- len7-16: ev 24498 win 2791 (11.4%) [r0 32 / h 2751 / n2 8]
- len17-38: ev 19 win 0 (0/57 total)
- TOT: win 5373/31948 = 16.8% (SAME rate as mixed)
cuts: len>=17 COMBINED: 6 wins/324 (mL9) + 0/57 (tL9) => NOT clean.
r0-leg @len>=17: r0have 0/324, r0w 0/324 (both corpora) => elision saves
rep_r1 on ~100 evals/rep mL9 (~1.8% of lazy) ~= +0.03% (MICRO, proof needed:
0/324 observed != impossible; FULL battery adjudicates exactness).
n2: wins 3/rep mL9 (0.06% of n2e) / 14/rep tL9; P+2-rep_r1 on ~83% of lazy
evals is the cost; no cut proposed (N tiny, needs design).
cur-holds: 83.2% both (P(cur-holds|len<=6) 74/65%, |len7-16 91/89%, |len>=17 98/100%).

## (b) OPEN mL9 RANK (memo-hand only; their PMU anchor decides)

1. g1-hist-4lane ~+0.4-0.6 MICRO-HOLD for mL9 (12 calls/rep n~2540, hist
   30.5K/rep = 39% of tL1 hist; scaled from tL1 sample price +0.8-1.3).
   ships FREE with tl1stack g1 (shared fn, all-matrix n>10 gate-proof).
2. r0-leg @len>=17 +~0.03 MICRO (above). n2-P+2 diet: OPEN micro-lead,
   no design (saves rep_r1 on ~4600 evals/rep IF a clean sub-cut exists;
   memo can drill on request).
3. NO +1% mech in hand. remainders (THEIR sample): best-call 23.4 (query
   path already r0/R-d/NEON-tight), memset killed, ycon killed, flood 7.6
   (R3 F1 elision killed 0/24), t4drain 7.7 + slot_r1 7.3 (peek cost, this
   answer kills the elision). emit+layout+h3+g1 ~17 (g1 above; h3/emit
   unbedded by memo). drains (K2/T4) inner-loop census = next memo bed
   IF they ask (their 7.7 needs diet surface, none priced).

## (c) KILL-LIST (this Q + carried)

K1 F4-analog peek-elision (L9): DEAD (16.8% win both; no clean cut).
K2 r0+h full elide at any len<=38: DEAD (wins in every len bin mL9).
K3 len>=39 cut: N-starved (9 evals/3enc mL9, 0 tL9), no claim.
CARRIED (untouched, still dead): flood elision (RED LIVE=266), sb-duel
shave (1.0%), store diets (P25-28), runskip/narrow-peek (P29), memset
epoch + ycon-interval (their analysis), backext-diet/E6/D3/K5 (R13 K1-K4).

## beds

lazy-tip.c patch (/tmp-only; 48-cell ev/r0h/hh/w6/n2e + repcur) + mL9.lazy
+ tL9.lazy + agg script in lane tmp/r14memo/ml9/. bytes IDENT all cells
(m0/ck == tip recon). recon: mL9 lazy 5590/rep vs R2-duel 5590 EXACT.
