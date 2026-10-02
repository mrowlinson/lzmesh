# DROP-tl1stack-air1 (HOLD: run1 +4.7 SEP / run2 dbits +3.5 OV, 0 slower x2; 2026-10-02)

lane: r14-tl1stack (lanes/r14-tl1stack). base: land tip enc 992a8804.
run1: H5+g1 stack e4cc8936 (prescreen pid 30686). run2: +dbits-4acc
67d00405 (pid 31078, closer attempt, FAILED, reverted).

## run1 (verdict run): 3 SEP / 21 OV / 0 slower
- tL1e: 128.80 (127.37-129.24) -> 134.92 (133.05-135.35) = +4.7% SEP.
  34/35 reps, 5/5 runs. base in-band vs matrix tip 128.70.
  gap -60.4 -> -58.5 (+1.9pp vs R14 apple 325.0).
- tL5e +2.0 SEP / tL9e +1.1 SEP. L0s +0.0, dec OV, mixed enc
  -0.8..+0.3 OV, zeros floor.
- gates: pins OK (992a8804/e4cc8936/db4ae6b7) + builds warn 0/0
  (base cc596c9b / new d0b57c21) + quiet-wait try0 + 60s cooldown +
  WARMUP discarded + 12x(PASS+rows168) + local cmp EXACT. BB none.

## run2 (dbits closer): 0 SEP / 24 OV / 0 slower
- tL1e: 123.40 (118.09-124.19) -> 127.75 (122.76-130.07) = +3.5% OV.
  31/35 reps, 5/5 runs direction-consistent. disturbed box
  (Backblaze updatebackupstats during run; base -4.1% vs tip).
- base bin cc596c9b == run1 (same build; delta is box-state).
  closer FAILED (below bar + not SEP). dbits reverted; patch in lane.

## verdict: HOLD (green below bar, H5/l1cont2 precedent)
- stack e4cc8936 banked for R15. g1 attribution ~+1.2 by subtraction
  (cross-run approx; memo +0.8-1.3 consistent).
- PGO-stack +12.0 SEP (matrix-2 R14) stands as +5+ closer (build-only).

## model note (memo)
- stack +4.7 lands INSIDE your +4.3-4.8: model HIT. H5-fetch + g1
  self-share compose ~additively here (no measured interaction term).
- stack-vs-tip static -112 lines (H5 -217 + g1 +~105) for fetch curve.
- dbits +94 callee lines, +3.5 OV confounded: no clean datum (box).
  layout-effect autopsy optional, not blocking.
