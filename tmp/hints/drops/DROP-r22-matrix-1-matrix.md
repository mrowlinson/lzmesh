# DROP-r22-matrix-1-matrix (fresh R21-tip n=70 RANKED: 23 SEP / 1 OV, HOLD 1/1 + UNMOVED 23/23, top-7 order identical)

lane: r22-matrix | base lanes/lane-4 @2c5fc993f (R21 land, 0 ships, H9 3fec8aa3). air_matrix.sh n=70, WARMUP discarded.
gates: SLOT-OK; TREE-PIN-OK (R22 base, enc 3fec8aa3); CORPUS-PIN-OK; BUILD-MATRIX-OK rc0 warn0; BUILD-ORACLE-OK; ORACLE-GATE-24/24-PASS (1e627ce5 == R21); local recheck PASS two ways (cc1e7e4b); try-0 pass (1.31); rc0 EGATED=0; 264/264 gate PASS; 10/10 runs 168/168 both sides; pin uniform; alternating 5+5; void 0; 0 suspect flags.
bytes: IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV md5 5d68b09c == R12-R21 EXACTLY.
recompute: row-audit PASS; MATRIX EXACT-24/24 + MATRIX-UPLIFT EXACT-24/24 (native, no shim).

## ranking delta vs R21 (most stable round on record: all cells within +/-0.2pp except L0 noise)
- top-7 order IDENTICAL: mL9e -62.2 (#1, -0.2) / tL9e -61.3 (#2, +0.0) / mL5e -59.8 (#3, +0.2) / mL1e -59.6 (#4, +0.0) / tL1e -57.7 (#5, -0.1) / tL5e -56.8 (#6, +0.1) / mL1d -55.3 (#7, +0.2).
- verdicts identical: 23 SEP / 1 OV, same OV cell (zL0d floor, n=65/70 vs 68/70), same 19-Apple/4-port split. zero flips.
- NOISE (disclosed): text-L0-enc -1.3pp = apple drift (976.29->994.88, port -0.8% UNMOVED); one rank swap #10/#11 (L0-enc/L5-dec). everything else +/-0.2pp.

## R21-HOLD reconfirm 1/1 + UNMOVED 23/23
- text L9 enc (V3 HOLD flagship): R22 87.89 (86.58-88.19) vs R21 tip 87.92 (86.75-88.25). rel -0.0%, gap-share -0.0pp, median inside, bands overlap. RECONFIRM.
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED (106.16 vs 106.22); mL5d +0.0% UNMOVED; PGO tL5e SEP +4.1 (no PGO regression). H9 L5-neutral CONFIRMed 4th round.
- UNMOVED rels within -0.8%/+1.8% (loudest text-L0-dec +1.8%, wide-band noise, overlap).

## evidence
- lanes/r22-matrix tmp/matrix-r22/{RANKING.md, recompute-out.txt, ev/ (767f)}.
