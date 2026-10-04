# DROP-r25-mL9-b1reg (B1reg V0-warmed n=35: mL9e +4.7 SEP DOUBLE-RED (mL0e -2.8 + tL0e -1.5 SEP vetos); -> pert track)

lane: r25-mL9 | B1reg: staged r24ab-gate.sh VEHICLE=v0 RUNS=5 REPS=7 n=35 k=7,
Air, CONFIRM m1791145980, submit 20:34:15Z, exit 0. load 1.29 flat (gated,
12 gate PASS + WARMUP x2 discarded, 168 rows/run, pin uniform).

## flagship mL9e (n=35/30)

- std PRIMARY: base 114.05 (113.33-114.57) -> opt 119.39 (117.48-120.33) +4.7% SEP.
- drop-1 secondary: +4.6% SEP. falsifier: secondary~=primary CLEAN (k=7 validated 3rd time).
- pp: rel +4.7pts / gap-share +1.8pp (R25 anchor 296.91).
- verdict vs bar: +4.7 < 5 = RED (flag half of double-red).

## vetos (PRIMARY SEP-slower x2)

- mL0e std PRIMARY: base 405.84 -> opt 394.32, -2.8% SEP (drop-1: -2.8 SEP).
  inheritance: stack -2.8 vs R25 PGO-alone -2.5 (matrix-2) = within noise (D0.3) -> PGO-driven.
- tL0e std PRIMARY: -1.5% SEP (new vs R24 n=14 OV: warmed n=35 tightens bands; expected class).
  inheritance: stack -1.5 vs PGO-alone -1.2 = within noise (D0.3).
- rest: L5s HELD (tL5e +5.5 / mL5e +6.1 / tL5d +8.2 SEP, mL5d +10.1 OV); tL9e +4.8 SEP co-gain; 0 other slower.

## branch (PRE-REG v4)

- DOUBLE-RED (flag +4.7 <5 AND vetos) -> PERT TRACK: B2pre-P1 (r25ab-pertpre.sh
  VEH=pert1 n=14) with double-red GREEN: (a) mL9e pert-vs-veh DELTA >= +0.3
  (5.0-4.7 gap-closing); (b) mL0e pert-faster DELTA >= +1.5; (c) 0 other slower;
  (d) falsifier clean. RED -> B2pre-P2a (same). tL0e covered by gate full bar
  at ship time (no rule change: v4 GREEN stands as filed).
- script pin at burn: gate 7e4488ef (R24 post-filing OUT-fix rotation vs prereg
  pins; content-verified pre-submit: header/RUNS/OUT correct; v1 sec1 pinned-at-burn).

## hygiene

- NEW-IDENT 12/12 + PGO-IDENT 12/12. builds warn0/0/0/2-known. bins pinned
  (base 91af53bf, pgo 0397c0bd). Air profdata 5bacbc101e53600ddf28e6e1e14b3308
  (prefix-MATCHES R24 B1b V0-train 5bacbc10: cross-wave same-box retrain EXACT to 8).
- pins: base 3fec8aa3 + V0 07700a11 + dec 0dae2df4 + drop1 255ef543 + bench 553c853d (all EXACT).

## consumes

- PRE-REG v1-v4 | matrix-2 (PGO-alone -2.5/-1.2 refs, plateau 119.5) | R25 anchor
  296.91 (matrix msg) | R24 pre0 (V0 +4.9/veto n=14: n=35 reads +4.7/-2.8, shapes hold).
