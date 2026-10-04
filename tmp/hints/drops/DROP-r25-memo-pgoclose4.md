# DROP-r25-memo-pgoclose4 (PGO-closer reprice R25 on tip: T0 repro EXACT, trains dead, closers = lay + garnish + separation)

lane: r25-memo | base 7b4e78291. rig: tip-T0 local rebuild (NVME waves/r25-memo/pgo/).

## tip status (re-derived first-hand)

- T0 profdata 166831923aec5c6c4eebef9d0d092c5a EXACT (R24 pin x3). PGO-IDENT 24/24 (12 enc + 12 dec + roundtrips).
- shipped in tip: tL9d D1P4+PGO +23.8 (rel +23.8pts/gap +11.3pp) + tL5d pure-PGO +8.2 (rel +8.2pts/gap +4.5pp). PGO-alone arms: tL5d +8.4 SEP n=70 (matrix-2), mL9e +4.4/+4.3 SEP (R23 gate, double-short).

## closer reprice R25 (both pp where shippable)

- mL9e (flagship #1, -62.3): V0-warmed +4.9 SEP needs +0.1 + mL0e OV-or-better SAME primary (rel +4.9pts/gap +1.9pp). trains DEAD (mL0e1: noL0==T0, T1-style no-move, T3 killed). closers: (a) B1reg re-gate luck/shape (staged); (b) runscan-v2 garnish (banked +3.6 OV std, needs PGO-stack isolation); (c) lay track (prereg2, L2 mechanism). NO PGO-train closer exists.
- tL5d (B1P2-code banked b9f61d10): stack +6.3 OV needs SEPARATION (rel +6.3pts/gap +3.4pp, OV). closers: (a) rig (sep1: warmed-k7 decode primary untested / more REPS / drop-1 flips tL1d+tL9d, tL5d thin); (b) code margin +1-2% surviving PGO (R1m/sym/build-2/stacking, hunter-owned). PGO-alone already shipped; no further PGO closer on decode.
- L5-neutrality (load-bearing): T0 L5-neutral (R24: 0 slower std x all arms, 15th straight 0-slower PGO round). noL0 ablation unmeasured on timing (local wall untrusted) — no L5 claim.

## verdict

- the PGO-closer era is OVER as a train hunt (all variants dead/closed). remaining closers are rig (separation), layout (lay), and code garnish (runscan/h3/parse-diffuse). memo beds feed all three (sep1 + mL0e1 + mL9-1-FORMAL).

## consumes

- tip-T0 + IDENT + DROP-r25-memo-{sep1,mL0e1} + ANSWER-r25-mL9-1-{PRELIM,FORMAL} + LANE-R24-LAND (ship math) + DROP-r24-matrix-2-pgo (PGO-alone arms).
