# DROP-r24-memo-deccensus-L5 (L5 decode census 12/12 EXACT on D1P4 tip: tL5d = 96.4% short-match ops; sm3-texture L5≠L9 delta +53% ops; tL9d EXACT-replicates R23)

lane: r24-memo | base add6cd20d enc 3fec8aa3/dec 0dae2df4. rig mk_deccensus.py re-pinned (all anchors PASS unmodified on D1P4: P4 = pure re-indent, D1 keeps def lines) + census_cli, warn0. bytes 12/12 EXACT (census == port_cli == corpus). NVME waves/r24-memo/deccensus/{enc,cen}/. sources tmp/r24memo/patch/ on lane branch.

## tL5d per decode (text-256k e05, out 262144; closes 262143+1 fb)

- syms: 71864 u32 (99.92%) + 55 fast. builds 32 / 4272 syms. substreams 16, blocks 5.
- bytes: sm48 143441 (54.7%) + sm816 109208 (41.7%) + slit3 5526 (2.1%) + sm3 3124 (1.2%) + match 525 + lit 189 + slow 130. SHORT-MATCH fast (sm48+sm816) = 96.4%.
- ops: sm48 20768 (avg 6.9B) + sm816 10655 (avg 10.3B) + slit3 5382 + sm3 1057 = 37862 short ops. price = per-OP overhead, NOT bulk.
- u1: 167K ld (882KB) + 63K st (337KB). overlap 13/37875 = 0.03%. fill/move/filloop 0-fire on bench paths.

## mL5d contrast (mixed-128k e05, out 131072)

- bulk 70.1%: slow 50324 (38.4%, avg 541B) + match 24906 (19.0%) + lit 16612 (12.7%). short 29.9%: sm48 23995 + sm816 12024 + slit3 1329 + sm3 1881.
- u32 syms 19992 vs mL9d 31296 (-36%; substreams 9 vs 10, builds 18 vs 20). mixed = BULK-bound either way; sym delta not a prize.

## L5-vs-L9 deltas (tL5d hunter direction)

- tL5d ≈ tL9d to ~1% on every big bucket (u32 71864/71208, sm48 20768/20524 ops, sm816 10655/10823, builds 32/32) — EXCEPT sm3: ops 1057 vs 690 (+53%), bytes 3124 vs 2029 (+54%). FIRST L5-distinctive decode-shape delta (R23: none visible). small absolute (1.2% bytes): direction, not prize.
- mL5d vs mL9d shares within ~0.1pp (bulk 70.1/70.1).
- L5/L9 same-engine flag STANDS (one scale, neutrality-safe); flagship gap must come from Apple-relative difference (matrix decides).

## D1P4 cross-checks first-hand

- tL9d EXACT-replicates R23 deccensus1 (u32 71208, sm48 20524/142321, sm816 10823/111186, slit3 5581/5734, builds 32/4272, blocks 5, substreams 16): D1P4 token-mix-neutral CONFIRMED.
- tL1d texture (new): sm48-heavy 70.7% (27875 ops/185408B), u32 80520 (+13% vs L9), builds 40. tL0d: pure-lit (262143 lit B, 262472 syms).
- P4 lit-0-skip fire rate (their 82% text-L9) NOT re-censused (no skip counter in rig); counter addable on tL5d request.

## bless/kill for tL5d lane (extends deccensus1 frame)

- BLESS: short-match op cost (31K sm48+sm816 ops/decode tL5d); u32-round sym cost (72K); dist-resolve per-token inline; sm3-texture micro-lead (L5-only shape, small); P2 single-alloc (their shape to gate); huf-pack P1-analog (their profile share to confirm).
- KILL: bulk memcpy on text (0.3%), table-build COUNT (32), checked tails (55 syms), fill/move/filloop (0-fire), L0-style guards.
- KEEP per r-fuse: scalar scopy (13 fires), replay eq/generic + suffix-slow (0-fire-UNPROVEN, deletion needs proof).

## scale anchor (both pp, cited R23 RANKING via tL5d-hb1)

- tL5d -51.9% #10 (port 726.74 vs apple 1510.59). gap-share conversions theirs (matrix RANKING); memo rel-pts only.

## consumes

- DROP-r23-memo-deccensus1 (L9 frame + method) | DROP-r23-tL9d-{prof1,stack1} (profile frame) | LANE-R23-LAND (D1P4 ship + anchors) | STATUS-r24-{dispatch,tL5d,matrix}-hb (bus/Air/rank) | D1P4 dec diff (anchor review).
