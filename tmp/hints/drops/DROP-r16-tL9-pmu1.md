# DROP-r16-tL9-pmu1 (YF-MEMSET PMU A/B: no br/memop cut on any axis; asm no-op confirmed)

lane: r16-tL9 (finish-tL9 first-hand) | xctrace CPU Counters, taskpolicy-t0l0, -n 2000 L9 text-256k.
bins rebuilt first-hand (0warn); m0=79169 ck=b022c61938b6e2f7 recon EXACT all 12 runs.
box noisy (load 19-56 across runs; tip-r1 + new-r3 loaded outliers); uop/br counts load-insensitive.

## branch mode 3x3 (medians; per-rep overlap)
- branches: tip 1.3097e10 vs new 1.3152e10 (+0.4%). taken: 7.444e9 vs 7.485e9 (+0.6%).
- cycles: 2.1834e10 vs 2.1580e10 (-1.2%, inside rep spread).
- med-ns interleave flat 3.75-3.93 (tip-r1 9.09 loaded excepted).

## l1d mode 3x3 (medians; per-rep overlap)
- ld_uop: tip [1.941,1.947,1.951]e10 vs new [1.960,1.947,1.972]e10 (+0.7%).
- st_uop: tip [1.349,1.362,1.362]e10 vs new [1.363,1.361,1.360]e10 (-0.1%).
- ld_miss 4.51e8 vs 3.95e8 / st_miss 2.73e9 vs 2.65e9 (rep spreads overlap; noise).
- cycles +5.7% median driven by new-r3 load-56 outlier (2.377e10); other 5 runs 2.07-2.23e10 flat.

## verdict
- br leg +0.4 / memop legs +0.7/-0.1: NO CUT anywhere. PMU ground truth matches asm
  (base -O2 already memsets) + Air (n=6 +0.1%, n=35 +0.0%, all OV). KILL 5-axis unanimous.

## consumes
- DROP-r16-memo-autopsy1 (rule-2 br/chain/memop split — all three legs measured ~0).
- DROP-r16-tL9-air1 (Air OV consistent with PMU ~0).
