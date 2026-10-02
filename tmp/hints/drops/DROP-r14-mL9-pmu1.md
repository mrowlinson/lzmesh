# DROP-r14-mL9-pmu1 (v1 memcpy KILLED by PMU; v2 pointer-share coded)

lane: r14-mL9 | tip mL9 anchor: ld 3.68M / st 2.80M / br ~2.3M / taken ~1.3M per rep (3000 reps).
agreement: new-side all <0.5%; tip-l1d <3%; tip-branch r2/r3 +14/+22% (r2 first-run undercount, REJECTED per R13 rule; r4/r5 re-pair running).

## v1 A/B (fuse-copy): STORE-CHURN KILL

- ld -1.39% (-51K/rep) / st +0.34% (+10K) / miss_ld -1.28% / miss_st +3.30% (+22K/rep!).
- 3x175KB memcpy moves MORE bytes than the 2 removed scans (1MB vs 0.4MB traffic). N5-net ~0/negative. V1 DEAD (committed 5bba24ec5 as trail).
- taken/br deltas VOID (tip-branch no agreement).

## v2 (pointer-share, zero copy): coded, enc 3fcff538

- layouts take const size_t *buf (local-scan or rc-share); analyses never write buf (all buf[]= are scans, verified).
- corpus 12/12 IDENT; units default 1083/1076 m19-16; FULL/HOLD/FRESH/57904 re-running; PMU v2 A/B running (branch-tip r4/r5 + new2 branch/l1d x2).
- Air after gates + tl1stack-RELEASE.
