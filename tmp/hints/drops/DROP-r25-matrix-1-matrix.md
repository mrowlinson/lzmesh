# DROP-r25-matrix-1-matrix (fresh R24-ship-tip n=70 RANKED: 23 SEP / 1 OV, SHIP-CONFIRM tL5d, HOLD reconfirm B1P2+mL9e, top-6 enc order identical)

lane: r25-matrix | base lanes/lane-4 @7b4e78291 (R24 land, tL5d pure-PGO SHIP +8.2 zero-src-delta in tip). air_matrix.sh n=70, WARMUP discarded.
gates: SLOT-OK; TREE-PIN-OK (R25 base, enc 3fec8aa3 + dec 0dae2df4); CORPUS-PIN-OK; BUILD-MATRIX-OK rc0 warn0; BUILD-ORACLE-OK; ORACLE-GATE-24/24-PASS (1e627ce5 == R23/R24); local recheck PASS two ways (local run 1e627ce5 + pulled/local == pinned cc1e7e4b); try-0 pass (1.11); rc0 EGATED=0; 264/264 gate PASS; 10/10 runs 168/168 both sides; pin uniform taskpolicy-t0l0; alternating 5+5; void 0; 0 suspect flags.
bytes: IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV md5 5d68b09c == R12-R24 EXACTLY.
recompute: row-audit PASS; MATRIX EXACT-24/24 + MATRIX-UPLIFT EXACT-24/24 (native, no shim).

## zero-delta tip: 24/24 UNMOVED

- tip port vs R24 tip port: ALL 24 cells bands-overlap (rels within -0.2%/+2.3%, all medians inside). tL9d median 818.33 EXACT same; tL5d 825.08 vs 823.73 (+0.2%).
- SHIP-CONFIRM tL5d: PGO-stack arm 897.67 IN gate band (842.89-924.56), rel +0.2% gap-share +0.1pp (see DROP-r25-matrix-2-pgo). CONFIRMED.
- HOLD B1P2: tip stable (+0.2%/+0.1pp UNMOVED); banked stack 877.19 still above tip band (877.19 > 833.33). HOLD stands, code unmerged.

## ranking delta vs R24 (top-6 enc order IDENTICAL; 3 Apple-noise moves + 1 quantized)

- top-6 identical: mL9e -62.3 (#1, +0.0) / tL9e -61.2 (#2, -0.0) / mL5e -59.7 (#3, +0.1) / mL1e -59.3 (#4, +0.1) / tL1e -57.6 (#5, -0.0) / tL5e -57.0 (#6, +0.0).
- verdicts identical: 23 SEP / 1 OV, same OV cell (zL0d floor, n=64/70 both rounds), same 19-Apple/4-port split. zero flips.
- NOISE (disclosed, all Apple-side): text-L0-enc +4.7pp (apple -7.7%, port +1.7% UNMOVED); text-L0-dec +5.4pp (apple -8.9%, port +0.3% UNMOVED); zeros-L9-enc +4.8pp (apple -1.4%, port +0.0%, port-faster convention mirror of R24 -4.8pp); zeros-L5-enc +2.3pp (apple median quantized 5208.33->5008.01, port identical).

## R24-HOLD reconfirm + L5

- mixed L9 enc (mL9 HOLD flagship): R25 112.01 (107.28-113.96) vs R24 tip 111.51 (106.19-113.75). rel +0.4%, gap-share +0.2pp, median inside, bands overlap. RECONFIRM. banked V0-warmed 119.05 (118.14-119.86) still above tip band: HOLD stands. gap -62.3->-62.3 (#1->#1).
- L5-neutrality (load-bearing): tL5e +0.1% / mL5e +0.2% / tL5d +0.2% / mL5d +0.0%, ALL UNMOVED. zero regressions. HELD 7th round.

## evidence

- lanes/r25-matrix tmp/matrix-r25/{RANKING.md, recompute-out.txt, cmp-matrix-drop1.txt (0 flips 23/1), ev/ (pulled matrix-ev minus oracle_probe bin)}.
