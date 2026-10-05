# DROP-r26-mL9-pre1 (B-pre P3 GATED: pins + local gates PASS; tiers in flight; ready to burn)

lane: r26-mL9 | local box, ZERO Air bytes. pre-data (PRE-REG v1 witnessed 643a6ac4).

## pins

- P3: port/bench/air/r26mL9/enc-p3.c 4c1e2ec39458178536b7ae1ea574e050
  (V0 + minsize@9327 ONLY, mk_p3.py; 1-line diff verified).
- script: port/bench/air/r26mL9/r26ab-pertpre.sh aa880a94881039ca6e788bcf3682e346
  (syntax-OK, schema-smoke rc0: PINS-OK + builds + PERT-IDENT 12/12 + ab rc0).
- V0 07700a112e4aa098e55ee903fa71c373 / dec 0dae2df417bd56d06dc30f94fa0ebd31 /
  droprep1 255ef543a4b4e99d1f06818b36291736 / bench-knob 553c853dab2dc5d7b6f144449a598d5b
  (== R25 burn pin EXACT).

## local gates (all PASS)

- IDENT 12/12 (V0-vs-P3 noPGO) + PGO-IDENT 12/12 (V0-vs-P3PGO) + warn0 x4 +
  PGO rc0 x2 (T0 recipe local trains e9d37ba7/f01f00f4).
- units x4 1076/6/6/0/0 rc0 (noPGO default+scalar + PGO default+scalar;
  0-cc 51 scalar; port_cli-first; m19-skip footgun caught+fixed).
- smoke x2 1232/0 PASS vs Apple oracle (default 145s + scalar).
- -S (PGO): acc_flush 61->35 (-26, minsize works); r2_emit_write UNTOUCHED;
  44 flipped = flush + OUTLINED-renumber churn (d=0, call-site numbers).
  shape-leverage LOW (ADD1-concordant); prescreen decides.
- knob: R24-WARM applied verbatim + x4 PASS (rc0, 24 rows, stderr empty,
  struct eeeccd49 x4).

## tiers (IN FLIGHT, disclosed per sec5; required before any gate)

- hold/fresh/full/d77(6-shard merge) x2 modes RUNNING bg (NVME waves/r26-mL9/tiers/).
- B-pre flies on IDENT+units+smoke+-S (allowed). gate needs FULL tiers PASS.

## consumes

- PRE-REG v1 + ANSWER-r25-mL9-1-ADD1 (P3 spec) + R25 pert1/pert2 (script shape).
