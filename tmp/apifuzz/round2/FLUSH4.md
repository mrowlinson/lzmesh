# R2 FLUSH 4 — task3 done (all runs), task4 classifying

Raw counts (R2 vs R1):
- B1 189: 80M/102FC/4PO/3D (R1: 83/102/4/0) — 3 new D = E_NS_LEN len0 bare (apple 1B ff, port reject-0).
- B2 480: 310M/170D (R1: 414M/66D) — all new D port=0 bare-reject vs apple N. Encode side vacuous-bare.
- B3 70: 16M/54D (R1: 48M/22D) — incl 2× port=1024 apple=0 decode-overlap (NEW, needs triage).
- B4 111: 109M/2D (R1: 102M/9D) — decode garbage/flip/trunc now MATCH (u6b+u6h parity); only lvl-1 apple-UB left.
- B5 78: 26M/8FC/44D (R1: 25M/0/53D-ish: 45 known-func + 8 apple-UB-crash) — crash keys now FAIL-CLOSED via reject.
- B6 82: 9M/57PO/16D (R1: 15/57/10) — E_DET bare all D; decode-det improved.
- B7 2: 2M (same).
- B8 14: 9M/5D (R1: 13M/1D) — 4 bare S_ENC now D (port 0 vs apple table).
- B9 132 NEW: 106M/9FC/17D (all D = full-id raw-vs-comp sizes).
Total R2: 1158 keys.
Next: triage B3 port=1024/apple=0 pair + B9 key classes + zero-class sweep.
