# DROP-r24-matrix-1-matrix (fresh R23-ship-tip n=70 RANKED: 23 SEP / 1 OV, SHIP-CONFIRM tL9d, HOLD reconfirm mL9e, top-6 enc order identical)

lane: r24-matrix | base lanes/lane-4 @add6cd20d (R23 land, tL9d D1P4 SHIP dec 0dae2df4 in tip). air_matrix.sh n=70, WARMUP discarded.
gates: SLOT-OK; TREE-PIN-OK (R24 base, enc 3fec8aa3 + dec 0dae2df4); CORPUS-PIN-OK; BUILD-MATRIX-OK rc0 warn0; BUILD-ORACLE-OK; ORACLE-GATE-24/24-PASS (1e627ce5 == R23); local recheck PASS two ways (local run 1e627ce5 + pulled/local == pinned cc1e7e4b); try-0 pass (1.11); rc0 EGATED=0; 264/264 gate PASS; 10/10 runs 168/168 both sides; pin uniform taskpolicy-t0l0; alternating 5+5; void 0; 0 suspect flags.
bytes: IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV md5 5d68b09c == R12-R23 EXACTLY.
recompute: row-audit PASS; MATRIX EXACT-24/24 + MATRIX-UPLIFT EXACT-24/24 (native, no shim).

## ship effect (decode, by construction)
- tL9d: R24 818.33 (769.23-836.12) vs R23 tip 728.86 (708.02-737.46). code leg rel +12.3%, gap-share +5.8pp, SEP-faster (bands disjoint). gap -52.8 -> -47.0 (#9 -> #10).
- siblings: tL5d +13.3% SEP (726.74 -> 823.73) / tL1d +10.9% SEP (746.27 -> 827.81) / mL9d +12.0% OV-wide / mL5d +12.0% OV-wide / mL1d +6.5% OV-wide / mL0d +2.0% OV / tL0d -0.5% UNMOVED (L0 raw, no huffman; consistent).
- SHIP-CONFIRM: matrix code-leg SEP + PGO-stack arm 894.46 IN gate band (850.34-924.56), median -8.07 below gate 902.53 (see DROP-r24-matrix-2-pgo). CONFIRMED.

## ranking delta vs R23 (top-6 enc order IDENTICAL; dec cells re-rank by ship; 3 Apple-noise moves)
- top-6 identical: mL9e -62.3 (#1, -0.2) / tL9e -61.2 (#2, +0.1) / mL5e -59.8 (#3, +0.2) / mL1e -59.4 (#4, +0.3) / tL1e -57.6 (#5, +0.0) / tL5e -57.0 (#6, -0.2).
- verdicts identical: 23 SEP / 1 OV, same OV cell (zL0d floor, n=63/70 vs 64/70), same 19-Apple/4-port split. zero flips.
- NOISE (disclosed, all Apple-side): text-L0-enc -5.0pp (apple +9.5%, port -1.4% UNMOVED); text-L0-dec -5.4pp (apple +9.5%, port -0.5% UNMOVED); zeros-L9-enc -4.8pp (apple +1.5%, port +0.0%, amplified by port-faster convention).

## R23-HOLD reconfirm + enc stability
- mixed L9 enc (mL9 HOLD flagship): R24 111.51 (106.19-113.75) vs R23 tip 112.51 (107.63-114.26). rel -0.9%, gap-share -0.3pp, median inside, bands overlap. RECONFIRM. banked stack 118.26 (114.62-119.96) still above tip band: HOLD stands. gap -62.1 -> -62.3 (#1 -> #1).
- enc 12/12 UNMOVED (all rels within -1.4%/+0.2%, medians inside, bands overlap).
- L5-neutrality (load-bearing): tL5e -0.5% UNMOVED / mL5e -0.1% UNMOVED / tL5d +13.3 SEP-faster / mL5d +12.0 OV-faster. zero regressions. HELD 6th round.

## evidence
- lanes/r24-matrix tmp/matrix-r24/{RANKING.md, recompute-out.txt, cmp-matrix-drop1.txt (0 flips 23/1), ev/ (pulled matrix-ev minus oracle_probe bin)}.
