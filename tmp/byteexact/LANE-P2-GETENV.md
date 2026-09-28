# LANE-P2-GETENV — cache every per-call getenv gate

STYLE: caveman. numbers-first. base ce3c3dc5. branch lanes/p2-getenv.

## 0. verdict

- GATE PASS. full 0 rows NEW 0 (12784 cells) + hold 0 rows NEW 0 (3008 cells) + fresh 5 rows SUBSET of base 7 NEW 0 + unit green + 0 warnings + bench uplift measured.
- fresh 5-vs-7 delta = stale-baseline drift, NOT this lane: unmodified ce3c3dc5 port_cli == oracle bytes on both delta cells (s22-n100000 e01, s23-n4097 e01; o_sha match base-fresh). proven sec 4.
- uplift (pinned bench corpus, n=35 + interleaved n=36 rerun, medians): enc e09 8-15x, enc e01 2-3.4x, enc e05/e00 neutral, dec neutral. bytes base==new 24/24 cells both runs.

## 1. change (port/src/lzmesh_enc.c only, +178/-63, gates only, no algorithm touch)

- audit: 55 getenv sites pre-change. 25 already static-init cached (T4/VEB/W9/U3/M4/U8/O4/WSTORE/VCONSUME/U5/F1TMLEN). 30 uncached -> all cached.
- converted: f2_keyed_on, f3_storeg_on, f1_on, yf_l9cut_on, yf_svisg_on, vpins_l9mid_on, ze01_l1cut_on, aae01big_fixpt_on, aae01big_v1h3_on, yquad_l1mid_on (10x *_on, static-init idiom per T4/VEB precedent).
- o3_env(name) had 1 caller (O3_TMTLO, per-span hot) -> folded into cached lzmesh_o3_tmtlo_on(), old fn deleted.
- i5_tr (I5_SLOT, per-store hot) -> slot parsed once inside fn.
- inline sites -> cached helpers: UPINS_LEGA, U9_SKIPSITES, WPINS_S2DBG x2 (per-query + per-chain-step, e01 hot), W9_TAKETRACE, T4_TRACE x2, WPINS_J4TRACE, F1_DBG x6.
- left uncached (init-time, not per-call): lzmesh_i5_env (6 calls/encode via mode_init), port_cli DECODE_SIZE (1/invocation), oracle_probe (test tool).
- override semantics: read-once-at-first-call (same as existing cached gates). env set before first call takes effect; later setenv/unsetenv mid-process does not. verified: YF_SVISG=0 changes bytes identically base vs new; F1_DBG=1 trace fires.

## 2. battery (oracle tmp/portrepo/oracle_probe, port wt port_cli, tier full e00,e01,e05,e09)

| tier | seeds | cells | rows | base rows | NEW | verdict |
|---|---|---|---|---|---|---|
| full | 17 off 0 | 12784 | 0 | 0 | 0 | PASS |
| hold | 4 off 17 | 3008 | 0 | 0 | 0 | PASS |
| fresh | 4 off 21 | 3008 | 5 | 7 | 0 | FAIL (base FAIL too) |

- setdiff by full finding-row string. bases never re-run.

## 3. unit + build

- make clean && make unit: exit 0, all suites fail=0 (xfail pre-existing), 0 warnings (grep -ci warning = 0 on full build log).

## 4. fresh-drift proof (FIXED s22-n100000 e01 + s23-n4097 e01)

- base port_cli built from ce3c3dc5:port/src/lzmesh_enc.c + unchanged dec/cli objects.
- both cells: base bytes == oracle bytes == patched bytes (cmp; oracle sha = base-fresh o_sha 468219b8a4f8bd3d / d117cf0726a74e47). base-fresh predates an e01 fix already in ce3c3dc5.

## 5. bench (port/bench/corpus pinned, drift-check OK x3, BENCH_REPS n=35 run1 + 6x6 interleaved run2)

- run1 medians (p10-p90): L9 enc mixed 8.39x (base 701ms 506-1328 / new 84ms 64-222), text 12.44x (1832ms 1108-9321 / 147ms 123-215). L1 enc mixed 2.07x, text 1.88x. L5/L0 enc bands overlap (noise; run1 medians <1x).
- run2 interleaved medians: L9 enc mixed 14.65x, text 8.12x. L1 enc mixed 3.37x, text 3.42x. L5 enc 1.07x/1.41x (neutral-up). L0 enc 0.92x/1.01x (neutral). dec all 0.83-1.04x neutral (untouched; run1 text-L1-dec 0.47x = load noise, run2 1.01x).
- box heavily loaded both runs (parallel lanes); L9/L1 bands non-overlapping = real. TSVs: tmp/p2-getenv/bench_{base,new}{,2}.tsv.
- expectation was ~7-16x e09/e01: e09 hits it; e01 2-3.4x on bench corpus (shape differs from profile corpus).

## 6. files

- port/src/lzmesh_enc.c (only src change).
- scratch: tmp/p2-getenv/{build.log,full,hold,fresh,bench_*.tsv,bench_*.err,basebuild/}.
