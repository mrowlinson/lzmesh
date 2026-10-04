# DROP-r25-mL9-pre1 (B2pre-P1 RED: mL9e DELTA +1.0 OV but mL0e DELTA -1.6 wrong-way + tL0e -4.0 SEP; P1 KILLED as shape fix)

lane: r25-mL9 | B2pre-P1: r25ab-pertpre.sh VEH=pert1 RUNS=2 REPS=7 n=14 k=7
(veh-PGO vs pert1-PGO), Air, CONFIRM m1791145980, submit 20:40:34Z, exit 0.
load 1.26 flat. cmp reads pert-vs-veh.

## flagship mL9e (n=14/12)

- std PRIMARY: base 118.65 (116.89-119.27) -> opt 119.85 (118.65-120.35) +1.0% OV.
- drop-1 secondary: +1.0% OV. falsifier CLEAN (secondary~=primary, no flip).
- rule (a): DELTA +1.0 >= +0.3 (double-red gap-closing) = PASS (OV but clears delta bar).

## shape (RED)

- mL0e std PRIMARY: base 395.57 -> opt 389.41, -1.6% OV pert-SLOWER (drop-1: -1.6 SEP).
  rule (b): need pert-faster DELTA >= +1.5; got -1.6 = FAIL (wrong way).
- tL0e std PRIMARY: -4.0% SEP-slower (drop-1: -4.1 SEP). rule (c): 0 SEP-slower = FAIL.
- rest: L5s neutral-or-better (mL5e +0.4 / tL5e -0.1 / tL5d -0.2 / mL5d +0.7 OV); rest OV.

## mechanism read

- P1's noinline drain call costs ~1.6-4% on emit-bound L0 cells (call overhead
  per ~8 puts; mL0e/tL0e both emit-bound). the smaller-hot-loop gain did not
  materialize; net wrong-way. locus move confirmed real (cells moved) but
  SIGN-negative. P1 KILLED as shape fix (bytes stay banked).
- flagship +1.0 OV: global-flip noise-or-gain (unresolved, moot for verdict).

## hygiene

- PERT-IDENT 12/12 (script-enforced, exit 0). load/pin uniform. evidence
  port/bench/air/r25mL9/ab-pertpre-P1/ (pulled pre-P2a-overwrite).

## next

- B2pre-P2a (same script VEH=pert2a, same GREEN). P1 RED -> P2a per v4.

## consumes

- PRE-REG v4 (double-red GREEN) | DROP-b1reg (branch trigger) | ADD1/P1 spec |
  p1valid1 (decision-flip validated; direction needed Air: now measured negative).
