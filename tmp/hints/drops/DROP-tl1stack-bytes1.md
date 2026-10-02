# DROP-tl1stack-bytes1 (TEXT-L1-STACK bytes green + local35 EGATED; 2026-10-02)

lane: r14-tl1stack (lanes/r14-tl1stack, wt tmp/wt-r14-tl1stack). base: land tip
enc 992a8804. delta: H5 rebase (J4 L1-spec) + span_hide-spec + g1-hist-4lane
(n-gate 1024), enc 6ecc7e9c vs 992a8804 (enc.c only). dec db4ae6b7 untouched.

## bytes (all first-hand, base CLI ed23fda8 vs stack CLI a161257c)
- FULL 12784/0 (77.8s, seeds 17 off 0, e00,e01,e05,e09)
- HOLD 3008/0 (15.8s, seeds 4 off 17) + FRESH 3008/0 (15.9s, seeds 4 off 21)
- 57904-direct 57904/0 (422.7s, 77 seeds off 0) NEW=0
- units default 1083/1076 rc=0 0FAIL 6XFAIL m19-cli-cap 16 (no SKIP)
- units TRUE-scalar 1083/1076 rc=0 0FAIL 6XFAIL m19 16 (clean rebuild
  -DLZMESH_SCALAR=1, scalar cc lines present; canonical BOTH modes)
- smoke 1232/0 PASS x2 (default 46.5s + scalar 48.7s, oracle_probe local)

## timing
- local35 EGATED (load1 31.5 >= 2x10, box shared by R14 lanes). no claim.
- Air35 queued post-matrix-RELEASED (Air-HOLD acked). stack-incremental
  base = land tip (Q1 INCREMENTAL ruling stands).

## mechanism notes (memo)
- span_hide-spec: both hot sites pre-gate p11_hide (level==1 &&
  pos==last_end) + break qq>=pos above => level/pos retest + qq<last_end
  dead. spec keeps qq>=lo only. debug print sites stock.
- g1-hist-4lane: H1-analog, n-gate 1024 (same fixed cost). tL1 n~3959.
  blast: u37_build (L1/L5/L9) via g1_emit + p16 measure. Air adjudicates
  L5/L9 sides (0-slower bar).
- dbits-4acc NOT included (held as +leg if stack <5).

## pending
- Air35 -> SHIP/HOLD/KILL verdict (bar: 0 SEP-slower + >=5 rel-pts SEP tL1e).
- PGO-stack +12.2 NOT merged (priced closer only, per brief).
