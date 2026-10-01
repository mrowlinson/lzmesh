# ANSWER-r2enc9-1: duel census by band + margins + short-circuit map

VERDICT: (a) census bedded, oracle-transferred (text 100%; mixed chw
781/784 + 935/937; strict-h 39/44/5/6 ALL transfer incl mixed). Hash
@+1 wins 12.9-16.5% of duels; rep legs <=0.72%; stays 83-86%.
(b) blowout (margin>4 = 1-len-byte quantum) 59-71% of hash wins;
rep legs 40-60%. (c) SHORT-CIRCUIT MAP: +1 hash QUERIES never skip
(hashq==duels, pre-probed); win-fns skip via else-if (mg counts ==
win counts); +2 probe skips exactly when +1 wins (P2Q==STAY+P2W);
L9 peek-stores outcome-gated (TC skips 108/110 r0-wins text-L9).
Oracle legs are black-box-unobservable; transfer is outcome-level
(take-identity, P30 precedent) — direct leg attribution impossible.

BED: enc.c COPY (mkduel.py, 11 edits+2 reps, 0 warn) + duel-census CLI
+ stock T4TAKE/T4PEEK traces + takejoin_r2.py (mb_takes TRUE walk +
carried recents, takedec3 vendored from tmp/z-s13take/). Box local,
ZERO timing. GATES: duel-census bytes == port bytes 4/4; T4TAKE ==
mb(port) 100% all bands (T4TAKE m := Q = start+run, proven);
T4PEEK count == duels 4/4; win+stay == duels 4/4 (exact);
local oracle bytes == matrix (text IDENT, mixed DIV same sizes).
Beds tmp/r2memo/{mkduel.py,duel-census.c,duel.tsv,t4-*.txt,
takejoin_r2.py,takejoin.tsv,takedec3.py} on lanes/r2-memo
(enc_duel.c regenerable, not committed).

## 1. (a) duel-leg win census by band (lazy-duel positions only)

Band def = code region (chave NEW, m1<40, lazy armed, no J4 Hitler):
duels text-L5 32382 / text-L9 31948 / mixed-L5 5712 / mixed-L9 5590.
Probes: r0have 446/435/80/80 (1.4%); hhave 23605/31634/2883/5258
(L5<L9: 7B-tier gate; text-L9 hhave 99.0%).

cell | rep0@+1 | hash@+1 | rep0@+2 | stay | strict-h (rate of hash)
text-L5 | 106 L2 (0.33%) | 5009 L2 (15.47%) | 15 (0.05%) | 27252 (84.16%) | 39 (0.78%)
text-L9 | 96 = 9 force+87 m4 (0.30%) | 5263 sb (16.47%) | 14 (0.04%) | 26575 (83.18%) | 44 (0.84%)
mixed-L5 | 41 (0.72%) | 737 (12.90%) | 6 (0.11%) | 4928 (86.27%) | 5 (0.68%)
mixed-L9 | 38 = 13+25 (0.68%) | 896 sb (16.03%) | 3 (0.05%) | 4653 (83.24%) | 6 (0.67%)

ZERO cells: L9 u3_score rep/hash legs 0/0 all bands (P22 "score-duel
DEAD" reconfirmed: all L9 hash wins sb-duel, all L9 rep-math m4).
Strict-h def: hash@+1 win with rep@+1 evaluated+lost (+2 never runs
after +1 win, P2Q proof below). Trace positions == counters exactly.

TRANSFER (take-identity at duel outcomes): text-L5/L9 100%
(chw 5130/5130, 5373/5373 — IDENT bytes); mixed-L5 chw 781/784,
mixed-L9 935/937. Non-transfers: L5 m=42511 NEW12 (oracle: no take),
m=58059 NEW154/d439 (oracle: run0 len24/d3981), m=127771 NEW13
(oracle: no take); L9 m=18264 REP1007/d1 (oracle: NEW1007/d1 — span
agrees, coding differs), m=58059 same as L5. m=58059 shared L5+L9 =
hardest duel position this corpus. Strict-h transfers 39/39, 44/44,
5/5, 6/6 — none of the non-transfers is strict-h.

## 2. (b) score-duel margin histogram (native units; quantum Q=4)

Q=4 = one length-byte in every duel math (4*len terms; L2/MATH
4*(clen-n1len), sb 4*Dlen, score 4*len). Buckets <=0/1/2/3/4/
5-8/9-16/17-64/65+. Bucket0 == 0 everywhere (strictness holds).
Blowout = margin>4.

text-L5REP (106): 0,18,11,13,16,31,17,0,0 — blowout 48 (45.3%)
text-L5HASH (5009): 0,541,497,442,392,1159,1259,719,0 — blowout 3137 (62.6%)
text-L9M4 (87): 0,17,9,12,12,30,7,0,0 — blowout 37 (42.5%)
text-L9SB (5263): 0,638,573,500,429,1180,1227,716,0 — blowout 3123 (59.3%)
mixed-L5REP (41): 0,3,6,3,4,11,3,0,11 — blowout 25 (61.0%)
mixed-L5HASH (737): 0,40,46,61,66,164,188,99,73 — blowout 524 (71.1%)
mixed-L9M4 (25): 0,2,6,3,4,8,2,0,0 — blowout 10 (40.0%)
mixed-L9SB (896): 0,93,79,76,80,199,197,99,73 — blowout 568 (63.4%)
P2 (14/15/6/3): mostly close (text-L9: 0,2,2,5,1,3,1,0,0).
READ for compare-shave: hash-duel margins are majority-blowout;
an exact-decision shave keyed at Q=4 covers 59-71% of hash wins
with a rest-duel fallback. No heuristic implied or bedded.

## 3. (c) short-circuit exhibit (behavioral, counts)

- +1 hash QUERY (slot_best/mx_best): hashq == duels on all 4 bands
  (31948/32382/5712/5590). Probed BEFORE the duel => NO short-circuit
  possible without reorder. COUNTEREXAMPLE to "won duel never executes
  later legs": every rep0@+1 win (106/96/41/38) still executed the +1
  hash query + its win-fn evaluation slot (rep-win checked first, hash
  never evaluated — see next).
- win-fn EVAL: else-if chain => later legs never evaluate after a win
  (construction; corroborated: mg rows sum == win counts exactly).
- +2 PROBE (rep_best@+2): P2Q == STAY+P2W exactly (26589=26575+14;
  27267=27252+15; 4934=4928+6; 4656=4653+3) => executes IFF +1 lost:
  short-circuit EXISTS and is exact.
- L9 peek-STORE: outcome-gated (F3/TC). text-L9: cur-win store 26575,
  h-win store 5263, r0-win skip 108/110 (TC: cdist>19; 2 near-rep
  kept), +2-win omit. do=31840 skip=108 tc=108. Stores skip; queries
  don't — fuse prize is on the query side.
CORRECTION to Q exhibits: the L9 +2 win predicate is j3_p2_win
(enc.c:12822, SHARED with L5), not an M4 function — M4 gates the leg
(m4_on), J3 decides. L9 +2 margins measured under j3_cost above.

NEEDS: N1 lane holds FULL byte gate on any duel-shave variant
(filed to gate-queue). N2 Air medians adjudicate (no timing here).
Staged on ASK: strict-h position list (39+44+5+6 ms); per-duel
len/dist joint (shave-key drill); m=58059 boundary-shape drill.
