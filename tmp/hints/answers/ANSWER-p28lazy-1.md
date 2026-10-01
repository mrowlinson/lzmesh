# ANSWER-p28lazy-1 (LAZYPRE slot1x per-site split + stale census)

Sim: lzslotfrag.py (PROV replay, CLS-2, 4 rules: slot1x + s-h3/s-h2/s-h1
single-site; seen-set fed by ALL cls-2 stores like the knob). Site
attribution: cls-2 S-subsequence grouped small-anchored (every direct
call emits h3-small first; same-pos repeat calls observed, e.g.
s00-n22 2 identical ins=13 triples, so same-ins runs are NOT call
boundaries). 706/706 IDENT, badruns 0. Xcheck: frag/prize-slot1x vs
lz-gate.tsv 0 mismatches (6160/854 EXACT).

## Need 1: per-site split over the 706 gate cells

| rule | prize | frag | frag>0 cells |
| slot1x (all) | 6160 | 854 | 706 |
| s-h3 (3B small) | 1972 | 222 | 183 |
| s-h2 (5B big) | 1972 | 138 | 115 |
| s-h1 (7B big) | 2216 | 251 | 247 |

Prize partitions EXACT (1972+1972+2216=6160): h1 carries the most
(36%), h3/h2 tie (32% each). Frag does NOT partition (222+138+251=
611 < 854): 243 fragile reads need multi-site skips (no single-site
rule flags them). Full-1475 per-site prize: h3 1972 / h2 1972 /
h1 6108 -- the 3,892 dead-read prize is 100% h1 (knob x1 6,118
triangulates, delta +10). Per-cell rows: tmp/p28memo/
lzslotfrag.tsv (gate slice; full-1475 in lzslotfrag-1475.tsv).

Live-knob corroboration (p28probe LZMESH_P28_LZSLOT1X, 1475 roster,
gate 1475/1475 IDENT): x7 DIV 4 (s20-n54 s21-n52 s32-n59 s73-n55,
all -e09 alphabet n<=64, 4/4 inside the P27 12-pin set); x3 DIV 1
(s32), x2 DIV 0, x1 DIV 1 (s73). Knob-DIV ==> site-frag>0 holds 2/2
(s32 s-h3 frag 2; s73 s-h1 frag 1). s20/s21 DIV only under global
(multi-leg interaction, matching the 243 multi-site frag reads);
site-frag without knob-DIV also occurs (absorption, e.g. s20 s-h3
frag 2 yet x3 IDENT).

## Need 2: first-fragile stale census on the 706

Base writer 706/706 cls-2 (mirrors A-p27slot-1 303/303 cls-8). Base
site: h1 467 / h3 161 / h2 78. Stale (rule-side) writer: flood(c9)
319 / void 226 / pos0(c1) 92 / skip(c5) 52 / span(c8) 14 /
drainpm(c7) 3. E.g. s32-n59 r6@(0,168):base=5/c2/h3:rule=1/c5;
s73-n55 r3@(1,1019):base=7/c2/h1:rule=2/c5; s21-n52
r2@(1,553):base=28/c2/h1:rule=None/cNone.
Cheap serve/clobber tell: void-stale 226 (serve-loss shape: the
skipped lazypre value was the only value) vs pos-stale 480 (mask
shape: a stale value surfaces; flood 319 dominates). Full
take-join (dec-DUMP attribution a la noh3drill) staged on ASK.

GATES: probe==cli IDENT 706/706 (sim) + 1475/1475 (knob sweep);
badruns 0; gate xcheck 0 mism; knob-vs-sim prize exact 1417/1475
(54 diverged-IDENT + 4 DIV, delta -159; mechanism bed s03-n53:
bytes IDENT, st2 36->21 -- skips change downstream takes, fewer
later repeats).
BEDS: tmp/p28memo/{mkp28.py,lzslot1x.py,lzslotfrag.py,lzslot1x-1475.
tsv,lzslotfrag-1475.tsv,lzslotfrag.tsv(gate slice),lzfrag-fill.py,
lzfrag-fill.tsv} on lanes/p28-memo. LOCAL, no Air.

## NEEDS

N1 HELD (lane holds FULL gate; 4-pin shape if built). N2/N3' stand.
Staged: take-join drill on 480 mask-shape cells on ASK.
