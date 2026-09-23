# R6 FLUSH1 — R5 baseline loaded + M21 confirmed (task 1 DONE)

- Time: 2026-09-17 ~07:50 UTC.
- M21 PRESENT per brief + tree: DECISIONS.md md5 a3bfb1db
  (was bf74e288 at R5), tail = MERGE-M21 close (u6p wrap-split
  dec merge: decode_len wrapped+saturate, lit_run FAIL on wrap,
  match_len saturate; enc u18 wholesale; make all/unit/smoke
  green 474 PASS). Src mtimes: dec 07:46:20 (M21) / enc
  07:30:09 / cli 07:11:17 (M20). No IN PROGRESS racers in tail.
  Per brief: BUILD NOW.
- R5 baseline (FUZZDEC-R5.md): 107,520 muts + 2,240 valid
  (109,760 pairs, ~239k child execs); TRUNC-1024 GONE (2,698->0);
  REV 1,976->8 carried e00 (plen==raw, non-cap); ZA-mut 417
  (set-identical R4->R5: e00 288/e01 50/e05 44/e09 35; byte1
  108/bit3 97/bit1 88/byte4 83/swap2 41); expansion GONE;
  valid-DIFF 0; 0 crash/timeout/nondet. R5 DUT: port d0295464
  (M20), oracle pinned 5bd4fef5.
- R5 REV-8 keys (all e00 swap2/byte1/bit3, mutlen 51-75):
  s00/s01-n100 m13, s01/s02-n65 m31, s02/s04-n63 m31,
  s03/s07-n100 m39, s03/s07-n128 m13, s04/s09-n64 m31,
  s05/s11-n256 m38, s07/s15-n64 m38.
- R6 targets (post-M21 u6p wrap-split): e00 REV-8 CLOSE +
  ZA-417 CLOSE-or-classify + TRUNC stays GONE + expansion stays
  GONE + valid-DIFF stays 0 + classify remainder (R5->R6 delta).
- Tree pins pre-rebuild: port_cli 27f9ed01 (new vs R5 d0295464,
  expected — M21 dec change); oracle_probe 5bd4fef5 = R5 frozen
  pin (oracle constant R2->R6 by construction).
- Harness: decfuzz_r5.py logic byte-reused as decfuzz_r6.py (path
  consts only), same R1 pools/seeds (stable sha256 => mutant
  bytes reproducible), muts=48, workers=8.
- Pools note: R1 pools shardNN.pool.jsonl live in parent fuzzdec/
  (shared in-lane campaign inputs per R4/R5-FLUSH1 precedent;
  same-seeds order requires them; read-only via --pool-dir).
  No other parent reads. No port src reads; portrepo contact =
  DECISIONS-tail (version) + build/run only.
- Lane setup: round6/ created. Writes only round6/. No commits.
- Next: rebuild M21 + freeze + smoke + e00/ZA preview (FLUSH2).
