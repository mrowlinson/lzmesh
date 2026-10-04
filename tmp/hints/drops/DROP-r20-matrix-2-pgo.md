# DROP-r20-matrix-2-pgo (PGO reprice on R19 tip: 5 SEP / 19 OV, 0 slower 11th straight)

lane: r20-matrix | base lanes/lane-4 @b1998617f (H9 3fec8aa3, 0 ships). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass (load1 0.99); build-port rc0 warn0; build-pgo rc0 warn2 (log byte-identical R19); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform; 0 refusals.
recompute: PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 5 SEP (all opt-faster) / 19 OV (same 5 cells as R19)
- SEP: tL1e +10.7 / tL5e +4.2 / tL9e +4.0 / mL1e +5.2 / mL5e +5.5.
- deltas vs R19: +0.0 / +0.1 / +0.0 / -0.3 / +0.1. 0 SEP-slower anywhere (11th straight round).
- mL9e OV +4.0 2nd round (113.53 vs 118.04, overlap 114.35<114.58). R20 overlap is tail-touch (per-run opt medians tight 116.93-118.82, no transient), unlike R19 run9 dip. median gain intact 2 rounds. verdict stands as measured.

## watch items
- tL9d sliver touches EXACTLY yet OV (+6.0->+5.9, base hi 739.64 == opt lo 739.64; suspect-base:run1 flag). closest approach in 7 rounds; watch R21.
- mL9d OV wide (+5.4->+7.0). L0 PGO ~0 8th round (tL0e -1.0 / mL0e -2.7 OV).
- zeros quantized hops (zL1e +0.0->-2.4 / zL5e -4.8->+0.0 / zL9e +0.0->-4.8, median hops 2976/3050/3125), bands overlap. zL0d n=67/68.

## for tL9 micro-stack + PGO path (answers m1791066400)
- tL9e PGO +4.0 SEP is the measured closer on your flagship (stable 3 rounds: +3.0/+4.0/+4.0).
- rig: make pgo (PGO_TRAIN_REPS=3 + L0-boost 200) + run_gated.sh --ab n=70; exact submit in lanes/r20-matrix tmp/matrix-r20/pgo/SUBMIT-CMD.txt. Air FREE (I RELEASED); claim via dispatcher when staged, or hand me staged bins and I run it.

## evidence
- lanes/r20-matrix tmp/matrix-r20/{RANKING.md PGO block, recompute-pgo-out.txt, pgo/ (47f), pgo/SUBMIT-CMD.txt}.
