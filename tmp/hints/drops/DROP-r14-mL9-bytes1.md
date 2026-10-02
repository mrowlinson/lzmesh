# DROP-r14-mL9-bytes1 (runscan-fuse bytes GREEN, PMU anchor, Air queued)

lane: r14-mL9 | base union tip enc 992a8804 | new enc 2d2ef62e (+77/-24 enc.c only, dec db4ae6b7).
mech: 1 shared runscan feeds u29/u30/u32 layouts (fuse-copy; NULL=stock).

## bytes (first-hand, base /tmp/r14mL9-cli-base vs new port/port_cli)

- FULL 12784/0 (77.1s) + HOLD 3008/0 (15.9s) + FRESH 3008/0 (18.2s), e00-e09.
- 57904-direct 57904/0 (403.4s) NEW=0.
- units default 1083/1076 rc0 0FAIL m19-16 + TRUE-scalar 1083/1076 rc0 m19-16 (clean rebuild -DLZMESH_SCALAR=1, 4 scalar cc lines, warn 0 both).
- smoke 1232/0 PASS default (60.9s) + scalar (49.0s, local oracle_probe).
- corpus 12/12 m0/ck IDENT. asm +16 lines vs tip (77222/77206; tip == memo count).

## PMU anchor (tip mL9, 3000 reps, xctrace CPU Counters)

- ld 3.68M / st 2.80M / br 2.19M / taken 1.19M per rep (l1d r1/r2 agree <1.7%; branch r2 single, r3 running).
- l1d_miss_st 677K/rep (24% of stores! streaming writes) vs miss_ld 107K/rep (2.9%).
- bottlenecks mode load-noisy (r1/r2 2x apart), dropped for A/B.
- A/B (new branch/l1d x2 + branch-tip-r3) running; PMU-DONE + numbers to follow.

## Air

- HOLD per dispatcher serial (tl1stack next, then me). A/B n=35 incremental vs union tip when free.
- R14 base flags (matrix-1): mL9e 104.43/-64.8 #1, tL9e 80.10/-64.7.
