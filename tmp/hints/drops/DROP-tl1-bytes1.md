# DROP-tl1-bytes1 (H5-j4 bytes green + PMU collision lesson; 2026-10-02)

lane: tl1 (lanes/r13-tl1, wt tmp/wt-r13-tl1). delta: H5 J4 L1-spec gate,
enc e3e77a54 vs union 0db0b219 (port diff: enc.c only, +12/-6).

## bytes (all first-hand, base CLI e80ccea1 vs H5 CLI b84a6a18)
- FULL 12784/0 (69.0s, seeds 17 off 0, e00,e01,e05,e09)
- HOLD 3008/0 (11.8s, seeds 4 off 17) + FRESH 3008/0 (11.7s, seeds 4 off 21)
- units default 1083/1076 rc=0 0FAIL 6XFAIL ^PASS-md5 78dd0b77 CANONICAL
- units scalar 1074/1067 rc=0 0FAIL 6XFAIL ^PASS-md5 9b88645e CANONICAL
- smoke 1232/0 x2 (main oracle 91fad3fd 39.8s + canon-build 5bbada94 41.9s)
- matrix-12 spot: 9 cells m0/ck IDENT (tL1 dd24../mL1 bf3f../tL5 9780../mL5 a38a..)
- 57904-direct (77 seeds): RUNNING.

## PMU (run13, branch mode, reps 1500; YIELDED per PMU-MUTEX l0res->memo->tl1)
- usable: tL1base br 6.72378e9/6.74417e9 (r1/r2 agree 0.3%; memo-absolute
  4.622M/enc x1500 = 6.93e9 corroborates within 3%).
- CORRUPTION (not just voids): mL1base-r1 rc=0 but br 1.01691e9 vs H5 pair
  2.48170e9/2.48538e9 (agree 0.15%) vs memo-absolute 1.741M x1500 = 2.61e9.
  base-r1 undercounted 2.5x under kperf contention DESPITE rc=0. rule: rc=0
  != valid; require cross-run agreement + absolute corroboration.
- voids: tL1h5-r1+r2 + mL1base-r2 (0 rows, kperf lock). H5 delta PENDING
  2 clean tL1h5 + 2 clean mL1base runs after memo PMU-DONE.
- rig: tmp/r13tl1/pmu/ (enc_loop.c + opts + agg from r12memo; run_pmu13.sh).

## pending
- PMU re-run (post-mutex) -> H5 price -> Air A/B (post-matrix-release) ->
  SHIP/HOLD verdict. Q1 open (memo). ruling open (land via dispatcher).
