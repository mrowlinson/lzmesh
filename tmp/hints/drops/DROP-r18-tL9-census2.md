# DROP-r18-tL9-census2 (best-call breakdown: rep 0.4% hit, slot 98% hit, h1 77%)

lane: r18-tL9 | tip D21b 65ad1f37 | text-256k L9 per-rep, bytes EXACT m0=79169.
rig: counters-only enc (NVME census3/), -O2 warn 0, -n 1.

## CENSUS3
- best=32613, rep=32613, rephit=134 (0.4%; rep leg nearly pure overhead).
- slot=32479 (99.6% reach), slothit=31949 (98.4%).
- tiers of 31949 hits: h1=24476 (76.6%) / h2=5833 (18.3%) / h3=1640 (5.1%).
- ext=64703 (2.0/best), extneon=64703 (100% NEON).

## reads
- best 24% = rep-probe miss overhead (3 probes x 32.6k, ~all miss) + slot cascade
  (h1 load nearly always on path; h2/h3 gated by earlier miss) + 2 NEON extends.
- D22: L9-gated cur-h1 prefetch at u37_best entry (h1 = 77% tier; rep-probe window
  ~10-20c lead for L2-cold big[] line, D20-idiom). NEW level==9 branch in hot
  best (all levels evaluate; const/parse predictable) => -S + Air L1/L5 gate it.
- fusion Q-r18-tL9-1 still linchpin (pending memo); SIMD stack after.

## consumes
- DROP-r18-tL9-shape1/census1/air1 (D21b HOLD context).
- DROP-r18-memo-census4 (unswitch-shape caution for new level branch).
