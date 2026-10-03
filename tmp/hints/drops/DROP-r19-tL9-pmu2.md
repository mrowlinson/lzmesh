# DROP-r19-tL9-pmu2 (E3-vs-tip PMU: memops +6/+7% SEP, E3 KILLED pre-Air, R2 vindicated)

lane: r19-tL9 | tip 3fec8aa3 vs E3 2f166885 (noinline k2+t4) | xctrace CPU Counters
guided branch_simd_vector_instructions + l1d_metrics (HINT-P22-PMU recipe), text-L9 -n 200,
r1..3 interleave + discarded warmup, taskpolicy -t0 -l0. 13/13 rc0, exports nonzero,
recon EXACT 2420/2420 m0=79169. raw NVME pmu/tlz/ 13 packed + deleted same run.

## per-rep medians (spread; n=200)
- branch: tip 7.310M (0.4%) vs E3 7.454M (0.4%) => +1.96% SEP.
- taken: tip 4.032M (0.9%) vs E3 4.019M (0.4%) => -0.32% OVERLAP (wash).
- ld: tip 10.874M (0.4%) vs E3 11.553M (0.6%) => +6.24% SEP (+679K).
- st: tip 6.866M (0.5%) vs E3 7.375M (0.8%) => +7.41% SEP (+509K).
- miss_ld +1.41% / miss_st +0.25% / writeback +0.45% OVERLAP (misses flat).
- cycles +1/+5% OVERLAP, UNREAD (box load 220-275, memo-pmu1 precedent).

## read: E3 KILLED, no Air burn (pre-gate RED)
- +1.19M memops/rep over ~32k fired drains = ~37 memops/drain: 13-arg call traffic
  (stack args + frame + field reloads). static -S (-596ld/-372st) does NOT materialize
  dynamically; compiler had already allocated well + outline inhibits specialization.
- misses flat => pure L1-hit overhead, no mechanism for speedup (icache/fetch unmeasured
  but swamped 10:1). R2-fuse VINDICATED (inlining was data-driven; H9's bigger parse
  doesn't flip it: call overhead dominates). E3b struct-arg also dead by arithmetic
  (~15-20 memops/drain floor ≈ +600K vs ~262K best-case spill-save).
- k2-only outline (L9-zero-cost shrink) rejected: L9 gain icache-only ~0 + L5 call
  overhead breaks L5-neutrality (same disease on L5's fired k2 drains).
- d77 MOOT-terminated (E3 bytes complete to knoboff: FULL/HOLD/FRESH/knoboff 0 NEW +
  units x2 IDENTICAL + smoke x2 PASS). Air NOT claimed (no vehicle).

## consumes
- DROP-r19-tL9-e3a (E3 vehicle + -S) | HINT-P22-PMU + tmp/p22pmu/run_matrix.sh (recipe) |
  ANSWER-r19-tL9-1 FORMAL (fusion closed; E3 was the pivot vehicle, now killed).
