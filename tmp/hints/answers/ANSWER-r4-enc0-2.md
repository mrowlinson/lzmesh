# ANSWER-r4-enc0-2 (oracle L0 blocks: IDENT to port, keep everywhere)

Q: tmp/queries/QUESTION-r4-enc0-2.md. lane r4-enc0. base @88cda9ac1.
BED: oracle_probe enc E00 black-box bytes (text 138269B, mixed 87875B)
-> r4frame.py header walk. oracle bytes IDENT port bytes 2/2 (len +
bytes). independent walk below is oracle bytes; port census
(ANSWER-r4-enc0-1) cross-checks.

## (a) oracle block boundaries vs port u20 schedule

oracle text: 6 COMP blocks, ds=[16385,32768,62448,62448,62448,25647].
oracle mixed: 4 COMP blocks, ds=[16385,32768,62448,19471].
split points IDENTICAL to port u20 schedule (byte-ident blobs ->
same splits necessarily; walk confirms ds-for-ds).

## (b) per-block kind + fo/ds, oracle vs port decisions

oracle text: all HUF-COMP. fo=[8665,17301,32883,32906,32910,13543],
bo=15 all. blk lens fo+10 = [8675,17311,32893,32916,32920,13553],
+END = 138269. walk trail 0.
oracle mixed: all HUF-COMP. fo=[11427,21722,43068,11617], bo=15 all.
lens [11437,21732,43078,11627], +END = 87875. trail 0.
COMP/RAW divergences oracle-vs-port: 0 (blobs ident; 0 RAW either
side). RAW-collapse blocks: none.

## (c) TIER-2 margin (sum(blklen+10)+1 vs n)

text: outpos 138268 vs n 262144. margin 123876 (47.3% of n).
mixed: outpos 87874 vs n 131072. margin 43198 (33.0%).
per-block COMP-vs-RAW edge distance ((bs+5)-(fo+10)):
text [7715,15462,29560,29537,29533,12099], mixed [4953,11041,19375,7849].
closest block still 4953B from the RAW-collapse edge. NOWHERE near.

## verdict

keep-path ~100% CONFIRMED on oracle side too (10/10 COMP, margins
33-47%). decline-path spend pure overhead on these cells.
keep-first restructure safe-shape. no schedule divergence (0 blocks
of delta). no oracle-COMP/port-RAW splits (or reverse).

raw: tmp/r4memo/enc0.beds.log + r4frame.py (lanes/r4-memo).
