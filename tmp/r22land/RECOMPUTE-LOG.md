# RECOMPUTE-LOG (r22-land; every number below re-derived first-hand)

## matrix (lanes/r22-matrix @8429d258d)
- recompute22.py (md5 1c2551f3) re-run on tmp/matrix-r22/ev -> recompute-land.txt
  BYTE-IDENTICAL to filed recompute-out.txt (cmp clean, rc 0).
- MATRIX EXACT-24/24 + MATRIX-UPLIFT EXACT-24/24 via hunter checkers
  (tmp/r22scratch/r22_cmp_check.py + r22_uplift_exact.py, unmodified).
- PGO: shim rebuilt (NVME, bbase->port + bnew->apple symlinks), re-run ->
  recompute-pgo-land.txt IDENTICAL body to filed (modulo shim path prefix).
  PGO EXACT-24/24 + PGO-UPLIFT EXACT-24/24.
- 5 SEP same cells (tL1e +10.7 / tL5e +4.1 / tL9e +4.0 / mL1e +5.3 / mL5e +5.7),
  0 x "opt slower" (13th straight 0-slower), 0 suspect flags.
- mL9e OV +3.7 (113.58 vs 117.81, 114.46<114.78) 4th round; tL9d exact-touch
  (739.64==739.64) 3rd round; tL5d OV (730.99<735.29). All read from cmp-pgo.txt.
- DIV datalines md5 5d68b09c (DIV-lines.txt); IDENT=9 DIV=3 X-OK=12 all 10 runs;
  XB(non-X-OK)=0. oracle-now.bin cc1e7e4b; build-pgo.log 2227c2df.
- top-7 order identical; deltas -0.2/+0.0/+0.2/+0.0/-0.1/+0.1/+0.2 vs R21 table.
- text-L0-enc -1.3pp = apple 976.29->994.88 drift; #10/#11 swap confirmed.
- RECONFIRM: rel (87.89-87.92)/87.92 = -0.034%; gap-share
  (87.89-87.92)/227.07 = -0.013pp; median inside; bands overlap.
- UNMOVED 23/23 via unmoved_check.py (this dir): all bands overlap,
  rel range -0.8%/+1.8%.
- gates 264 PASS; row-audit 20/20x168 (in recompute output); PGO-IDENT 12/12.

## tL9 (lanes/r22-tL9 @f468e4249; vehicle 07700a11 BANKED, src NOT merged)
- cmp.txt 24/24 internally consistent (uplift from medians + disjointness rule).
  tL9e 87.87 (87.38-88.14) -> 91.89 (91.18-92.18) +4.6% SEP; medians re-derived
  from raw TSVs to the digit (n=6/6). 7 SEP all opt-faster, 17 OV, 0 slower.
- NOTE: band gap recomputes 91.18-88.14 = 3.04, not hunter-filed 1.04
  (descriptive slip; SEP-solid either way, verdict unaffected).
- pp: rel +4.6pts + gap-share +1.8pp; gap -61.3->-59.5 vs apple 227.07 (R22).
- bytes: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 + smoke
  1232/0 summaries read (branch port/results/r22tL9-*).
- units x2 LAND-RERUN on vehicle tree (port_cli built first, rc0 warn0):
  1076 PASS / xpass 6 / 0 FAIL default + scalar (tL9-unit-*.log, this dir).
- smoke x2 LAND-RERUN (oracle rebuilt from tmp/p24memo/oracle_probe.c,
  --out NVME, tree untouched): 1232/0 + 1232/0 PASS default + scalar.
- -S: file 76994->77077 (+83); fn 275==275 (col-0 `_` labels, SET identical);
  bl-calls 1022->1023 (+1). Census recipe derived + verified by land.
- PGO-IDENT 12/12 (Air pgoident.txt); staged enc-base 3fec8aa3 == base src;
  enc-stack 07700a11 == live src. L5: tL5e +5.7 SEP, 0 slower. HELD.
- verdict: HOLD (prescreen +4.6 SEP decisive below bar 5; no gate n=35).

## mL9 (lanes/r22-mL9 @761b21270; live src == base 3fec8aa3)
- stack cmp 24/24 consistent: mL9e 112.01->112.06 +0.0% OV; 5 SEP faster,
  0 slower. pp +0.0pts/+0.0pp vs apple 296.91.
- D1 cmp 24/24 consistent: mL9e +0.4 / tL9e +0.6 / mL5e +0.6 OV, 0 slower.
  pp +0.4/+0.2, +0.6/+0.2, +0.6/+0.2 (anchors 296.91/227.07/349.16).
- flagship medians x4 re-derived from raw TSVs to the digit (n=6).
- IDENTs 12/12 x4 (m23/pgo/vd/new); T2D live (t2stat hits=56).
- staged enc-new be2b624b; t2d 9ebda3c6; enc-base == live src == 3fec8aa3.
- bytes: 6 summaries PASS (FULL 12784/0, HOLD/FRESH 3008/0, d77 57904/0,
  smoke + smoke-scalar 1232/0).
- units x2 from filed NVME logs: 1076/6/0 + 1076/6/0 (read first-hand).
- -S: file 76994->76990 (-4); u37_parse/u37_build census IDENTICAL both pairs
  (PGO + non-PGO): only delta = M3 call itself (mov+calloc -> malloc);
  M2 = put_huff n==0 block delete + mechanical label renumbers. Layout-pure.
- L5: mL5e +0.6 OV D1. HELD. verdict: HOLD (stack +0.0, M23 +0.4 banked).
- drop-rep1 flip numbers (+4.4 R21 / +3.8 R22) NOT re-run by land: hunter-filed
  procedure claim, explicitly ruling-contingent (memo+matrix: prospective only,
  retroactive opposed). Not part of any verdict landed here.

## memo (lanes/r22-memo @39d3179fc)
- port/ + tools/ zero-diff vs base (verified). 3 drops + 3Q + 3A read
  first-hand. Q/A 3/3 FORMAL, diff 0. L5-neutrality vacuous (no code).

## dispatch (lanes/r22-dispatch @69096ab5a)
- R22 window 160 rows = 144 msg + 13 drop + 3 Q; msg triples 144/144
  (drops/Q informational per protocol). Latency bins [151,3,0,0,6] + 8 races;
  6 misses all pre-boot (4 announces 21-97s + memo dup 36s + mblk1 127s).
  Live ack<15s 154/154. 0 CLAIM/air-slot files remain. See ack-audit.txt.

## merged tree (this branch)
- port/src + include + tests == base (enc 3fec8aa3 / dec db4ae6b7).
  Only port/ deltas: air_matrix.sh EXPECT_SHA pin + r22mL9/r22tL9 records.
- units x2 LAND-RERUN: 1076/6/0 + 1076/6/0 rc0 warn0; PASS/FAIL streams
  IDENTICAL to vehicle-tree logs (land-unit-*.log, this dir).
- NEVER make clean post-merge (R21 footgun noted; not repeated).
