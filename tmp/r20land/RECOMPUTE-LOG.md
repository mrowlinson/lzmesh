# RECOMPUTE-LOG (r20-land: every landed number re-derived)

## matrix (lanes/r20-matrix @05d61f645)
- recompute20.py md5 1c2551f30dc96e631b6b67d048abb142; land rerun rc=0 =>
  RECOMPUTE-IDENTICAL vs recompute-out.txt (modulo ev/ path prefix).
- row-audit 20/20x168 PASS; verdicts line: "23 SEPARATED, 1 OV" (zL0d n=64/70).
- mL9e R20 112.41 (107.47-114.36) vs R19 112.77 (107.85-114.16): median inside;
  rel (112.41-112.77)/112.77 = -0.319% -> -0.3%; gap-share (112.41-112.77)/296.21 = -0.122pp -> -0.1pp.
- tL9e R20 87.97 (85.16-88.34) vs R19 88.00 (86.71-88.28): median inside;
  rel -0.034% -> -0.0%; gap-share (87.97-88.00)/226.86 = -0.013pp -> -0.0pp.
- tL5e R20 106.16 (104.42-106.66) vs R19 106.25 (104.95-106.56): overlap;
  rel -0.085% -> -0.1% UNMOVED. R19 refs from base tmp/matrix-r19/RANKING.md.
- DIV: per-run 9 IDENT / 3 DIV@1151,32707,32796 / X-OK 12 / XB 0, all 10 runs;
  datalines md5: DIV-lines numeric run order -> 5d68b09c9c088da148f5b451aa128c45 == R12-R19.

## PGO (same branch, tmp/matrix-r20/pgo/)
- cmp-pgo.txt: 5 SEP all opt-faster (tL1e +10.7 / tL5e +4.2 / tL9e +4.0 / mL1e +5.2 / mL5e +5.5), 19 OV, 0 slower.
- tL9d base-hi 739.64 == opt-lo 739.64 EXACT-touch OV (+5.9). mL9e 113.53 vs 118.04 overlap 114.35<114.58 tail-touch OV (+4.0).
- PGO-IDENT 12/12 (pgobytes20.txt). build-pgo.log md5 2227c2df8ef13e3d663d71bee4cec3b6 == R19 EXACT.
- oracle-now.bin md5 cc1e7e4b0f76f708e42b7150527c4bfa == pinned.

## tL9 Air (lanes/r20-tL9 @8b3748b19, port/bench/air/r20tL9-stack/)
- ab1/cmp.txt: tL9e 87.83->88.07 = +0.27% -> +0.3% OV; 4 SEP (tL1e +11.0/tL5e +3.7/tL5d +5.1/tL9d +5.4) all faster; 20 OV; 0 slower.
- ab2/cmp.txt: tL9e 87.50->88.25 = +0.86% -> +0.8% OV; 4 SEP (tL1e +11.1/tL5e +4.0/tL5d +5.0/tL9d +5.3); 20 OV; 0 slower.
- pp ab2: rel +0.857% -> +0.9pts; gap-share (88.25-87.50)/226.86 = +0.33pp -> +0.3pp (gaps -61.43% -> -61.10%). NOTE: hunter filed +0.1pp (gap -61.2->-61.1, coarse matrix anchor); land recompute +0.3pp on ab2's own medians. below-bar evidence either way; no verdict impact.

## staged md5s
- T2 enc e494049107a5212ebb155f33c8a77fc4; base enc 3fec8aa3274f901b1372be85936a77a2; dec db4ae6b77fd721301a7c46c4cb677a2c both.
- numstat port/src/lzmesh_enc.c: 66+/0- pure insert.

## -S (NVME spill/*.s, recipe ^ld/^st/^b./^bl recovered to the digit)
- file: enc-tip 76994 / enc-t2 83235 / enc-t2ni 77452 EXACT.
- parse: tip 19230 / t2 22361 / t2ni 19238 EXACT.
- tip 2745/1186/1020/332 frame 928; t2ni 2745/1186/1020/335 frame 928 EXACT.
- bl census: only free-27 -> t2_free-30 changes; all other symbols identical counts.

## PMU (memo q1 tables, n=500)
- split: br 7118040-6354090 = 763950 -> +764K; taken 3857140-3521180 = 335960 -> +336K; miss_ld 268020-254323 = 13697 -> +13.7K.
- hemit br: 6772330-6354090 = 418240 -> +418K. probe miss_ld: 269900-254323 = 15577 -> +15.6K. all EXACT.

## bytes tiers (tL9 JSONs + NVME units)
- full-ni 12784/0, hold-ni 3008/0, fresh-ni 3008/0, smoke-ni 1232/0, d77 57904/0 (fail_cells 0 all).
- units NVME: 1076 PASS + 6 XFAIL, 0 real FAIL (only "0 FAIL" summary lines); cmp pass-base==pass-tree + -s IDENTICAL.

## merged-tree gates (this branch, port_cli built first)
- make unit default: 1076/6/0 rc=0 warn 0. LZMESH_SCALAR=1: 1076/6/0 rc=0 warn 0. selftest OK (sabotage FAILs as expected).
- port/src+include+tests == base (only air_matrix.sh pins + README fold + records differ).
