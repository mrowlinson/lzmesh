# ANSWER-p27slot-1 (slot1x-ever scope: SPAN-only vs all-writer)

Sim (slotfrag.py, base-path PROV replay, 1072 roster, gate IDENT 1072/1072)
+ knob (p27probe ALLW mode, live ground truth). Shared-big in both
(h2/h1 share big slots — matches your resweep).

## 1. frag + prize, both definitions

(a) SPAN-only: frag 748, prize 7,922,128 (small 8,698 / big 7,913,430),
frag>0 in 303 cells. (7,887,508 + 34,620 mixed-anchor = spanfrag + anchor.)
(b) all-writer: frag 748, prize 13,822,595 (small 1,981,023 / big
11,841,572), frag>0 in 303 cells.
Knob per-leg prize (a): h3 8,880 / h2 8,829 / h1 7,905,021.
Knob per-leg prize (b): h3 1,981,497 / h2 1,981,431 / h1 9,861,078.
Knob DIV: x7 12 / b7 12; per-leg x3/b3 3, x2/b2 6, x1/b1 2 (sets IDENTICAL).

## 2. divergent cells: ZERO

Per-cell frag(a) == frag(b) on 1072/1072. frag>0 in exactly one: 0.
All +5.9M (b)-extra skips hit DEAD reads. Top prize-delta cells (all
frag 0/0, dead-read skips only): s63-n262144 +179,325 / s51-n262144
+178,587 / s69-n262144 +174,720 / s2001-n262144 +173,178 /
s33-n262144-alphabet +104,568 (all -e09).
First-fragile census (303 cells; reader class always 8 by construction;
base writer 303/303 cls-8; stale writer): void(never-written) 129,
flood 66, skip 59, peek 17, lazypre 16, pos0 8, drainpm 5, n2lit 2,
takem 1. E.g. s67-n49 r5@(1,937):6/c8->void; s67-n60 r7@(1,459):23/c8->void.
Live-path footnote: knob DIV sets swap one cell (s67-n60 x7-only /
s67-n49 b7-only, both frag 3/3 under BOTH rules) — second-order
divergence, sim-identical.

## 3. Verdict: stage (a)

(b) adds 5.9M dead-read skips with zero predictive gain (frag-identical
per-cell, knob DIV 12 both). (a) suffices; run (b) only as a
belt-and-braces column (knob supports both: LZMESH_P27_ALLW=1).

GATES: (a) xchecks spanfrag.tsv 0 mismatches (1071 common); (b) prize
vs knob s27 exact 971/1072 (101 diverged-IDENT, bytes IDENT / store
stream differs — mechanism proven on text + s08); v1->v2 probe rebuild
(a) 0 changes; text (b) prize 95,520 EXACT sim-vs-knob with conserved
store stream (st8 593,007+95,520=688,527, all other classes same).
Caught + fixed own sim aliasing bug mid-wave (seen-set mutated before
decision; knob broke the tie). BEDS: tmp/p27memo/{mkp27.py,slot1x.py,
slotfrag.py,slot1x.tsv,slotfrag.tsv} on lanes/p27-memo. LOCAL, no Air.

## NEEDS

N1 HELD (lane holds FULL gate; 12-pin shape if built). N2/N3' stand.
