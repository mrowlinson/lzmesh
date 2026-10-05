# DROP-r28-flex3-p1locus1 (REGION census: R28==R27 9/9 IDENT; 4 PASS incl hist 65K + V2d 33K; sort/s3 DIVERGENT-cut)

lane: r28-flex3 (p1-locus) | base fdd6327ba | rig: banked dual-l0-census template
(lanes/r27-r27-memo, git-show) + coverage steps per duall01, self-serve per
ANSWER-r28-flex3-1-PRELIM(b). counts-only local, ZERO Air (slot HELD matrix).
build: cov warn0, runs rc0/rc0, wall 62s (memo-authorized static/counts).

## 1. cross-check: R28 == R27 IDENT 9/9 (enc 3fec8aa3, corpus pins EXACT)

- r2_emit_write 8/12; put_l0 262144/524288; put_fast 2144/816; flush 64/96;
  lengths 8/12; m8 L9477 32774/65546; L9452 0/0; huff/slow 0/0. deltas ZERO.
- path: V2-stream u36m_try x2 runs (top double-dispatch), k=4/6 blocks,
  1-build-1-emit/block/run. emit_inner/emit/want/m_emit/u36_block ALL 0.
  TRY-capture SHIPPED => walk-elimination DEAD as mechanism (no rebuild left).
- factor: per-byte regions 2x corpus bytes BOTH flavors (double-dispatch,
  R27-identical, rank-invariant). per-call regions 1x. scalar/stock arms 0/0
  (N-gate + SIZE-gate stable on gate corpus). solve 0/0 (skip-solve 100%).

## 2. rank (PRELIM(c): entry >=10K trips EACH flavor, rank by min; STRONG ~26K/52K)

| # | region @R28 base | mixed/text | min | sym | verdict |
|---|---|---|---|---|---|
| R1 | hist.4lane.m4 8909 | 65542/131082 | 65542 STRONG | 2.00x S | PASS, vehicle NAMED |
| R2 | V2d.m8 8821 | 32774/65546 | 32774 STRONG | 2.00x S | PASS, -S-read next |
| R3 | r2.m8-overhead 9477 | 32774/65546 | 32774 STRONG | 2.00x S | PASS-trips, compiler-lean |
| R4 | canon.symM 7001 | 21040/31560 | 21040 PASS | 1.50x B | PASS, vehicle NAMED |
| R5 | rank-sort radix/msort | ~50K/~3K | — | 16x DIV | CUT (algorithm differs) |
| R6 | s3.depthWhile 15440 | 21382/1848 | — | 11.6x DIV | CUT (same root: alphabet) |
| — | 256-fixed x9 | 2056/3084 | 2056 | 1.50x | below floor |
| — | metaUsed 9436 | 2056/684 | 684 | u 257v58 | below floor (in 1/8 bound) |
| — | tails/copies/guards | <=264 | — | sym | noise |

- R5 root: n>=64 mixed -> radix_idx 16 calls (~50K scatter/count iters) vs
  n<64 text -> rank_msort 12 calls (~3K merge iters). R6 root: s3 n1 256
  (radix) vs ~24 (insertion 300 + while 2228); tree depth 2673 vs 154/call.
  both = alphabet-size-driven algorithm divergence => P1-class DEFINITION-FAIL
  (same-sign REQUIRED pre-vehicle; single-flavor = bed-other-never-burn).
  pointer: flavor-split watch (P3-class), veto-watch if ever touched.

## 3. beds (counts-sym GREEN => timing-worthy; sign decided on slot, never here)

- B-hist (R1): lane-count dial 1/2/4/8 (sums-commute => bytes-identical family;
  N-gate re-tune per arm) + D-footprint note (4KB tables L1; 8-lane = 8KB +
  reg-spill risk per public refs). bed: bytes-gate per arm (IDENT/units/smoke
  local-oracle) THEN slot timing (mL9e + 24-cell 0-slower sweep, gate REPS,
  own-T0). falsifier: any bytes NEW>0 or any SEP-slower. owner/slot: Q2c.
- B-v2d (R2): step-1 = -S shape read (positional-mandatory: no O(256) exact;
  x8 shipped; name the cut: accumulators? 8->16 unroll? bitc addressing?) or
  HOLD. step-2 timing ONLY if cut named. -S owner: memo batch add-arm or
  flex3 local -O2 (Q2b shared-rig with Q2-solve: same fns, one -S two reads).
- B-canon (R4): O(maxlen x n)->O(n) single-pass canon (count-then-assign;
  2630->~270 iters/block). bed: bytes-gate (codes must match EXACT) + timing.
  smaller prize (21K) but algorithmic-certain. owner/slot: Q2c.
- R3: NO bed (16 loads/iter are put args + control; induction = compiler;
  revisit only if -S shows spill). recorded lean, not close.

## 4. x-sib pointers

- memo: census banked (TSVs on lane branch); Q2 (concur + shared-rig + B-auth).
- mL9: Q-2c pointer = R1/R2/R4 new-region + R5/R6 divergent-cut (this drop).
- tL5d: t2solve1 consumed (radix-vs-msort CONFIRMED 16/0 v 0/12; hist iters
  65K/131K corroborate ~31% comment; W+k1 layout-confound ACK; my counts are
  layout-fixed same-binary => layout-clean).

## consumes + ev

- ANSWER-r28-flex3-1-PRELIM (a/b/c all consumed) + duall01 + mL9-1-FORMAL-Q1b
  + mL9-2-PRELIM(c) + t2solve1 + p1valid1 (P1 = drain-split existence proof).
- ev: lanes/r28-r28-flex3 tmp/flex3/ (census.sh + regions.py + census TSVs +
  run logs + this drop copy + web-hist1 negative-result).
