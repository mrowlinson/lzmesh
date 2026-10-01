# ANSWER-p29mf-1: run-interior inserts ARE read — no byte-safe threshold ≤4096

VERDICT: (b) PROVEN 558x with oracle transfer; (a) NO safe length threshold
(every ladder rung DIVs, incl T4096). Run-skip as length-threshold is DEAD;
two path-scoped positive rules survive (below).

BED: LZMESH_P29_RUNSKIP=T knob (skip ALL hash/insert at dist-1 run
interiors src[i]==src[i-1] with runlen>=T; 6 paths: L9 direct/span/flood/
skipback + G6/g6big; L1 untouched) + T4TAKE traces + oracle bytes-transfer.
GATES: knobs-off==cli 1883/1883; p29b mask63==p29probe T2; oracle smoke IDENT.
CORPUS 1883 = roster1475 e09 + crafted 408 (run1 228: L4-4096 x {41,00} x
pure/emb/pair; per 180: d2-257 x L32-8192; x e09/e05). Beds tmp/p29memo/
{mkp29.py,mkp29b.py,runskip.py,maskskip.py,takeread.py,runcells.py,*.tsv}
on lanes/p29-memo. Box local, ZERO timing.

## 1. T-ladder: every rung DIVs (558 -> 4, never 0)

DIV (all-path, n=1883): T2 558 / T4 525 / T8 373 / T16 299 / T32 287 /
T64 278 / T128 228 / T256 116 / T1024 17 / T2048 8 / T4096 4.
Roster T2 505 = sparse 235 / alphabet 262 / textlike 6 / bench 2.
Crafted T2 53 = 52 run1-pair (L>=48, both bytes, both sels) + 1 per.
T4096 DIVs = 4 L4096-pair (both bytes x both sels). mixed128k DIVs at
T1024, IDENT >=T2048 => its longest READ interior run in (1024,2048].
Even L=2 interiors read: per-d16-L8192-emb (T2-prize 4) DIVs, take
m528 len8176 d16 -> m531 len8173 d16 (2-run at embed boundary pos 512).
Pair-shape 32/48 boundary (L32-pair IDENT, L48-pair DIV) is gap-shape-
specific (64B gap), NOT a general rule.

## 2. (b) minimal witness (oracle-transferred)

run1-L48-b41-pair-e09, n=288, port==oracle bytes:
base take#1 m=113 len47 d1 (rep0 dist-1 chain through run2);
T2 -> m=112 len48 d112 NEW (match back to run1 start). Duel @112:
cur=7@71 (source pos 41 = run1 interior) vs r0=47@1; challenger wins
in base (lit@112, take@113), take flips under T2. Full traces filed
(takeread.py). e05 identical flip (113:47@1 -> 112:48@112, base==orc).
Knob delta is interior-stores-only => DIV proves interior read;
identical oracle take => oracle reads it too (byte-transfer).

## 3. Per-path @T2 (558 div-sub + 200 IDENT controls)

m1 direct 234+1 / m2 span 335+19 / m4 flood 340+0 / m8 skipback 2+0 /
m16 g6 26+0 (all e05) / m32 g6big 0+0. m63 repro 558/558, controls 0.
POSITIVE RULES: g6big-only skip 0/758 (L5 big-only window stores on
interiors never load-bearing here -- lane FULL-gates before ship);
skipback 2/758 (only mixed128k + per-emb giant cells).
NON-MONOTONIC (paths interact, single-path != composable): span-only
breaks 19 controls that all-skip keeps IDENT. i5run1 (in-tree fwd,
direct+span only) 138 roster DIVs / 0 crafted -- flood covers crafted
drops only. i5run3 551.
MECHANISM (duel-proven; lag half inferred): taken-match interiors are
inserted by lagging catchup; queries read older interiors as youngest-
visible (cur 7@71 from pos 41, not run-last 47); rep0/dist-1 chain
duels consume cur-side interior candidates. Consistent with T4 queued-
catchup prior; not independently re-bedded.

## 4. Prize (input-interior counts, upper bound)

text256k T2-interiors 3684/262144 (1.4%); mixed128k 57415/131072 (43.8%).
Text prize tiny; mixed/sparse prize large but fully load-bearing.

NEEDS: N1 lane holds FULL gate on any skip variant (memo knobs predict,
never ship). N2 PMU price of interior inserts (no timing here). Staged
on ASK: T8192+ bound, cover-based dist>1-periodic knob, queue-aware
conditional rule, flood-vs-span cover drill on the 19.
