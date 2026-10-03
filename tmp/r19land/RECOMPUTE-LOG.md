# tmp/r19land/ — land recompute log (all first-hand, NVME scratch wiped at land)

tool: base-tree port/bench/cmp.py over branch-archived TSVs (NVME waves/r19-land/x/).
- land-cmp-matrix.txt: cmp.py matrix/port matrix/apple => diff vs filed
  tmp/matrix-r19/ev/cmp-matrix.txt: IDENTICAL (23 SEP / 1 OV zL0d n=65/70).
- land-cmp-pgo.txt: cmp.py pgo/gated-pgoab/bbase bnew => diff vs filed
  tmp/matrix-r19/pgo/cmp-pgo.txt: IDENTICAL (5 SEP all opt-faster / 19 OV;
  mL9e +4.0 OV suspect-opt:run9.tsv).
- land-cmp-v1.txt: cmp.py r19mL9v1/ab/ab-mL9/bbase bnew => diff vs filed
  port/bench/air/r19mL9v1/ab/cmp.txt: IDENTICAL (0 faster / 4 SEP-slower /
  20 OV; flagship mL9e -2.6 OV; base in-band +0.6).
- DIV: grep -h DIV bytes/run*.tsv | md5 = 5d68b09c9c088da148f5b451aa128c45
  (30 datalines, == R12-R18); per-run IDENT=9 DIV=3 X-OK=12 XB=0 x10.
- CONFIRM (hand): rel -0.9/+0.1/+0.1; gap-share (R19port-R18tip)/R19apple
  +2.1/+2.9/+2.4; refs: H9 abh9 cmp.txt + R18 RANKING.md + D21b ref
  (md5 cc032ff4, base 87.41 (86.31-87.72), R19 88.00 outside +0.28).
- staged md5s: V1 8784f62ed02fcbf25ee135059a913671 ==
  committed 428da368a tree; E3 2f166885548b714da4d286a8a95e5ead == NVME;
  bases 3fec8aa3 EXACT.
- -S: cc -O2 -S (warn 0 x3); land .s cmp-IDENTICAL to mL9 beds tip.s/v1.s.
  tip parse 14572/2745/1186/2419/332 EXACT (memo asm_census.py).
  E3: file 73859 (-3135) + parse 11048 (-3524/-24%) + ld -596 + st -372 +
  br -421 (excl-bl) + bl -51 (bl-only; 1 blr in region explains -50).
  V1: file 76984 (-10) + parse -3 + prfm +3 + ld -15 (ld[rp]) + st +26
  (st[pr]) + br -2 (b.*) + bl flat + spill +34 + reload +4. file = wc -l.
- PMU: tL9 cells re-agg to digit (+1.96/-0.32/+6.24/+7.41, misses flat);
  mL9 cells corroborated (+2.7/+3.3/+5.9/cyc-5; st +2.2-2.7 vs +2.5);
  memo qformal medians to unit (24/24 tables EXACT).
- bytes: V1 JSONs fail_cells 0 (57904/12784/3008/3008, times match);
  E3 JSONs div 0 (12784/3008/3008/12784knob + smoke 1232/0 x2);
  memo NVME logs PASS (12784/0 x2 + 3008/0 x2, cells match).
- builds/GATE: warn 0/0 x4 pairs; GATE 264 + 12 PASS, 0 fail/void;
  oracle-now md5 == pinned cc1e7e4b0f76f708e42b7150527c4bfa EXACT;
  ev 767 + pgo 47 files EXACT; rows 168/168.
- land-units-selftest.log: merged-tree make unit + selftest rc=0
  (1067 PASS + 6 XFAIL + 0 FAIL, warn 0; sabotage FAILs as expected).
- ack audit: ack-log 433 total; R19 140/140 triples; 7 breaches pre-boot
  R18-stem; post-boot 133/133 sub-15s.
- md5.txt: merged-tree enc/dec pins (== H9 tip).
