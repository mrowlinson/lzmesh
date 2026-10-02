# DROP-r15-land-gates1 — R15 land-tip live gates (land-ran, merged tree)

Tree: lanes/r15-land merged (tl1 SHIP c5ed7082 + matrix pins + memo beds +
lzpack tool + dispatch log). Base: R14 land a131f7ce8 (enc 992a8804).
Verdict: 1 SHIP (tl1) + 1 HOLD (mL9 banked d4060747, NOT merged).

## Bytes vs base (prescreen_full.py, e00,e01,e05,e09, jobs 8, first-hand)
- FULL 12784/0 (71.4s) + HOLD 3008/0 (14.2s) + FRESH 3008/0 (14.4s) +
  d77 57904/0 (412.3s). NEW=0 all.
- Builds: base/new/scalar rc=0 warn 0. enc c5ed7082 / dec db4ae6b7.

## Units + smoke (land tip, first-hand)
- units default 1083/1076 rc=0 0FAIL; TRUE-scalar (clean rebuild
  LZMESH_SCALAR=1, 47 scalar cc) 1083/1076 rc=0 0FAIL. canonical BOTH.
- smoke 1232/0 PASS default (47.9s) + 1232/0 PASS scalar (oracle_probe).
- port selftest OK (sabotage FAILs as expected).

## Air carries (ship bytes intact: merged port/src == tl1 blob, md5 EXACT)
- tl1 ab1 n=35: tL1e +7.9 / tL5e +4.3 / tL9e +2.9 SEP, 21 OV, 0 slower.
  Land recompute from raw TSVs: 3/21/0 EXACT (min/max SEP, n 34/31 incl).
- gap-pp vs R15 apple: tL1e -60.3->-57.2 (+3.1) / tL5e -58.4->-56.6 (+1.8) /
  tL9e -64.6->-63.6 (+1.0). base in-band vs matrix tip.
- mL9 HOLD: ab1 flagship +3.2 OV (5/19/0) + ab2 1/23/0, 0 slower x2.
  L1 interaction (+9.7/+6.6 SEP, not-G1 per ab2) banked unshipped.

## Matrix / memo / tool (land-verified first-hand)
- matrix: pins-only 1-line EXPECT_SHA; RANKED 23/1; DIV md5 5d68b09c EXACT;
  MATRIX GATE 264/264; PGO 6/18 0-slower (6th straight); R13-CONFIRM 3/3.
- memo: 0 port/tools diff; Q/A 2/2 (PRELIMs in SLA + FINAL ADD1s).
- lzpack: BUILD.sh warn 0 + selftest PASS (ratios 0.826/0.368/1.000/empty).
