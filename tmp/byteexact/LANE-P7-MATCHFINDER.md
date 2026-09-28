# LANE-P7-MATCHFINDER — P4MF rebuild on post-P5 base (DESIGN, honest negative)

STYLE: caveman. base 4d107cc0. branch lanes/p7-matchfinder.
worktree tmp/wt-p7-matchfinder. scratch tmp/p7-matchfinder/.

## 0. verdict

- DESIGN + measured prototype, bed-only. NO SHIP.
- R1 net vs base (pooled n=105 pairs): text-L5 +1.5%, mixed-L5 +3.3%,
  all bands overlapping; layout noise floor is +-6% (text-L0 -6%
  binary-real, swap-confirmed, zero takes). Effect <= ~3%, unresolvable.
- Work reduction REAL (probe): D2 kills 192048/32226 i4 calls
  (text/mixed L5, exact P4 replication); D7 1.96M/3.72M takes (L5/L9 text).
- R0 regressed L5 -5/-8% (clean bench, 5/5 runs); cause = per-call
  read-once gate (~2M evals/enc). R1 hoists gate to process-constant
  (codegen: 1 load + ccmp); R1-vs-R0 direct: L5 +8.1/+7.6% SEPARATED,
  controls zero. Fix validated, ceiling still ~+3%.
- SHIP vetoed twice: no separated uplift vs base AND text-L0 -6%
  (this binary, all runs, both orders) — exact-micro needs no regression.
- Correctness: 12/12 triple ident (base==OFF==ON) + 12/12 roundtrip +
  units 0/0/0 (default/mffast/scalar) + XFAIL sets identical. No
  full/hold/fresh/PGO (ship-gate only, not run — no uplift to gate).

## 1. what was built (R1, default OFF)

port/src/lzmesh_enc.c +176/-24, gate LZMESH_MF_FAST (default OFF;
=1 enables). Rebuild of P4MF (LANE-P4-MATCHFINDER) on 4d107cc0:

- D2 i4-tier fuse (exact at L5): slot_best takes int *tier, sets winning
  tier on every win path (7/5/3-direct/W9-walk-as-3); parse n1 site
  reuses instead of lzmesh_i4_tier recompute. Callers: u37_best (NULL),
  parse (fuse). YF/W9 are L9-gated so L5 equivalence is exact: win at
  tier T implies higher heads failed and T passed — i4 returns T.
  Strict-miss leaves hhave==0, tier unused. L5-only use.
- D7 7B-prefix reuse (mask algebra, zero-risk): one load_n(...,7)
  feeds h1/h2/h3 via M3/M5 masks at 7 sites: g6_store, g6_store_big,
  slot_best, i5_direct, i5_span, i5_flood, i5_skipback.
- D6 DEAD on this base: P5-W1 hoisted all 7 predicates P4 inlined
  (ho_f2/ho_f3/ho_tc/ho_ns/ho_trh in i5_mode; zero calls when off).
  Nothing left to inline. Not in bundle.
- R1 gate (refinement over P4's read-once): process-constant int via
  constructor; per-site 1 load + test-branch (otool: ccmp-fused).
- Mini probe (ifdef LZMESH_MF_PROBE, ship-off): d2_reuse/d7_take/i4_call,
  env-dumped. No P4-style 77-counter block (kept diff small).

## 2. wall numbers (n=35 = 5 x -n7 interleaved, pinned corpus)

Corpus md5 = P4 pins (2d678b3f/348be8c7/fcd6bcb5). cmp.py = P6 verbatim.
TSVs tmp/p7-matchfinder/bench*/{bbase,bnew}/run{1..5}.tsv.

R0 (read-once gate) vs base 4d107cc0, bench/ load~25 CLEAN:
text-L5 -5.1% (paired med -5.4, per-run ----+), mixed-L5 -7.4%
(paired med -7.9, per-run -----). Controls: L1 -0.9/-1.3% (0 takes),
dec +-2.4%. L9 +0.5/-3.3% (D7-only, no D2) ~0. Regression L5-specific.
bench2 load~33 GARBAGE (L1-control -30%, bands 4x) — box noise proof.

R1 (hoisted gate) vs base, bench5/6/7 load~40, pooled n=105 pairs:
text-L0 -7.0% (pos 17/105!), text-L1 -2.0%, text-L5 +1.5% (59/105),
text-L9 +0.9%, mixed-L0 -1.5%, mixed-L1 -0.5%, mixed-L5 +3.3%
(62/105), mixed-L9 -3.1%. All q10-q90 span +-15-30%. No separation.
bench3/4 loaded-unresolvable (kept as noise docs).

R1 vs R0 direct (both FAST=1), benchr1r0 load~50, TIGHT bands:
text-L5 +8.1% (10.18->11.00, 9.95-10.48 vs 10.52-11.19 SEPARATED),
mixed-L5 +7.6% (12.02->12.94, overlap 12.08-12.33 sliver),
L9 +2.3/+0.3%, L1 +0.1/-1.2%, dec all +-1.6%. Gate fix = +8% L5 real.
R1-vs-base ~= R0-vs-base + R1-vs-R0 = -6% +8% ~= +2%: consistent
with pooled +1.5/+3.3%. Arithmetic closes.

Swap-order control (opt FIRST), benchswap: text-L0 STILL -5.7%
(112.00-119.66 vs 106.72-111.73). Not ordering. L0 probe takes = 0
(zero modified code executes). Binary/layout effect, +-6% floor.

## 3. work numbers (probe, exact)

FAST=1 vs OFF, per encode:
text-L5: d2_reuse 192048 (i4_call 192048->0), d7_take 1964874.
mixed-L5: d2 32226 (i4 32226->0), d7 954156.
text-L9: d7 3723246. mixed-L9: d7 1772196. L1/L0: all 0 (expected:
MX chains / literal path, untouched).
D2 count replicates P4's 192048 exactly on the new base.

## 4. codegen (otool, OUR binary only)

- R0 gate in g6_store: ldrb init + cmp + b.ne + ldr on = 4-5 insns
  x ~2M calls/enc ~= -5/-8% L5. R1: single ldr + ccmp-fused branch.
- D7 masks folded by compiler: NO and-insn emitted (C3/C2 trailing
  zeros kill byte3/byte5 contributions mod 2^32/2^64 — compiler proved
  it). Fast path = ldr+ldrh+ldrb + 3 hash/stores. Optimal.
- Stock already CSEs across widths on word-load base (P5-W3), which is
  why D7 gross savings are small here (~+2%) vs P4's byte-loop base.

## 5. correctness evidence (bed tier)

- 12/12 triple ident base==OFF==ON (3 corpora x 4 selectors) + 12/12
  ON roundtrip. Default OFF == stock (gate never taken).
- unit: default exit 0 + MF_FAST=1 exit 0 + SCALAR=1 exit 0, fail-sum 0
  all three, XFAIL sets identical default-vs-mffast. Logs unit-*.log.
- build: 0 warnings (build-warn{,2}.log). No full/hold/fresh/PGO.

## 6. why no ship (two independent vetoes)

1. No uplift vs base: best pooled +3.3% (mixed-L5, n=105), bands
   overlapping, inside +-6% layout floor. GATE needs separated bands.
2. text-L0 -6% binary-real (0 takes, both orders, 17/105). Exact-micro
   precedent (P3-N2) still needs no measured regression. This binary
   has one. Cause = layout (enc.o +176 lines shifted hot code); fixing
   means layout work (section pinning / function order), out of scope.

## 7. parent options

1. Take bed-only (recommended): design + R1 prototype + negative filed;
   no merge. D2+D7 ceiling on word-load base is ~+3%; wall cannot
   resolve it on this box while layout swings +-6%.
2. R2 only with layout pinned: gate-free D7 (always-preload, no flag;
   pure mask algebra) + parse-top-hoisted D2 flag (W1-style, ~10 sigs).
   Expected +1-2% over R1. Needs quiet box (load <15) + swap control +
   text-L0 layout watch. Doubtful ROI.
3. Next structural bet (unchanged from P4): D5 store-timing rework
   (6 stores/byte at all levels) or classifier-scan fusion
   (owned/h3/u4 = 30-50% enc outside matchfinder). Memo-grade, not probe.
4. Process note: text-L0 is layout-sensitive (-6% from +176 lines
   elsewhere in enc.c). Future enc.c lanes: always bench L0 + run a
   swap-order control before claiming small effects.

## 8. repro (worktree)

```
git worktree add tmp/wt-p7-matchfinder -b lanes/p7-matchfinder 4d107cc0
make -C port liblzmesh.a port_cli bench/bench   # 0 warnings
./port/port_cli enc 0xE05 < in > stock; LZMESH_MF_FAST=1 ./port/port_cli enc 0xE05 < in > fast; cmp stock fast
make -C port unit && LZMESH_MF_FAST=1 make -C port unit   # fail-sum 0 both
# probe: cc -DLZMESH_MF_PROBE ... (3 counters, LZMESH_MF_PROBE=1 dumps)
# bench: stage basebuild (git archive 4d107cc0) + run_bench.sh + cmp.py
```

## 9. files

- port/src/lzmesh_enc.c: gate + D2 tier out-param/fuse + D7 x7 + probe.
- tmp/p7-matchfinder/: bench{,2..7,swap,r1r0} TSVs (8 benches x 10),
  bench_cmp*.txt, cmp.py, run_bench{,_swap}.sh, unit-*.log,
  build-warn{,2}.log.
- tmp/byteexact/LANE-P7-MATCHFINDER.md: this file.

## 10. APPLIED-HINTS

- none (black-box timing + own source reads + own otool only).
