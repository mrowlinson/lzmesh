# R4 FLUSH1 — baseline loaded + lane setup (task 1)

- Time: 2026-09-17 ~06:52 UTC.
- R3 baseline: 107,520 muts + 2,240 valid; (DIFF,VALID) 0;
  (DIFF,MUT) 5 = expansion-5 byte-identical; ZA 131 valid + 1475 mut
  (sets identical R2->R3); REV 16 (set identical); 0 crash/timeout/nondet.
  R3 DUT: port e27a08c4 (MERGE-M15), oracle pinned 5bd4fef5.
- Merge status: MERGE-M17 LANDED (dec-u6k EXP cap/underflow guards +
  REV-C21 loop-top FAIL + port_cli cap=min(walk,env); P0 proof
  1,526,727,168B repro + 1536B clamp cmp-clean). MERGE-M18 IN PROGRESS
  flush-1 (enc-u16 M12 multi-block, enc-side; decode-neutral by
  description — version noted at freeze, binaries frozen).
- Lane setup: round4/ created; decfuzz_r4.py md5 628aef4e = R2/R3
  harness byte-identical (stable sha256 seeds => same mutant bytes).
  aggregate/mk_repros/redrive copied, path constants to be adapted
  (logic untouched).
- Wall note: R1 pools shardNN.pool.jsonl live in parent fuzzdec/
  (shared in-lane campaign inputs, same lane + "same seeds" order
  requires them; read-only via --pool-dir). No port src reads;
  portrepo reads = BUILD/Makefile/CHANGELOG/DECISIONS-tail (version)
  + build/run only. Writes only round4/. No commits.
- Next: rebuild + freeze + smoke + expansion-5/REV-16 preview (FLUSH2).
