# R2 FLUSH1 — round1 inputs absorbed
- Report: FUZZDEC.md FAIL, 107520 mutants + 2240 valid, 0 crash/timeout/DIFF/reverse-asym.
- Single class DEC_ZERO_ASYM: 1179 DEC_VALID (52.6% valid refused) + 11500 DEC_MUT (oracle-ok/port-refused).
- DUT R1: bin/port_cli.frozen sha f1169ae2... (pre-fix, RAW-only).
- Coverage to replicate: seeds 0-15, 35 sizes 0..65536, 6 patterns, sels e00/e01/e05/e09, 18 mut ops, muts=48, layers=1.
- Pool files shardNN.pool.jsonl (2240 rows, oracle bytes) reused via --pool-load equivalent (own harness, no fuzzharness reads).
- CLI contract: `<cli> dec <selhex>` + DECODE_SIZE=raw_len+1024; exit 0 ok / 10 refused / else CRASH.
- Op histogram (DEC_MUT findings): append_garbage 3537, dup_concat 3537, bit1 1472, byte1 1206, swap2 776, bit3 570, byte4 359, splice_ins 43.
- Repros R1/R2/R3 must flip to port-ok in R2 (closure check).
