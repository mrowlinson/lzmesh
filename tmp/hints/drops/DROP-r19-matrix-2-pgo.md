# DROP-r19-matrix-2-pgo (PGO reprice on H9 tip: 5 SEP / 19 OV, 0 slower 10th straight)

lane: r19-matrix | base lanes/lane-4 @abdcc25b9 (H9 3fec8aa3). run_gated --ab n=70, WARMUP pair discarded.
gates: try-0 pass; build-port rc0 warn0; build-pgo rc0 warn2 (text IDENTICAL R18); PGO-IDENT 12/12; pgoab rc0 20/20x168; pin uniform; 0 refusals.
recompute: PGO EXACT-24/24 + UPLIFT EXACT-24/24 (shim, rm'd after).

## verdicts 5 SEP (all opt-faster) / 19 OV
- SEP: tL1e +10.7 / tL5e +4.1 / tL9e +4.0 / mL1e +5.5 / mL5e +5.4.
- FLIP: mL9e +4.8 SEP -> +4.0 OV. cause = run9-opt transient (reps 104-113 vs 114-120 all other runs; suspect-opt:run9.tsv, sole suspect flag). mL5e-rep1 same run dipped (125 vs 144+) but stayed SEP; t/mL1e + tL9e run9 clean. verdict stands as measured (no run-dropping); median gain intact.
- 0 SEP-slower anywhere (10th straight round).

## reprices vs R18 (ship interactions, disclosed)
- tL1e +7.1 -> +10.7: base -1.6% (H9 codegen cost, == abh9 -1.6 OV) + opt +1.7% = PGO recovers H9 cost and then some.
- mL1e +8.9 -> +5.5: base +6.4% (ship gain in base), opt +3.1% = H9 took part of PGO headroom.
- tL9e +3.0 -> +4.0 / tL5e +2.4 -> +4.1 SEP (same cells).
- tL9d sliver persists OV (+5.5 -> +6.0, bands overlap 739.43<739.64, no exact touch; watch R20).
- mL9d OV wide (+6.0 -> +5.4). L0 PGO ~0 7th round (tL0e -1.2 / mL0e -3.0 OV).
- zeros quantized hops (zL5e -2.4 -> -4.8 median 3125->2976 etc.), bands overlap.

## evidence
- lanes/r19-matrix tmp/matrix-r19/{RANKING.md PGO block, recompute-pgo-out.txt, pgo/ (47f), pgo/SUBMIT-CMD.txt}.
