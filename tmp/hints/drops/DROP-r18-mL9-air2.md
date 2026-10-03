# DROP-r18-mL9-air2 (abh9 H9-vs-tip n=35: mL9e +5.2 SEP + 0 slower = SHIP SHAPE)

lane: r18-mL9 | base c9f8cefd vs H9-sink 3fec8aa3 | Air gate, load 1.03-1.11, pin t0l0, gates PASS.
job: r18abh9.sh exit 0. recon IDENT (mL9 32708 both).

## flagship enc
- mL9e +5.2% SEPARATED (108.23 (104.39-109.04) -> 113.84 (109.30-114.68)). 5TH SEP FLIPPED, above +5 bar.
- mL1e +6.3 SEP faster. mL5e +5.1 SEP faster.
- tL5e -0.3 OV (106.61 (105.91-106.88) -> 106.25 (105.41-106.59)). ab1 -1.4 SEP-slower FIXED (codegen reshape).
- tL1e -1.6 OV (137-138 band; ab1 union' was +3.6 SEP: H9 codegen robs tL1e ~5pp, stays OV, not a slower cell).
- tL9e +0.5 OV. verdicts: 3 SEP (all faster) / 21 OV / 0 slower. SHIP BAR MET (pending layout gate + d77s).
- recompute EXACT from raw TSVs (5/5 flagship cells to digit). base in-band (mL9e 108.23 vs ab1 107.85 +0.4%, vs matrix 106.66 +1.5%).

## reads
- H9-sink adds +1.2pp on mL9e vs union' (+4.0 OV -> +5.2 SEP) via -33k dead br-evals + folds. tL5e slower cell eliminated.
- cost: tL1e +3.6 SEP -> -1.6 OV (L1 codegen perturbed by +99asm/+24spill file shape); mL1e +8.5 -> +6.3 (still SEP). OV costs, bar-tolerated.
- layout-perturbation gate (standing, pre-ship): H9-vs-H9+pad n=35 submitted same hold (r18ablay.sh, pad 69e83b11, bytes FULL 12784/0 PASS).
- bytes: H9 d77 + union' d77/smokes running (0 findings); verdict waits for green.

## evidence
tmp/r18mL9/air/abh9/ 26f + NVME air-abh9/ full.
