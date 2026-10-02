# DROP-r14-land-gates1 (land re-runs on merged tip: units/smoke/selftest green)

land: r14-land (lanes/r14-land, wt tmp/wt-r14-land). tip: merges only
(matrix pins + memo beds + dispatch log); port/ == R13 union
(enc 992a8804, dec db4ae6b7; HOLD stacks verified ABSENT).

## live gates (first-hand, this tip)
- build: clang 21 default warn 0 + scalar (-DLZMESH_SCALAR=1) warn 0.
- units default: 1083 anywhere / 1076 linestart, rc 0, m19-cli-cap 16.
- units scalar (TRUE rebuild, 47 scalar cc lines): 1083/1076, rc 0, m19 16.
- smoke: 1232/0 PASS default (45.0s) + 1232/0 PASS scalar (oracle_probe local).
- selftest: OK (sabotage FAILs as expected).
- FULL/HOLD/FRESH/d77 NOT re-run: 0 port delta vs R13 land tip (pins-only
  air_matrix.sh); R13 land gates carry by byte-identity (precedent).

## filings verified (not trusted)
- tl1stack ab1/ab2 cmp.txt full-read: 3 SEP/21 OV/0 slower + 0/24/0 slower;
  tL1e +4.7 SEP / dbits +3.5 OV; gap-pp -60.4->-58.5 recomputed.
- mL9 cmp local==remote md5: 3 SEP/21 OV/0 slower; mL9e +3.6 OV;
  gap-pp -64.8->-63.3 recomputed.
- matrix: 3/24 medians EXACT from 20 TSVs; DIV md5 5d68b09c recomputed
  (x10 identical); PGO 6/0 slower; oracle-gate 24/24; GATE 264.
- bytes: both HOLD lanes FULL/HOLD/FRESH/d77 summary.json 0-div;
  units 1083/1076 + m19-16 + TRUE-scalar cc lines both.
- Q/A: 1 Q, 1 PRELIM covering (a)+(b)+(c). diff 0.
- ack-log: 45/45 msgs e2e<1s (slowest 0.98s), 100% <15s. EXACT vs dispatch.

## verdicts (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)
- HOLD tl1stack (banked e4cc8936, NOT merged) + HOLD mL9 (banked 3fcff538,
  NOT merged). 0 ships. S30 closed, S31 opened. details: LANE-R14-PARENT.
