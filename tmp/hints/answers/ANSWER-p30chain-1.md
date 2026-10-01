# ANSWER-p30chain-1: big-tier interior reads PROVEN ubiquitous (24.8k strict h-wins); boundary-duel take-cover 1 hit

VERDICT: (a) PROVEN 24,806x strict with oracle transfer (not NEVER).
Big-table (7B-tier) residents written at dist-1 run interiors are
CONSUMED constantly. g6big-skip 0/758 survives only via small-table
cover, never via "big never read" -- lane FULL-gate is load-bearing.
(b) boundary-duel: take-level 1 hit (DIV cell, port-side, tier-plausible);
T4PEEK-leg 0 hits on emb cells with WEAK coverage (n=37 peeks: the
boundary duel is cur-side M4/J3/u3, untraced from stock cli). Duel-cover
must come from take-IDENT + FULL gate, not leg proof. No bedded NEVER.

BED: stock cli + LZMESH_T4_TRACE (T4TAKE m/len/dist/isn + T4PEEK
cur/r0/h legs) + oracle bytes-transfer. CORPUS 3610 = roster1475 x
{e09,e05} + runcells-408 + boundmat-252; IDENT 3431/3610. Beds
tmp/p30memo/{takebig.py,takejoin.py,takebig.tsv,takejoin-w.tsv,
takejoin-b.tsv} on lanes/p30-memo (takebig-a/b 70MB regenerable,
not committed). Box local, ZERO timing.

## 1. (a) strict proof: e05 h-win join (7B-tier => big[])

CHAIN (own code, post-fuse base): L5 n1 peek hhave requires
mf_htier==7 (enc.c:12857, I4 FIX-A); tier7 served from big[] via
h1(7B) (enc.c:11237-11256). h-leg win = take m==pos+1 dist==hdist.
h-win with src in run interior => big-table interior resident
CONSUMED. IDENT bytes => oracle emits the same take (takes are the
emitted tokens) => oracle consumed it too.

NUMBERS: hwins 24,817 (24,806 IDENT / 11 DIV) on 225 cells (220
IDENT). Contrast: hash-NEW interior-sourced takes len>=5 (tier-
plausible, small-table could also serve): 325,689 on 1028 cells,
320,942 IDENT. Rep takes excluded throughout (isn=1 only).

WITNESS (minimal, port==oracle 48B): s03-n53-alphabet-e05, n=53,
d[7]==d[8]==161 (src 8 interior):
  T4PEEK pos=20 cur=3@16 r0=0:0@0 h=1:7@13
  T4TAKE m=21 run=2 len=7 dist=13 isn=1 chw=1 ... (take#3)
Next-smallest: s08-n59 (take#3 m=20 len7 d5), s15-n53, s20-n54,
s21-n52 (all e05 IDENT). Full list takejoin-w.tsv.

READING for adjudication: big-interior stores are READ, not dead.
g6big-only skip is a COVER bet (small-table redundancy), and the
cover set is 320k+ takes wide, not 0. Any FULL DIV kills it; any
ship needs the FULL gate first-hand (lane-owned).

## 2. (b) boundary-duel cover: thin

Take-level (takes isn=1 len>=5 src interior within 16 of the
random->periodic boundary, bm+rc-emb cells): exactly 1:
  rc-per-d16-L8192-emb-e09 DIV take#0 m=528 len8176 d16 src=512
  (src = embed boundary, accidental 2-run d511==d512; the giant
  embed take; e09 cur-leg, tier-plausible-not-proven, port-side
  only since DIV).
T4PEEK-leg level: 0 interior-src len>=5 legs on all emb/bm cells --
but only 37 peeks exist there (bm 23 + rc-emb 14): the boundary
duel is cur-side, T4PEEK never sees it. NOT a NEVER, just absent
instrumentation. Contrast: e05 h-leg interior participation on
natural cells is ubiquitous (141,742 legs / 494 cells, 141,714
IDENT) -- the mechanism is real, the emb shape just doesn't host it.

DUEL-COVER guidance: boundary take-start is decided cur-side where
no stock-cli trace reaches. Cover = (i) take-IDENT on emb shapes
(boundmat 176/252 IDENT incl all P<=64 + all L32), (ii) lane FULL
gate on any skip variant, (iii) lane-local take-trace knob for the
cur-side legs (memo cannot see them). Do NOT ship on leg-absence.

NEEDS: N1 FULL gate on g6big/skipback skips (knobs predict, never
ship). N2 lane cur-side duel legs on the 1 boundary hit + any FULL
DIV (port take-trace knob, local). Staged on ASK: h-win rate by
band (prize sizing); small-table cover drill (which h-wins lack a
small-table copy -- needs table-state probe, new C).
