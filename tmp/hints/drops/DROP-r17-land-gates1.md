# DROP-r17-land-gates1 (land live gates on merged SHIP tip: all green, 1 ship)

lane: r17-land (first-hand runs, Air batch pid 64398, idle M1; local box
load ~350 made local infeasible => Air per serial protocol: no
CLAIM-air-slot, idle 1.42/8cpu/27.0.1, batch remote; bytes-only so
cool-down N/A. local attempt killed pre-complete, single source = Air).
tree: lanes/r17-land merged tip (tL9 D20 c9f8cefd + matrix pins + memo +
drops + dispatch; enc c9f8cefd / dec db4ae6b7).

## gates
- builds: cli-base (c5ed7082) + cli-new (c9f8cefd) + default + scalar
  port_cli rc=0 warn 0 (Air M1, clang 21; enc c9f8cefd / dec db4ae6b7).
- prescreen base-vs-new on merged tip: FULL 12784/0 (310.4s) + HOLD
  3008/0 (71.3s) + FRESH 3008/0 (72.5s) + d77 57904/0 (1411.1s),
  e00,e01,e05,e09.
- units: default 1076/6/0 + TRUE-scalar 1076/6/0 (50 scalar cc lines,
  -B rebuild; default PASS-lines IDENTICAL lane D20).
- smoke oracle: default 1232/0 PASS + scalar 1232/0 PASS.
- port selftest OK (loopback PASS + sabotage FAIL).

## verdicts carried (land recomputed, not trusted)
- tL9 D20 ab1 1/23/0 + prescreen 1/23/0 (24-cell cmp recompute EXACT x2) +
  -S 1-prfm/outline/tail-call + bytes NEW=0 all tiers => SHIP (bar met).
- mL9 layout 0/24/0 (recompute EXACT) + R16 ab1 4/20/0 re-verified (vehicle
  stands) + bank md5 0e5d9667 file-confirmed => HOLD 4/5 (miss by 1).
- matrix top-5 EXACT n=70 + DIV md5 5d68b09c + PGO 6/18/0 + 2/2 + 22/22
  (all recomputed) => RANKED.
- Q/A 2/2 FORMAL (both read, verdicts bedded); dispatch 18/18 sub-15s
  recomputed + land tail 47 triaged.

## consumes
- DROP-r17-tL9-shape1/drill1/census1/air1/air2/air3/air4/air5/air6/gate1 +
  DROP-r17-mL9-air1/bytes1 + DROP-r17-matrix-1-matrix/2-pgo +
  DROP-r17-memo-pmu1/pmu2/pmu3/pmu4/flood1/flood2 (all read + re-derived).
