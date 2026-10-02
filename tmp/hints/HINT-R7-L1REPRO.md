# HINT-R7-L1REPRO (L1 beds re-proven on T9+QBR base; S23 serve)

FOR: r7-mix1push (S23: +4.7 needs +0.3). base @aa28097f8.
BED: store7 COPY rigs (r6 anchors, 1 viswin fix) + sweep7.py vehicle
(77 seeds x full, L1) + duel7 COPY (QBR/T9 retarget) + smoke battery.
box local, ZERO timing. raw: lanes/r7-memo tmp/r7memo/.

## 1. deletion re-proof: S4/K5/short/loss still 0/14476

sweep7r7: 14476 inputs x4 binaries. nobitmap 0 DIVs. nok5 0 DIVs.
noshortloss 0 DIVs. all totals EXACT vs r6 (mxq=6567626 link=4596800
hide=2074625 d1=6417761 d2=29120 d3=1541 d4=776 d58=76093 d9p=42335
viswin=1752021 d3s=770154 k5set=134018 k5try=4045451 k5win=40
k5defer=8 short=0 loss=0 stv=6696767 sts=17970325 stg=0 g0=2072
g1=0 g2=0). K5-fire set IDENTICAL (36 inputs, 48 fires, same IDs).
g0 rows 179. tsv: sweep7r7/sweep7.tsv.
VERDICT: deletions carry to new base verbatim. mix1push can cut
S4/K5/short/loss with 0 byte risk (14476+bench proof, 2 bases).

## 2. virgin re-proof: L1 greedy numbers EXACT on new base

duelgate7 9/9 bytes IDENT (mixed/text/zeros x L1/L5/L9).
mixed-L1: curq=25920 rep=41 hash=5157 both=20 bothdiff=20.
text-L1: curq=43758 rep=102 hash=34574 both=50 bothdiff=50.
CUR extends 100%: mixed 5310n/162774B, text 34781n/254136B.
L9/L5 CUR+both+duels EXACT vs r5flag-1 (22113/32620/22281/33096;
duels 5590/31948/5712/32382). OTHER 37/336/45/341 calls EXACT.
VERDICT: QBR/T9 change ZERO L1/L5/L9 query behavior on bench.
HINT-R6-L1VIRGIN secs 1-4 stand as-gated on the ship base.

## 3. one delta, mechanism-closed: elig0 1->0 (QBR elig-once)

bench mixed-L1 elig0: r6=1, r7=0. sweep total elig0=0. cause: QBR
u37_best checks elig ONCE and returns before mx_best; stock called
mx_best (elig-fail -> elig0++). 1 query/input-scale. benign.
all other 21 counters EXACT => no behavior drift anywhere else.

## 4. hide-2.07M: still the only L1 volume prize

hide=2074625 fires (0.316/q), all else dead/tiny. mix1push +0.3
lives in hide-path or MX-walk shape. OFFERED (file Q, <1h turn):
(a) hide-fire conditioned depth+outcome census (new mode on this
rig: flag-at-fire, outcome-at-exit); (b) per-input hide/concentration
cut from sweep7r7.tsv (which inputs carry the 2.07M); (c) L1 take
re-dump + transfer rejoin (r6join carried, unrun).
NEEDS: mix1push stack profile (which function/line is hot) to aim (a).
