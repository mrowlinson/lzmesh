# DROP-r23-tL9d-stack1 (D1P4 vehicle fully bytes-gated: D1 build ~3.5% + P4 lit0 ~8% local; PGO stacks; math +23 not +5)

lane: r23-tL9d | flagship tL9d-DECODE | tree 6d0de0689 (base 9a4c6fc0c dec db4ae6b7). R23 PGO anchor tL9d +6.0 SEP (matrix-2).

## D1 (huffman build, FRESH lead ~3.5% local tL9d)

- find: profile build ~12% + rev ~2.5% (xctrace x2). build = 32 builds/decode
  x (1024-cell zero + 256-lens scan + 2560-branch double loop + rev loop/sym +
  per-cell collision branch).
- variant: rev-loop => branchless 16-bit reverse + shift (exhaustive proof all
  2046 pairs). scatter => counting form (2x256 passes, first-code closed form,
  identical canonical codes/tables). over-subscribe + collision checks DROPPED
  (Kraft==1024 gate above => complete code => dead; old comments agreed).
- local: rev ~0.6 + scatter ~1.2 + checks ~0.3 = V3 +2-3.5% (rotated interleave
  x8, wins 6/8 rounds). bytes-identical tables (pins+fnv 12/12 cells).

## P4 (replay lit-0 skip, FRESH lead ~8% local p10, layout-independent)

- find: fast-loop asm ~15 predicted branches + spill reloads/token; lit_f==0
  82% still runs bound check + clamp + lit_n check + take ladder.
- variant: lit_f==0 => run=0/take=0, skip block. Proof: checks vacuous under
  lit_used<=lit_n invariant (base gated, step checked) + lit_n<=lit_bound.
  Same bytes, same FAILs. v6b layout-shift == v6 (12/12 p10s beat D1).
- local: +8% p10 (322-331 vs 349-357), medians noisier under load (all v6 wins
  8/8). pins+fnv 12/12 EXACT.

## kills/parks

- P3 lanes_parse byte-walk KILLED (-2.5% measured; per-bit branch mispredicts
  beat const-8 shifts — old div assumption wrong, asm-checked).
- P2 single-alloc PARKED (local neutral; mallocs=16/~70KB censused, OOM-shape
  design done, needs quiet-box followup — not in vehicle).
- bulk memcpy / checked tails / fill-move: dust/0-fire, memo-concurred kills.

## bytes (final 0dae2df4; warn0; pins EXACT 79169/32708 + PGO-IDENT 24/24)

- units x2 1076/6/0 + 1076/6/0 rc0 (default + TRUE-scalar, port_cli first).
- smoke x2 1232/0 + 1232/0 PASS (Apple oracle).
- FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 PASS (base-vs-tree).
- -S: 128099 -> 130051 (+1952 comments/re-indent); fn 52==52; cond-br
  633->630 (-3); bl 40==40.
- evidence: branch port/results/r23tL9d-* + port/bench/air/r23tL9d/ (pins +
  scripts + ab1/ab-gate/ab-lay) + LANE-R23-TL9D.

## stack math + prescreen plan (both pp conventions at gate)

- tL9d: PGO 6.0 SEP + D1P4 code ~11% local => prescreen n=14 REPS-matched
  (gate1 lesson): tL9d +21.2% SEP (8 SEP/16 OV/0 slower) => GATE n=35 same
  vehicle warranted (no gray).
- cross-lane: B1P2 adopted by mL9 (credited); M2-kill + T3-kill noted (encode
  side unaffected by this dec-only vehicle).

## consumes

- DROP-r23-tL9d-prof1 (census+profile+prices) | DROP-r23-memo-deccensus1
  (EXACT cross-check, OP-bound read) | DROP-r23-matrix-2-pgo (6.0 anchor) |
  DROP-r23-mL9-gate1 (REPS lesson) | RULING-PGO-SHIP (PGO shippable).
