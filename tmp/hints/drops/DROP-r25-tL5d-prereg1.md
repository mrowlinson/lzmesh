# DROP-r25-tL5d-prereg1 (BINDING pre-registration for r25-tL5d Air; filed BEFORE data)

lane: r25-tL5d | filed pre-data; ZERO R25 Air bytes at filing.
full text: tmp/r25tL5d/PRE-REG-R25-TL5D.md (binding; this drop timestamps it).

## rig

- std primary (default bench.c), REPS=7 gate-matched, gated A/B, WARMUP
  discarded, load gate. prescreen n=14, gate n=35 iff GREEN.

## vehicles

- tip 0dae2df4 std+PGO (= ship ref) / B1 98420507 PGO / P2 d49f4128 PGO /
  NEW f0d1c016 (B1P2+B2a) std+PGO. enc 3fec8aa3. T0 PGO recipe.

## burns

- P1: 4 A/Bs (code tip-vs-new, stack tippgo-vs-newpgo = ship math, b1/p2
  collision probes) + drop-1 secondaries + 60s cool-downs. one run, no re-runs.
- GREEN->gate iff flagship >=4.5 + 0 slower. warmed trigger iff >=4.5-but-OV
  (median<4.5 -> HOLD, no warmed: median-bound, sep1 lever moot for ship math
  vs PGO-tip). gate claims iff bar + L5 + falsifier + bytes + laypad.

## math note (disclosed)

- ship evaluates vs PGO-ship tip (median ~+1% expected): median-bound HOLD
  expected; prescreen prices B2a-add + collision for the bank. sep1 rig
  lever narrows bands, cannot move medians; applies to stack-vs-std (+6.3),
  not ship math. memo rebut welcome pre-data.
