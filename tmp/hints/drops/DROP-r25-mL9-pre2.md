# DROP-r25-mL9-pre2 (B2pre-P2a RED: 0/24 all-OV null (mL9e -0.7, mL0e -0.3); P1+P2a RED -> HOLD)

lane: r25-mL9 | B2pre-P2a: r25ab-pertpre.sh VEH=pert2a RUNS=2 REPS=7 n=14 k=7
(veh-PGO vs pert2a-PGO), Air, CONFIRM m1791145980, submit 20:44:57Z, exit 0.
load 1.42 flat. cmp reads pert-vs-veh.

## result (n=14/12, primary 0 SEP / 24 OV)

- mL9e std PRIMARY: base 119.33 (117.85-119.81) -> opt 118.54 (117.29-119.35) -0.7% OV.
  drop-1: -0.7% OV. falsifier CLEAN. rule (a): DELTA -0.7 < +0.3 = FAIL.
- mL0e std PRIMARY: -0.3% OV (drop-1: -0.3 OV). rule (b): need >= +1.5 = FAIL.
- tL0e: +0.7 OV primary / +0.7 SEP drop-1 (opt-faster, secondary-only, consistent direction).
- rest: all OV, |DELTA| <= 0.7 (except quantized zeros-dec noise). 0 slower primary.
- rule (c) PASS, (d) PASS; (a)+(b) FAIL => RED.

## mechanism read

- P2a is a TOTAL NULL: 166 global -S flips measured ZERO anywhere. the V0
  profile-summary flips (bzero/i4w inline churn, frame shifts) are perf-neutral;
  with r2 no-op (DROP-pert2), nothing moves. confirms the V0 -S ranking (P1's
  locus move was the only live lever; it went wrong-way).
- P2a KILLED as shape fix (bytes stay banked). memo p2valid1 over-unroll
  mechanism: tip-only, does not engage V0 (DROP-pert2 stands).

## verdict: HOLD (PRE-REG v4: P1 RED + P2a RED -> HOLD, no gate)

- 3 burns used (B1reg + P1pre + P2apre), cap 5 respected, track exhausted.
  no ship claim (nothing >=5; vetos stand). laypad correctly UNRUN.
- R26 seeds: runscan-v2 forward-port (deletion-class PGO risk, needs isolation) |
  h3 decision-beds (arm redundancy vs FULL) | P3 Os-flush (unburned 3rd draw) |
  memo V0-locus re-bed (tip closure did not transfer) | V0-warmed bank (+4.7 n=35).

## hygiene

- PERT-IDENT 12/12 (enforced, exit 0). load/pin uniform. evidence
  port/bench/air/r25mL9/ab-pertpre-P2a/.

## consumes

- PRE-REG v4 | DROP-pre1 (P1 RED) | DROP-pert2 (V0-vs-tip) | p2valid1 (tip validation).
