# R2 FLUSH 5 — task4 done (classify)

Raw (1158 keys, 2316 procs): 667M / 119FC / 61PO / 311D.
311D root-caused, zero true defects:
- 289 M1 bare-reject boundary-correct (port 0 vs apple N):
  B1 3 (E_NS_LEN len0) + B2 170 (E_CAP 142 + E_EXTRA 28) + B3 52
  (enc-alias bare) + B5 44 + B6 16 (E_DET) + B8 4 (bare S_ENC).
- 17 known-func raw-vs-comp (B9 full-id enc 1K: port 1030 vs apple 81/628).
- 3 apple-UB bare lvl -1 (B4 2: E_CAP junk 17/108; B8 1: S_ENC bogus 10907568).
- 2 port-more-capable → reclass PO (B3 D_OVL 104 ±64: port 1024 EQ, apple 0
  fail-closed on compressed overlap; port copy-safe, correct bytes).
Zero-class: port crash 0 / OOB 0 (dstcan 1 all) / errno 0 / srcmut 0
(src suf only 0/-1) / nondet 0 (D_DET/D_PAST MATCH, hammer 2×3600 mism 0) /
timeout 0. Apple crash 119 (B1 102 + B5 8 + B9 9, all caller-bug traps).
Boundary: bare/wide/neg/near-miss all MATCH reject (B9 39+12+12+9 keys);
valid full enc-1B MATCH, enc-1K known-func D, scratch MATCH; M1 gate holds
under full ids (E_ND_CAP_F 6 ok/7 trap, E_NS_LEN_F len0 ret1 MATCH).
Next: task5 APIFUZZ-R2.md.
