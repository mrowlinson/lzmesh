# DROP-r25-mL9-knob1 (R24-WARM knob re-applied verbatim + default-identical gate PASS x4)

lane: r25-mL9 | local box, no Air. bench.c md5 553c853dab2dc5d7b6f144449a598d5b
(R24 PRE-REG pin EXACT).

## gate (PRE-REG sec1, pre-burn requirement)

- builds: knob bench + orig bench (HEAD source + same lib), rc0 x2, warn class
  unchanged (build log NVME).
- runs (-n 1, 3 corpora): orig rc0, knob-unset rc0, knob-=1 rc0, knob-=7 rc0.
- stderr: empty x4 (0 bytes each).
- row-structure (cols 1-5, timing stripped): 24 rows each, md5
  3d3833a3bc3c0cb3b24c708a4038e926 x4 IDENTICAL.
- verdict: PASS. k=7 warmed rig armed for B1reg.

## consumes

- PRE-REG-R25-ML9 sec1 | tmp/r24mL9/patch/bench-warmup.diff (recipe).
