# ANSWER-r5flag-2 (wins clen<=24/14; sbmg sign exact; peek-win extends 0)

Q: tmp/queries/QUESTION-r5flag-2.md. lane r5-flagship. base @af5324c8.
BED: same COPY as ANSWER-r5flag-1 (R5DUEL rows + T4TAKE + take-dumps).
GATES: bytes 4/4; outcomes == R2 exact (mixed-L9 4653/38/896/3,
text-L9 26575/96/5263/14); T4 join miss 0/4.

## (a) clen x outcome joint (lazy entries)

mixed-L9 (5590): stays win-free above clen 24.
clen 3-5: n=2126 stay=1512 r0=25 h=588 p2=1
clen 6-8: n=2482 stay=2176 r0=13 h=292 p2=1
clen 9-12: n=830 stay=815 r0=0 h=15 p2=0
clen 13-16: n=63 stay=63
clen 17-24: n=37 stay=35 h=1 p2=1
clen 25+: n=52 stay=52
max clen among challenger WINS = 24 (h-win). stays above: 52.
text-L9 (31948): max win clen = 14 (h-win). stays above (clen>14): 94.
clen 3-5: n=5318 stay=3212 r0=58 h=2044 p2=4
clen 6-8: n=18831 stay=15710 r0=34 h=3082 p2=5
clen 9-12: n=7164 stay=7022 r0=4 h=133 p2=5
clen 13-16: n=616 stay=612 h=4
clen 17+: n=19 stay=19
VERDICT: YES, a ceiling exists: mixed wins clen<=24 (52-0 above),
text wins clen<=14 (94-0 above). margin-keyed filter has an existence
proof; cut shape is the tables above (per-row logs on branch).

sb-duel margin x outcome (L9 hhave only; sbmg = 4*Dlen - Dsb - 4):
mixed-L9 (hhave 5258): sbmg<=0: n=4339 stay=4323 r0=13 h=0 p2=3.
sbmg 1-4: n=333 h=328 r0=5. sbmg 5-16: n=401 h=396 r0=5.
sbmg 17+: n=185 h=172 r0=13.
text-L9 (hhave 31634): sbmg<=0: n=26334 stay=26263 r0=57 h=0 p2=14.
sbmg>0: n=5300 h=5263 r0=37.
LAW (exact both bands): h-win <=> sbmg>0 AND r0-leg lost. 0 h-wins
at sbmg<=0 over 30673 rows; sbmg>0 loses only to r0-first (60 rows).

## (b) peek-query cost share mixed-L9

slot_best@+1 calls: 5590 == duels (no short-circuit, R2 reconfirmed).
hit rate: 5258/5590 = 94.06%. duel-win rate: h 896/5590 = 16.03%
(+ r0 38, p2 3; stays 83.24%).
extends from peek wins: ZERO post-win extension. T4 join 934/934
(+1 r0+h wins): take m == P+1, take len == winner len, miss 0.
(text-L9: 5359/5359 eq. L5: 778/778 + 5115/5115 eq.)
query-time extends inside +1 window: 5416 calls / 91540B
(0.97/duel, mean 16.9B). text-L9: 32162 / 238500B (1.007/duel, 7.4B).
VERDICT: peek-filter prize = the 5590 queries (12.5% self per lane
xctrace), NOT post-win takes (emit as-is, 0 extends). filter key
candidates: clen ceiling (24) or sbmg sign (needs hdist — same
query; no save) — clen-only is the query-skipping shape.

## (c) oracle transfer at high-clen stays: 100%

mixed-L9 clen>24 stays: 52/52 Y, 0 NA. text-L9 clen>14: 94/94 Y.
VERDICT: high-clen stays oracle-shared. a stay-preserving filter
at these positions is take-safe by transfer.

raw: lanes/r5-memo tmp/r5memo/duel5/ (R5DUEL rows + T4 + bytes).
