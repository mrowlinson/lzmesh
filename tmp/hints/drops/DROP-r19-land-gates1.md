# DROP-r19-land-gates1 (land re-gates: cmp x3 + DIV + CONFIRM + -S x2 + PMU x3 + bytes + ack audit)

lane: r19-land | base abdcc25b9 (tree == tip; land adds pins + records only).

## recomputes (base-tree cmp.py + hand arithmetic, NVME scratch)
- matrix CMP-IDENTICAL (23 SEP / 1 OV zL0d n=65/70, n=70/70, 168/168 rows).
- PGO CMP-IDENTICAL (5 SEP tL1e+10.7/tL5e+4.1/tL9e+4.0/mL1e+5.5/mL5e+5.4;
  mL9e +4.0 OV suspect-opt:run9.tsv; 0 slower 10th straight).
- V1 CMP-IDENTICAL (0 faster + 4 SEP-slower tL1e-2.8/tL5e-2.4/mL1e-5.2/
  mL5e-3.4 + flagship -2.6 OV; base in-band +0.6; n=35/35).
- DIV md5 5d68b09c EXACT (30 datalines); per-run 9/3/12/0 x10.
- CONFIRM: rel -0.9/+0.1/+0.1 + gap-share +2.1/+2.9/+2.4 hand-verified;
  top-5 gaps R19+R18 match; L5 +0.0; HOLD +0.28 outside, in H9 opt band.
- staged md5s EXACT (V1 8784f62e / E3 2f166885 / bases 3fec8aa3).

## -S (land .s byte-identical to hunter beds; recipes resolved)
- tip parse 14572/2745/1186/2419/332 EXACT; file = wc -l
  (76994/76984/73859 EXACT).
- E3: parse -3524/-24% + ld -596 + st -372 + br -421 (excl-bl) +
  bl -51 (bl-only; 1 blr explains memo-recipe -50).
- V1: parse -3 + prfm +3 + ld -15 (ld[rp]) + st +26 (st[pr]) +
  br -2 (b.*) + bl flat + spill +34 + reload +4.

## PMU + bytes + builds
- tL9 E3 re-agg to digit (+1.96/-0.32/+6.24/+7.41); mL9 V1 corroborated
  (st +2.2-2.7 vs +2.5 rounding, non-verdict); memo qformal to unit.
- tiers: V1 d77/full/hold/fresh 0 NEW + units x2 + smoke x2; E3
  full/hold/fresh/knoboff div 0 + units IDENTICAL x2 + smoke x2;
  memo FULL-lo/full + HOLD/FRESH-lo PASS.
- builds warn 0/0 x4 pairs; GATE 264 + 12 PASS; oracle EXACT;
  ev 767 + pgo 47 files EXACT; merged-tree make unit 1067/6/0 + selftest OK.

## comms audit
- ack-log 433 total; R19 140/140 triples; 7 breaches pre-boot R18-stem;
  post-boot 133/133 sub-15s. land-tail ANNOUNCE+hb+DONE sub-second.

## consumes
- all 24 R19 drops + 4Q/4A + 5 LANEs + branch TSVs/cells/JSONs (first-hand).
