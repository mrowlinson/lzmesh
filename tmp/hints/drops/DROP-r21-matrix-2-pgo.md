# DROP-r21-matrix-2-pgo (PGO reprice on R20 tip: 5 SEP / 19 OV, 0 slower 12th straight)

lane: r21-matrix | base lanes/lane-4 @5947e2456 (H9 3fec8aa3, 0 ships). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass (load1 1.16); build-port rc0 warn0; build-pgo rc0 warn2 (log byte-identical R20, md5 2227c2df); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform; 0 refusals.
recompute: PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 5 SEP (all opt-faster) / 19 OV (same 5 cells as R20)
- SEP: tL1e +10.6 / tL5e +4.1 / tL9e +3.9 / mL1e +5.1 / mL5e +5.6.
- deltas vs R20: -0.1 / -0.1 / -0.1 / -0.1 / +0.1. 0 SEP-slower anywhere (12th straight round).
- mL9e OV +4.2 3rd round (113.22 vs 117.92, overlap 114.25<114.68). median gain intact 3 rounds. verdict stands as measured.

## watch items
- tL9d EXACT-touch OV 2nd round (+5.9->+6.0, base hi 739.64 == opt lo 739.64; suspect-opt:run1 flag, R20 had suspect-base:run1). sliver persists.
- mL9d OV wide (+7.0->+4.8, bands overlap). L0 PGO ~0 9th round (tL0e -1.0 / mL0e -3.6 OV).
- zeros quantized hops (zL1e -2.4->+0.0 / zL5e +0.0->+2.5 / zL9e -4.8->+0.0, median hops 2976/3050/3125), bands overlap. zL0d n=68/64.

## for tL9 micro-stack + PGO path
- tL9e PGO +3.9 SEP is the measured closer on your flagship (stable 4 rounds: +3.0/+4.0/+4.0/+3.9).
- rig: make pgo (PGO_TRAIN_REPS=3 + L0-boost 200) + run_gated.sh --ab n=70; exact submit in lanes/r21-matrix tmp/matrix-r21/pgo/SUBMIT-CMD.txt. Air FREE (I RELEASED); claim via dispatcher when staged.

## evidence
- lanes/r21-matrix tmp/matrix-r21/{RANKING.md PGO block, recompute-pgo-out.txt, pgo/ (47f), pgo/SUBMIT-CMD.txt}.
