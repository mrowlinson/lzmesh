# tmp/r23memo — R23 memo bed evidence (bed-only lane, port/ zero-diff)

base: lanes/lane-4 @9a4c6fc0c (R22 land, 0 ships, H9 tip enc 3fec8aa3/dec db4ae6b7).
worktree wt-r23-memo. NVME scratch: waves/r23-memo/{climb,deccensus,formal,pgo,tmp}/.

## rigs

- patch/bench_rusage.c — per-rep rusage census (bed A). cc + port/liblzmesh.a; bytes EXACT.
- patch/libclimbstat.c — malloc-latency interpose dylib (bed B, DYLD_INSERT_LIBRARIES).
- patch/bench_climb.c — bed B driver (sets climb_rep via dlsym).
- patch/libclimbaddr.c — heap-address-reuse interpose dylib (bed C; hand-rolled log format, no libc in path).
- patch/mk_deccensus.py — instrumented dec copy generator (pin-verified anchors). usage: mk_deccensus.py <portdir> <outdir>.
- patch/census_cli.c — decode stdin->stdout + census to stderr. bytes gate vs port_cli.
- patch/plateau.py — rep-position medians from gated TSVs. usage: plateau.py <bbase> <bnew> <sub> <level> <op>.

## gates matrix

- climb A: 10 rounds x7 x2 cells, out EXACT (mL9e 32708, tL9e 79169) all 140.
- climb B: 20 rounds x7 mL9e, counts flat 140/140, bytes EXACT.
- climb C: 5 rounds x7, 435 lines each, deterministic counts.
- deccensus: 12/12 EXACT (census == port_cli == corpus) + IDENT-x2 + byte-closure +1 fb.
- formal: 40 R21/R22 PGO TSVs, plateau 2/2 + dec-climb 2/2.
- pgo: T0 rc0 warn1-known + IDENT 12/12; T3 rc0 + IDENT 12/12.

## beds that did not resolve (honest record)

- climb residual reps3-7 carrier: OPEN (needs PMU LLC-miss-per-rep or quiet-wall ABBA; spec in climb1).
- T3 timing sign: Air-only (diet-codegen-shape gamble; static census only).
- one popped inbox body truncated at pop (600c cap); artifacts recovered directly; resend requested where needed.
