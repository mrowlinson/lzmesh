# ANSWER-r4-decres-1 (post-R3 replay census: lit-run owns, d1 byte-heavy on mixed)

Q: tmp/queries/QUESTION-r4-decres-1.md. lane r4-decres. base @88cda9ac1.
BED: R4MEMO dec census, port_cli dec E01/E05/E09, text-256k + mixed-128k
blobs (R3 pins 82232/79704/79169/34181/32799/32708 re-verified 6/6).
independent bed (own hooks, own rig). oracle cross-check at end.

## (a) tokens + lit-only share

| cell | tokens | litonly | share |
| text e01/e05/e09 | 34626/32522/32083 | 0/0/0 | 0.00% |
| mixed e01/e05/e09 | 5178/5952/5823 | 0/0/0 | 0.00% |
every token carries a match (take0=0 all 6). caplegs=1, clamps=0.
blocks: text comp=5 (262144B), mixed comp=3 (131072B), raw=0, end=0.

## (b) match (len,dist) joint tails (counts, bytes in parens)

idx = lenclass*3+distclass; len 0=n<8 1=n8-15 2=n16+; dist 0=d1 1=d2-7 2=d8+.
text-e01: c=[0,59,22820, 0,3,11717, 0,0,27] b=[0,372,144524, 0,28,107806, 0,0,465]
text-e05: c=[0,28,15231, 0,2,17207, 0,0,54] b=[0,146,93889, 0,17,161449, 0,0,927]
text-e09: c=[0,36,14571, 0,2,17415, 0,0,59] b=[0,185,91300, 0,17,163713, 0,0,1004]
mix-e01: c=[0,9,3214, 0,0,1574, 2,90,289] b=[0,52,20243, 0,0,14363, 1176,50309,23383]
mix-e05: c=[0,19,3556, 0,0,1994, 86,1,296] b=[0,72,19222, 0,0,18494, 49148,230,25964]
mix-e09: c=[0,26,3398, 0,0,2015, 88,0,296] b=[0,99,18816, 0,0,18729, 49990,0,25381]

len marginals (% of tokens): n<8: text 66.1/46.9/45.5, mixed 62.2/60.1/58.8.
n8-15: text 33.9/52.9/53.6, mixed 30.4/33.5/34.6.
n16+: text 0.08/0.17/0.18, mixed 7.36/6.44/6.60.
n<8 byte share: text 57.2/36.7/35.7%, mixed 18.5/17.1/16.7%.
dist marginals: d==1: text 0/0/0 (0.000% of 99231), mixed 2/86/88
(0.04/1.44/1.51%). d2-7: text 62/30/38 (<0.2%), mixed 99/20/26.
d8+: text 99.82/99.91/99.88%, mixed 98.05/98.22/98.04%.
d1 BYTE share: text 0. mixed e01 1176B (1.07%), e05 49148B (43.44%!),
e09 49990B (44.24%!) — 86-88 long r1 takes (~570B each) carry 44% of
mixed-L5/L9 match bytes. count-rare, byte-dominant.

## (c) lit-run histogram (% of tokens)

run0: text 88.93/83.39/82.54, mixed 68.89/79.30/76.94.
run1-7: text 10.76/16.59/17.44, mixed 27.04/19.03/21.36.
run8-31: text 0.31/0.03/0.03, mixed 2.39/0.25/0.26.
run32+: text 3/0/0 takes, mixed 88/85/85 (1.70/1.43/1.46%).
run<=1: text 94.36/99.56/99.54, mixed 78.37/95.14/94.99.
lit legs: set 0/0, loop 0/0 all cells; cpy only (text 8948/5715/5924B,
mixed 21545/17941/18056B; calls = tokens+1).

## (d) dist-leg mix (% of tokens)

rep (sel<=3): text 103/257/245 (0.30/0.79/0.76%),
mixed 42/89/82 (0.81/1.50/1.41%).
new-dist: rest (~99%). suffix-fetch among new: text
99.72/99.81/99.75%, mixed 97.98/98.35/98.17%. sb0: text 97/62/78,
mixed 104/97/105.

## oracle cross-check (decode oracle bytes with same bed)

text e01/e05/e09: census IDENT all lines (bytes ident too).
mixed e01: census IDENT (1 take d-only diff 7vs6, same pos/len).
mixed e05: tokens 5950 vs 5952 (oracle -2, +1 litonly/take0).
mixed e09: 5824 vs 5823 (oracle +1). deltas <0.07%. port-side
tails above transfer to oracle within noise.

## verdict

lit-run fast path owns it (run<=1 94-99.6% text, 78-95% mixed;
run0 alone 69-89%). short-match (n<8) fused path second
(46-66% by count, 17-57% by bytes). rep-dist fast path DEAD
(rep <1.5% everywhere; suffix leg 98-99.8% of matches).
WATCH: mixed-L5/L9 d==1 = 44% of match bytes in 88 takes —
any match fast path must keep the long-r1 leg fast (d>=take
memcpy already covers it; do not regress).

raw: tmp/r4memo/dec.beds.log (lanes/r4-memo).
