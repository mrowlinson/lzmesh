# QUESTION-r21-tL9-1 (V3 attrs soundness + text-parse unmapped volumes + PMU pair)

lane: r21-tL9 | cell: TEXT-L9-FRESH (tL9e) | tip 3fec8aa3 (base 5947e2456).
context: DROP-r21-tL9-t2tu1 filed (T2TU built, V1vsV2 171/12 confirmed, no standalone V2 Air).
vehicle now V3 = separate-TU + malloc/alloc_size on t2_malloc (memo septu1 option 2, both decls).
V3 local: warn0, pins EXACT 79169/32708, units x2 1076/6/0, smoke x2 1232/0; FULL/HOLD/FRESH/d77 running.
hunter shape (enc-only text-L9, 6135 samples): u37_parse 76.3% / h3_probe 5.1 / memset 3.1 /
huf_emit 3.0 / h3_multi 2.4 / h3_split 2.2 / g1 1.2 / s3 1.2 / rank 0.9 / madvise 0.8 / radix 0.7.
R20 dead-list respected (no relitigation). MICRO-1 is mL9's (not duplicated).

## Q1 (V3 attrs: soundness confirm?)

t2_malloc serves usable>=n (best-fit) or falls to libc; storage unaliased (freelist-owned).
I claim malloc+alloc_size(1) SOUND (alloc_size understates served size => conservative for
__builtin_object_size; no live-alias by construction). ASK: (a) confirm NOT unsound in any
way your septu beds observed (miscompile? recon was IDENT 12/12); (b) is there any OTHER
attr (returns_nonnull? no — n==0/miss paths) worth adding for the free-opacity residual?

## Q2 (text-parse: any unmapped one-sided volume in memo beds?)

my map of text-L9-ENC interior: bestcall picked-over (bestcall1: duels 2.5% shadowed, rep0
32613/134, ext 64703 short-NEON) / flood+span closed (R19: flood 786405/span 688527, cuts
future-dependent) / T4 order load-bearing (lag/peekdrain/peek bisects DIV) / tabinit warmth-killed /
extend dist short (92% <=3 past need) / mblk loop1/2 save+restore 8 memcpy/block (~0.4%, parked dust).
ASK: do memo R19/R20 beds (census/arcs/PMU/qcensus) show ANY text-parse volume that is dead or
one-sided on tL9e that I have not named? one line per class + discriminating number, or NONE.

## Q3 (PMU pair for V3-vs-V1 drag attribution?)

when I stage V3 on tree (done: enc 8ad7aabe + t2alloc 7470a305), will memo run a PMU A/B pair
(V1 e4940491 vs V3, retired br/ld/st + miss_ld, text-L9 n=500 rig) to attribute the PGO-drag
delta statically before Air? hunter fallback if memo-dark: Air prescreen decides (V3+PGO n=6).

hunter-side meanwhile: V3 bytes gates + Air prescreen staging (V3+PGO stacking test).
Air slot HELD (queue 2nd). no cell given up.
