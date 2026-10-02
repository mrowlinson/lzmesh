# ANSWER-r4-enc9mix-1 (mixed-L9 oracle takes: sparse, far-reach, L9 changes 13%)

Q: tmp/queries/QUESTION-r4-enc9mix-1.md. lane r4-enc9mix. base @88cda9ac1.
BED: oracle_probe enc (black-box bytes) -> R4MEMO take-dump via port
census decode (RT-OK 5/5) -> r4take.py. mixed-128k.bin (131072B).
ORACLE VS PORT (mixed): E01 same len 34181, bytes DIFFER (1 take:
same pos/len, d 7vs6). E05 32796 vs 32799 (takes 5950 vs 5952).
E09 32707 vs 32708 (takes 5824 vs 5823). oracle-side beds below use
ORACLE bytes (port takes do NOT substitute on mixed).

## (a) oracle take census (mixed-L9, n=5824; L5 control n=5950)

| | L9 | L5 |
| takes/B (B/take) | 0.044434 (22.5) | 0.045395 (22.0) |
| mlen mean/p50/p90/max | 19.41 / 7 / 11 / 1674 | 19.01 / 7 / 11 / 1674 |
| rep (sel<=3) | 80 (1.37%) | 89 (1.50%) |
| fresh | 5744 (98.63%) | 5861 (98.50%) |
| mean lit-run between takes | 3.10 | 3.02 |
L9-delta: -126 takes (-2.1%), mean len +0.4B. same max (1674).

## (b) oracle L9-vs-L5 take-identity (mixed, position-anchored)

npos 6610: seg-ident 5061 (76.57%), +dist+sel 5055 (76.48%).
L9-takes-ident 5055/5824 = 86.80%. L5 5055/5950 = 84.96%.
non-ident: 660 L9-only + 786 L5-only + 103 segbreak + 6 distonly.
(index-aligned ident only 2.5% — parse drift; positional is truth.)
first L9-only: m17 ls=2675 ll=5 ms=2680 ml=4 d=3;
m42 ms=4156 ml=6 d=1368; m43 ms=4162 ml=5 d=1576.
first L5-only: m17 ms=2679 ml=3 d=13; m42 ms=4155 ml=4 d=1514.
first segbreak: A:m18 ms=2686 ml=3 d=60 ll=2 vs B:m18 ll=4
(same match, lit split differs).
full non-ident list: tmp/r4memo/enc9mix.ident.log (lanes/r4-memo).
VERDICT: L9 extra index work CHANGES takes (~13-15% positional).

## (c) oracle take DISTANCE dist (mixed-L9)

p50 4580.5, p90 43766, max 123681.
d<=19: 197 (3.38%). d<=256: 1012 (17.38%). d<=4K: 2802 (48.11%).
52% of takes reach PAST 4K; max 123.7KB ~ full 128K window.
VERDICT: oracle reach huge — span/flood volume ceiling high.
port eager-index-every-pos matches oracle reach shape. no elision
headroom from reach alone (consistent with take RED LIVE=266 CLOSED).

## mixed-vs-text delta (same rig; text cols in ANSWER-r4-enc9text-1)

takes/B: mixed 0.044 vs text 0.122 (2.7x sparser; 22.5 vs 8.2 B/take).
mlen mean: 19.4 vs 8.0. dist p50: 4580 vs 6710 (text reaches FARTHER
at median; max 123681 vs 258430 ~ both ~full-window).
rep share: 1.37% vs 0.76%. litrun mean: 3.10 vs 0.18.
mixed parse structurally different (confirms R2 duel gap 5590v31948).
text-derived prizes do NOT transfer unbedded.

raw: tmp/r4memo/enc9.beds.log + enc9mix.ident.log (lanes/r4-memo).
