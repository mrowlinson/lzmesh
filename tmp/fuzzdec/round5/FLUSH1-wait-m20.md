# R5 FLUSH1 — wait-for-M20 + baseline loaded (task 1, IN PROGRESS)

- Time: 2026-09-17 11:09 UTC.
- Merge status: M20 ABSENT. DECISIONS.md md5 f0d34d55, tail = MERGE-M19
  close (enc-u17 M12 fix, M12 CLOSED as roundtrip). No M20 entry.
  Per brief: WAIT, no build yet. Polling DECISIONS tail only (no .c reads).
- R4 baseline (FUZZDEC-R4.md): 107,520 muts + 2,240 valid; TRUNC-1024
  2,698 (port exactly 1024B prefix, oracle full); REV 1,976 (8 carried
  e00 + 1,968 new, 231 full-accept); ZA-mut 417 (strict subset of R3,
  added 0); expansion-5 GONE; valid-DIFF 0; 0 crash/timeout/nondet.
  R4 DUT: port 95aeac3f (M17), oracle pinned 5bd4fef5.
- R5 targets (post-M20 CLI-cap fix): TRUNC-1024 GONE + REV-1024 GONE
  (1,736 plen-1024 subclass) + expansion stays GONE + valid-DIFF stays
  0 + classify remainder (REV full-accept/carried, ZA).
- Harness: decfuzz_r4.py md5 628aef4e confirmed (=R2/R3 byte-identical
  logic). R5 reuses same harness + same pools/seeds (stable sha256
  seeds => mutant bytes reproducible). Will copy to decfuzz_r5.py with
  path constants only (logic untouched), same as R4 did.
- Pools note: R1 pools shardNN.pool.jsonl live in parent fuzzdec/
  (shared in-lane campaign inputs per R4-FLUSH1 precedent; same-seeds
  order requires them; read-only via --pool-dir). No other parent
  reads. No port src reads; portrepo contact = DECISIONS-tail (version)
  + build/run only after M20 lands.
- Lane setup: round5/bin/ created. Writes only round5/. No commits.
- Next: keep polling for M20 DECISIONS entry; on landing, rebuild +
  freeze + smoke + TRUNC/REV preview (FLUSH2).
