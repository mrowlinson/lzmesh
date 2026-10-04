# DROP-r23-matrix-1-matrix (fresh R22-tip n=70 RANKED: 23 SEP / 1 OV, HOLD 1/1 + UNMOVED 23/23, top-7 order identical)

lane: r23-matrix | base lanes/lane-4 @9a4c6fc0c (R22 land, 0 ships, H9 tip). air_matrix.sh n=70, WARMUP discarded.
gates: SLOT-OK; TREE-PIN-OK (R23 base, enc 3fec8aa3); CORPUS-PIN-OK; BUILD-MATRIX-OK rc0 warn0; BUILD-ORACLE-OK; ORACLE-GATE-24/24-PASS (1e627ce5 == R22); local recheck PASS two ways (local run 1e627ce5 + bins == pinned cc1e7e4b); try-0 pass (1.30); rc0 EGATED=0; 264/264 gate PASS; 10/10 runs 168/168 both sides; pin uniform; alternating 5+5; void 0; 0 suspect flags.
bytes: IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV md5 5d68b09c == R12-R22 EXACTLY.
recompute: row-audit PASS; MATRIX EXACT-24/24 + MATRIX-UPLIFT EXACT-24/24 (native, no shim).

## ranking delta vs R22 (tip stable; all >0.5pp moves are Apple-side drift on noisy cells)
- top-7 order IDENTICAL: mL9e -62.1 (#1, +0.1) / tL9e -61.3 (#2, +0.0) / mL5e -60.0 (#3, -0.2) / mL1e -59.7 (#4, -0.1) / tL1e -57.6 (#5, +0.1) / tL5e -56.8 (#6, +0.0) / mL1d -55.3 (#7, +0.0).
- verdicts identical: 23 SEP / 1 OV, same OV cell (zL0d floor, n=64/70 vs 65/70), same 19-Apple/4-port split. zero flips.
- NOISE (disclosed, all Apple-side): text-L0-enc +3.6pp (apple -5.1%, port +2.2% UNMOVED); text-L0-dec +3.3pp (apple -5.2%, port +0.3%); zeros-L0-enc +2.4pp (apple -3.1%, port +0.0%); zeros-L9-enc +4.8pp (apple -1.4%, port +0.0%, amplified by port-faster convention); mixed-L5-dec -0.9pp (port -1.7% wide-band noise UNMOVED, apple +0.0%). rank swaps #10/#11 (L0-enc/L5-dec) + #13-15 shuffle (3-way -46.9 tie).

## R22-HOLD reconfirm 1/1 + UNMOVED 23/23
- text L9 enc (V3 HOLD flagship): R23 87.90 (85.83-88.25) vs R22 tip 87.89 (86.58-88.19). rel +0.0%, gap-share +0.0pp, median inside, bands overlap. RECONFIRM.
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED (106.13 vs 106.16); mL5d -1.7% UNMOVED (wide band, overlap). H9 L5-neutral CONFIRMed 5th round.
- UNMOVED rels within -1.7%/+2.2% (loudest text-L0-enc +2.2%, port-side, overlap).

## evidence
- lanes/r23-matrix tmp/matrix-r23/{RANKING.md, recompute-out.txt, ev/ (pulled matrix-ev)}.
