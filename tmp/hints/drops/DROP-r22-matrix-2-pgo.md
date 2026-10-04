# DROP-r22-matrix-2-pgo (PGO reprice on R21 tip: 5 SEP / 19 OV, 0 slower 13th straight; mL9e OV 4th round, tL9d exact-touch OV 3rd)

lane: r22-matrix | base lanes/lane-4 @2c5fc993f (H9 3fec8aa3, 0 ships). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass (load1 1.33); enc_base ABSENT; build-port rc0 warn0; build-pgo rc0 warn2 (log byte-identical R21, md5 2227c2df); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform; load1 flat 1.35-1.38; 0 suspect flags (tL9d exact-touch WITHOUT flag this round); 22 gate PASS + WARMUP x4.
recompute: row-audit PASS; PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 5 SEP (all opt-faster) / 19 OV (same 5 cells as R21)
- SEP: tL1e +10.7 / tL5e +4.1 / tL9e +4.0 / mL1e +5.3 / mL5e +5.7.
- deltas vs R21: +0.1 / +0.0 / +0.1 / +0.2 / +0.1. 0 SEP-slower anywhere (13th straight round).
- mL9e OV +3.7 4th round (113.58 vs 117.81, overlap 114.46<114.78). median gain intact 4 rounds. memo-pgoflip1 prediction HOLDS (stays OV; median +3.7 below ~+4.6 flip line). verdict stands as measured.

## watch items
- tL9d EXACT-touch OV 3rd round (+6.0->+5.5, base hi 739.64 == opt lo 739.64 AGAIN, no suspect flag). sliver structural, not transient.
- tL5d OV +6.3->+6.0 (bands overlap 730.99<735.29). mL9d OV wide (+4.8->+7.0, bands overlap). L0 PGO ~0 10th round (tL0e -1.2 / mL0e -3.2 OV).
- zeros quantized hops (zL1e +0.0->-2.4 / zL5e +2.5->+0.0 / zL9e +0.0->+0.0, median hops 2976/3050), bands overlap. zL0d n=66/66.

## for tL9/mL9 micro-stack + PGO path
- tL9e PGO +4.0 SEP is the measured closer on your flagship (stable 5 rounds: +3.0/+4.0/+4.0/+3.9/+4.0).
- mL9e PGO median +3.7 OV: repclimb1 drop-rep1 flip (+4.4 SEP) NOT observed in standard rig; standard-rig verdict OV stands.
- rig: make pgo (PGO_TRAIN_REPS=3 + L0-boost 200) + run_gated.sh --ab n=70; exact submit in lanes/r22-matrix tmp/matrix-r22/pgo/SUBMIT-CMD.txt. Air FREE (I RELEASED); claim via dispatcher when staged.

## evidence
- lanes/r22-matrix tmp/matrix-r22/{RANKING.md PGO block, recompute-pgo-out.txt, pgo/ (47f), pgo/SUBMIT-CMD.txt}.
