# HINT-P12-SPANFUSE (p12-memo, own-source — store/query round 2)

BUILDS ON: HINT-P11-STORES (K1 kills stand; K2 stores/query 8.6-9.6
e09 / 4.0+ e05 / 5-6 e01) + LANE-P11-WINS beds (D5a DEAD: G6 same-val
30/1.57M, span same 14%/5%; D5b declined 0.5-1%; s2 peq/htrue shipped
C2; direct/span fuse = follow-up) + LANE-P11-PROBE (P11-A fused
want+dispatch, 67-92% parses killed). New: cross-loop identical-store
+ remaining unfused sites + span heq CSE. Refs enc.c @e89f3a11. No
Air compute, no port/ delta.

## F0. COST MODEL UPDATE (post-P11, Air M1 self% enc)

parse(self, incl flood/span/store) 19-40%; i5_catchup 25-28% e09;
slot_best 8-22% e05/e09; s2_mx_best 12-14% e01; i5_direct 3.9-4.5%
e09; extend 1.6-3.8%. P11 cut per-probe/per-store cost (C1 clz, C2
fused loads, P11-A whole parses); store COUNTS unchanged. This memo:
cut counts (F1) + fuse remaining loads (F2) + CSE verdicts (F3).

## F1. CROSS-LOOP IDENTICAL STORE (headline bed)

catchup forward span loop :12268-12275 stores big[s]=i (span h2 leg
:12141, when !skip) and backward win2 loop :12277-12292 stores
big[s]=i (:12289, same i => same 5B => same slot s) with the SAME
value. Backward runs after => win2 last-writer-wins; span's big-store
is dead wherever both fire. Overlap range only: i in
[max(span_lo,ins)..min(end,m)] + i+5<=size + span-!skip + win2-window.
BED (bed-only): count span-big-stores re-stored by win2 with same
slot+value / total span-big-stores, 6 cells. If ~all: drop ONLY the
big[s] write (keep small-store, qlink, f3skip, verdicts — side
effects pinned), takes-IDENT by final-table-equality. If partial:
predicate it (overlap-range check ~2 compares vs store saved).
D5a was intra-site (~0-14%); this is cross-loop — different bed,
not covered by the DEAD verdict. Ceiling: span iters 1.38M/649K
text/mixed-e09 (P11-wins census1); big-store share of span TBD by bed.

## F2. REMAINING UNFUSED LOADS (C2 pattern, 2 sites left)

C2 fused g6/g6b/slot/i4 (shipped, +7..23%). Unfused same-pos
multi-width sites: i5_direct :11891/:11920/:11926 (3B+5B+7B at pos;
~8 loads+glue -> 1 ld64+masks, guards nest pos+3/5/7, stock tail)
and i5_span :11997/:12092/:12144 (3B+5B+7B at i; h1 leg conditional
on !skip — fuse LOADS not stores). Calls: direct 1.0/query
(386850 text-e09), span 3.6/query. F1 lesson (slot fusion SEP SLOWER
-1.7..-4.5% on old base; C2 slot shape won): site-sensitive, asm-first
(P8 rule) + Air A/B per site, never batch-assumed. Ceilings: direct
3.9-4.5% e09 self; span inside parse 36-40%.

## F3. SPAN HEQ CSE (4 identical compares per i)

Span h3 leg evaluates heq(cur,i,3u) up to 4x per i with IDENTICAL
args: r5-joint :12014, kdskip :12061, f3skip :12067, tcskip :12073
(short-circuit && skips some). Each = guard loads + 3B load+compare.
GATE asm-first: clang may already CSE (same pure-ish inputs); if 4
call/expand sites survive in asm: compute once, reuse (branch-shape
diff, takes-gated). Sibling: span h2-leg r==1..4/dead arms + UPINS
legA env-call per i :12028 (hoist gate to caller, pass down) +
u9 fprintf arm :12116 (cold, PGO-covered — note PGO interaction:
manual hoist may duplicate PGO's +19.8% enc L9; bed with AND without
PGO before claiming).

## F4. QUERY SIDE: CLOSED (cite, do not re-bed)

t1 wins 75.7%/72.6% text (1 hash + 1-2 loads on win); slot hot PCs
loss_ok+YF (C2 fused, branch shape left = asm-only); s2 peq 79%/20%
(C2 hoisted); W9 walks 0 (moot stands). OPEN only: D5d full-battery
W9/qlink census (bench 9 cells insufficient; 3.3M qlink writes/enc
text-e09 need full+hold verdict) — 1 bed, still ungated.

## ORDER

1. F1 co-fire census (1 bed; decides the lane).
2. F2 direct-fuse (1 diff, asm-first, Air alone) -> span-fuse (same).
3. F3 asm check (1 bed; kills or greens CSE).
4. F4 D5d full-battery census (background; decides qlink deadness).
Expectation: F1 0-5% e09 (bed decides); F2 1-3% e09; F3 0-2%.
Query-side 0% (closed). All takes-gated: FULL 0 NEW + holdout 0 NEW
before any timing claim.
