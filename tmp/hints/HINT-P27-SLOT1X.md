# HINT-P27-SLOT1X (slot1x-ever knob: 12 pins + per-table + clobber tells + LWW)

CONSUMES: PINCELLS + SPANPIN + s47 + guard VOID + h1-clobber (never
re-derived). TARGET: P27 slot1x-per-table diet. Box local, ZERO timing.
BEDS: tmp/p27memo/{mkp27.py (SLOT1X/ALLW knobs),slot1x.py,slotfrag.py,
noh3drill.py,slot1x.tsv,slotfrag.tsv,noh3drill.tsv,lz-gate.tsv,
roster1072.txt,noh3roster.txt} on lanes/p27-memo. GATES: knobs-off
probe==cli IDENT 1072/1072 + 366/366; text out 79169 canon; sim (a)
xchecks spanfrag 0 mism; (b) prize vs knob 971/1072 exact (101
diverged-IDENT, mechanism proven); v1->v2 probe (a) 0 changes.

## 1. VERDICT: global slot1x NEARLY HARMLESS (12/1072 DIV — diet ALIVE)

x7 DIV 12, all small-n alphabet (n 52..60): s13-n55 s20-n54 s21-n52
s29-n56 s32-n59 s33-n59 s35-n56 s61-n55 s63-n52 s66-n55 s67-n60
s73-n55 (-e09). Per-leg: x3 3 / x2 6 / x1 2. Prize x7 7,922,730
(h3 8,880 / h2 8,829 / h1 7,905,021 — h1 carries 99.8%). 10/12 also
cov-DIV; pure slot1x pins (cov-IDENT): s13-n55, s29-n56. 0/12 overlap
flood shapes, 0/12 PEEK-399. Text/mixed IDENT (prize 0/34,620).

## 2. Per-table liveness discriminators

DIV ⟺ alphabet ∧ n≤64 (12/294; 0/778 elsewhere). Within band: covDIV
enriches 5x (10/51 vs 12/294); multi-leg wins 11/12 vs 156/294.
No exact n cut (DIV at 52/54/55/56/59/60, gaps at 53/57/58/61-64).
No input-legible exact rule (same verdict shape as PEEK/SPAN hunts).
Per-leg firing non-orthogonal: 5/12 DIV only under global (need
multi-leg interaction); s73 DIV x7+x2+x1 but IDENT x3.

## 3. Clobber-topology tells (non-monotonic BOTH ways, flood signature)

Single-only DIVs healed by global: s02-n60 (x1-only), s71-n56
(x2-only) — partial skip leaves a clobbering stale value, full skip
removes it (h1-flood shape). Duel exhibits (0 lazy takes on these
cells; flips are duel/window-mediated): s13 bytes 61->58, first-byte
diff @0, duel field 12/2->13/1; s73 bytes 61->56, duel evals 16->29
(stale values spawn candidates). (a)/(b) knob swap pair s67-n60/s67-n49
(sim-identical frag 3/3 — pure live-path divergence).

## 4. LWW checks

DIV ⟹ frag>0: 12/12 x7 + 2/2 singles (frag 1..10, rd8 2..22). Frag
underpredicts as usual (303->12). (a)/(b) frag IDENTICAL per-cell
1072/1072 (divergent 0) — (b)'s +5.9M skips all dead reads; stage (a).
Stale-writer census (first-fragile, 303): void 129, flood 66, skip 59,
peek 17, lazy 16, pos0 8, drainpm 5, n2lit 2, takem 1.
noh3-366 drill: SERVE 325 / CLOBBER 34 (c9:21 c7:6 c5:3 c2:2 c3:1 c4:1)
/ UNK 7; stale flood 206 / void 51 / skip 35 / peek 29 / lazy 27.

## NEEDS

N1: lane holds FULL gate on any 12-pin variant (memo knobs predict,
never ship). N2/N3' stand (0 Air). Staged: LAZYPRE slot1x knob +
pin sweep on lz-gate.tsv 706 (prize 6,160 / frag 854); window
attribution on 7 UNK + 4 noslot noh3 cells on ASK.
