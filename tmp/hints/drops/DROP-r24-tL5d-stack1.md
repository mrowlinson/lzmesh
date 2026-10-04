# DROP-r24-tL5d-stack1 (beds: B1 fused-build BANKED + P2 single-alloc BANKED; 5 kills with cause; R1m pending Q3)

lane: r24-tL5d | flagship tL5d-DECODE | base add6cd20d dec 0dae2df4 | rig: NVME build/ (dec copies + ab.py rotated interleave, fnv-gated).

## BANKED (bytes-clean, -S slim, local sign; Air prescreen decides)

- B1 build-fuse (ncount into lens pass + sum-from-ncount 11 iters): fnv MATCH;
  -S build 225->222 lines, loops 8->7, spills 10->10; local -0.96% n=10 then
  -9.79% n=12 (magnitudes = load noise, SIGN stable 2/2, fnv MATCH both).
- P2 single-alloc (two-phase count0-check + one malloc + carve + base out-param,
  wrap-guarded, OOM-shape any-fail=>reject): fnv MATCH all 4 levels; local
  +0.51% n=10 (neutral-in-noise, R23-parked as predicted, Air followup).
  16 mallocs -> 5/block-set per decode (malloc-count bed owed pre-ship).

## KILLED with cause (no bed burned except -O3)

- S1-checkfuse: compiler ALREADY fused len==0||len>maxlen (sub/cmn/b.ls in -S). DEAD by read.
- S1i budget-div: 0 udiv/sdiv in substream (div-by-const -> mul). DEAD by read.
- D2-outline: (a) PGO-collision per FORMAL Q2; (b) mechanism dead anyway: loop
  calls (memcpy x2 + match_copy + escapes) ARE the spill source; outlining adds
  call boundaries, cannot remove spills. DEAD by analysis (memo + codegen).
- R1-guard (suffix guard-once): needs tok+dist scan (sb data-dependent, no
  closed-form unlike symdec); scan ~6 ops/token >= check ~4 ops/token.
  DEAD on arithmetic. uniform-bound variant too loose 4x on corpus.
- -O3 decode: +18.10% SLOWER n=8 (fnv MATCH). KILLED measured (bloat misfire).

## PENDING

- R1m lit-bound-drop (~0.2-0.3%): proof stuck on oracle's lit term-clamp rule;
  Q3 filed (oracle bed). keep-if-bearing.
- PGO-stack: tL5d PGO +6.2 OV closer + code (RULING-PGO-SHIP). stack math after Air.

## consumes

- ANSWER-r24-tL5d-2-FORMAL (fusion + saturate/open frame; killed D2) |
  DROP-r24-memo-pgoclose3 (closer reprice) | dec-base.s + dec-b1.s (own -S).
