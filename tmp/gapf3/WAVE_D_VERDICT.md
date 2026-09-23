# WAVE D verdicts (33 cells)

selection CLOSED: no near/far preference (Δkill-near=32 ≈ Δkill-far=31);
  +1B distance-cost (sb5-vs-sb8 ✓); both-input super-additive (+89B =
  query + head-head takes, t+2/d+2). D2c: distinct-far ≈100% (64/63,
  63/63) vs chained-same-near 40%/24%/~0% (s128/s256/s512+) — same-
  content-near SUPPRESSED (mechanism OPEN: taken-bytes-not-inserted?).
  A6-tension noted (L6-chain 100% vs L64-chain 40%: length-inverted?!).
FRSF/FRSF4 CLOSED: block-local C/R; all-C to s4096; mixed RC @s8192+
  (first-R block1); stream-all-R ⟺ takes≈0; s16384 enc 40893<40960 (step-4
  keeps C+R). C-block-with-d=0 exists (s4096 block2, t7).
DSYML CLOSED-data: enc monotone 6014/6214/6413 (+92..115B over H); E00 beats
  E05 by 34B (hurt-takes); E09≡E05 byte-equal. L3-spurious seed-variant
  d∈{0,1,19,28} (L3col≈140 const, L5col=0, L4col≤2) vs L3-planted 0/800
  (even+odd — parity-FALSIFIED) → 3B-path context-gated (Q/A63 take,
  A256 reject). Mechanism OPEN (→WE-E1/E4 + WF).
BNDPO CLOSED: straddle@16826 taken (Δ156); ds1 16826→16973 (+147);
  block2 absorbs (13027 vs 13174).
H1@L8 CLOSED: tok-mode RAW @counts 10,11,12,13 (t=10..13), HUF @14.
  Boundary single-step (13,14]: test-3 (≤10) + test-4 (11-13 RAW via
  doesn't-pay, 14 HUF) both behavioral.
L3-needle(L1) CLOSED: E01 takes L200@D4K (Δ193, t+1/d+1); E01-kill ≡
  E05-kill byte-equal (11753, same footers).
Running total: 141+33 = 174 cells.
