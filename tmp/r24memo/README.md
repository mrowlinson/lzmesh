# tmp/r24memo — R24 memo bed evidence (bed-only lane, port/ zero-diff)

base: lanes/lane-4 @add6cd20d (R23 land, tL9d D1P4+PGO SHIP +23.8 tip enc 3fec8aa3/dec 0dae2df4).
worktree wt-r24-memo. NVME scratch: waves/r24-memo/{deccensus,plateau,pgo,tmp}/.

## rigs

- patch/mk_deccensus.py — instrumented dec copy generator (R23 + re-pin 0dae2df4 + R24-Q1 token extension: tok/litf/selh/lenf/rep/new/sbh/p4skip/p4leg/sbfb). usage: mk_deccensus.py <portdir> <outdir>.
- patch/census_cli.c — decode stdin->stdout + census to stderr (R23 unmodified). bytes gate vs port_cli.
- patch/libmallocnt.c — malloc-count interpose dylib (counts only; NEW R24). usage: DYLD_INSERT_LIBRARIES=... MALLOCNT_OUT=...
- patch/dec_nt.c — dec-only driver, file input, no stdio, DECNT_NODEC calibration (NEW R24).
- patch/asmcensus.py — per-function -S census (lines/ld/st/cbr + cold split; NEW R24). usage: asmcensus.py <file.s> <fns...>.
- patch/plateau.py — rep-position medians from gated TSVs (R23 unmodified).
- patch/bench_rusage.c, patch/libclimbstat.c, patch/bench_climb.c, patch/libclimbaddr.c — R23 climb rigs (carried, unused R24; box load 131).

## gates matrix

- deccensus: 12/12 EXACT (census == port_cli == corpus) + re-gate 12/12 post-extension + byte-closure + sbh==new EXACT + P4skip==litf0 EXACT.
- mallocnt: nodec baseline 27/26/0/27 deterministic 4/4; dec 16/70543 (L5) + 16/69889 (L9), free-matched.
- plateau: 7 analyses, 5 runs x 7 reps medians, zeros control 0.00%.
- pgo: T0 rc0 warn1-known + PGO-IDENT 24/24 + profdata 16683192 + show-all.txt + dec-base/pgo.s.

## beds that did not resolve (honest record)

- per-leg PGO timing attribution: static only (post-fusion split approximate; needs hunter vehicles + Air A/B).
- tL5d-only train weights: offered, not run (analysis-only follow-up).
- climb residual reps3-7 carrier: still OPEN (plateau1 adds timing-side support for cache-line warmth; PMU LLC-miss-per-rep still unavailable).
