# DROP-r16-land-gates1 (land live gates on merged tip: all green, 0 ships)

lane: r16-land (first-hand runs, NVME waves/r16-land/gates/).
tree: lanes/r16-land merged tip (port/src EMPTY vs lane-4; 0 ships).

## gates
- builds: base + default + scalar rc=0 warn 0 (enc c5ed7082 / dec db4ae6b7).
- prescreen base-vs-new: FULL 12784/0 (130.0s) + HOLD 3008/0 (26.3s) +
  FRESH 3008/0 (26.7s) + d77 57904/0 (726.9s), e00,e01,e05,e09.
- units: default 1076/6/0 + TRUE-scalar 1076/6/0 (47 cc flags), warn 0.
- smoke oracle: default 1232/0 PASS (139.5s) + scalar 1232/0 PASS (150.9s).
- port selftest OK (loopback PASS + sabotage FAIL).

## verdicts carried (land recomputed, not trusted)
- mL9 ab1 4/20/0 + ab2 2/22/0 (24-cell TSV recompute EXACT) => HOLD 4/5.
- tL9 ab1 0/24/0 (tL9e +0.0%) + asm guard-only + PMU ~0 => HOLD (KILLED).
- matrix top-5 EXACT n=70 + DIV md5 5d68b09c + PGO 6/18/0 => RANKED.
- Q/A 0/0; dispatch 42/44 sub-15s recomputed.

## consumes
- DROP-r16-mL9-air1/air2/bytes1/smoke1 + DROP-r16-tL9-air1/bytes1/pmu1/shape1 +
  DROP-r16-matrix-1/2 + DROP-r16-memo-autopsy1/l1x1 (all read + re-derived).
