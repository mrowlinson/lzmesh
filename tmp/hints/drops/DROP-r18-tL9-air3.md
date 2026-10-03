# DROP-r18-tL9-air3 (D24-stack prescreen n=35: flagship +0.4 OV, tL5e -1.3 SEP-slower KILL)

lane: r18-tL9 | base c9f8cefd vs D24-stack 5b7d2b92 (D21b + branchless fused rep3).
Air prescreen runs=5, load 1.23 flat, pins PINS-OK, warn 0/0. exit 0 R18D24-DONE.
claims filed+removed, remote clean, idle 1.09.

## verdicts (24 cells, n=35/35)
- tL9e +0.4% OV (87.44 (86.65-87.71) -> 87.75 (86.45-88.01)). fused rep3 adds ~0
  over D21b (+0.5): predictable-branch removal ≈ 0 when loads dominate. NO VALUE.
- tL5e -1.3% SEP SLOWER (106.47 (106.02-107.02) -> 105.13 (104.39-105.35)).
  SHIP-BAR KILL (diet-L5-shape class: fused code reshapes L5-path RA).
- mL1e +4.4% SEP faster (lottery reshape again). rest OV.
- verdicts: 2 SEP (1 faster + 1 slower) / 22 OV. base in-band.
- D24 bytes: FULL 12784/0 PASS + units x2 IDENT + smoke x2 1232/0 PASS
  (HOLD/FRESH/d77/knoboff MOOT after Air KILL, not run).

## reads
- D24 REVERTED (tree = D21b 65ad1f37, S7-guard-only diff verified).
- lesson: all-miss predictable branches are ~free; fusion without load-cut ≈ 0.
- lane verdict: HOLD D21b (+0.5 OV, 0 slower, all gates green). +5 needs fusion
  order-proof (Q-r18-tL9-1, memo dark at close) or SIMD stack (banked 1-2%, R19).

## evidence
port/bench/air/r18tL9-D24/ab/ (cmp.txt + GATE.log + build logs + md5s + 10 TSVs).

## consumes
- DROP-r18-tL9-census2 (rep 0.4% motivated fusion) | air1 (D21b +0.5 baseline).
- DROP-r18-memo-pmu2/Q1 (L5-shape class realized: global spills -40, L5-path worse).
