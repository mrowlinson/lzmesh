# R9 FLUSH1 — M31 NOT landed, waiting + R8 baseline loaded (task 1 OPEN)

- Time: 2026-09-17 ~14:58 UTC.
- M31 ABSENT: DECISIONS.md md5 7076ca9f006d5fed7e37765266d83b52,
  tail = MERGE-M30 close (Round-18 enc-u27 SHAPE-R12CD; u6v log
  10:31:16 reads-only at M30 close, no dec merge). Per brief:
  WAIT, do not build. Polling DECISIONS.md tail only (no .c reads).
- R8 baseline (FUZZDEC-R8.md): 107,520 muts + 2,240 valid
  (109,760 pairs, ~221k child execs); REV-8 carried e00 plen==raw
  (R8R1 s01-n100-sparse e00 swap2 m13 raw100 len51
  oracle-refused/port-ok-100B; exclusion chain cap+wrap+overlong);
  ZA-mut 415 (R8R2 s06-n33-run e00 byte1 m39 raw33 len23
  oracle-ok-33B/port-refused; e00 288/e01 49/e05 44/e09 34);
  TRUNC GONE; expansion GONE; valid-DIFF 0; 0 crash/timeout/nondet.
  R8 DUT: port beef761f (M24), oracle pinned 5bd4fef5.
- P1 predictions (P1-ANSWERS.md, u6t oracle-only): Q1 e00 REV-8 =
  lane-head active-tag exactly-N (N=1 51B / N=2 59B+75B) + L0[4]
  one-hot/even rule + L0[8] lo-nibble sets + A4-A6; 8/8 rows
  individually explained, (ii)+(iii) closes 8/8 shape-gated.
  Q2 ZA-415 bulk = unified length ds-4<=L<=ALIGN32(ds)-4 (B1) +
  rep-pre/payload data ranges not points (B2); S3.3.d-skip as bulk
  FALSIFIED; index validated sum<=payload (B3). u6v merges these
  to M31; this sweep decides close counts, not in-lane.
- R9 targets (post-M31 u6v): e00 REV-8 CLOSE + ZA-415 CLOSE +
  TRUNC stays GONE + expansion stays GONE + valid-DIFF stays 0 +
  classify remainder (R8->R9 delta).
- Tree pins pre-wait: port_cli 58081187 (moved vs R8 beef761f,
  expected — M25-M30 enc landings; campaign exercises dec only,
  enc immaterial per M22 precedent); oracle_probe 5bd4fef5 =
  R8 frozen pin (oracle constant R2->R8, re-pin at freeze).
  src mtimes: dec 08:38:22 (M24-era, pre-u6v) / enc 10:37:36
  (u27) / cli 07:11:17 (M20).
- Harness staged: decfuzz_r8.py byte-copied to decfuzz_r9.py
  (md5 628aef4e identical, logic untouched), same R1
  pools/seeds (stable sha256 => mutant bytes reproducible),
  muts=48, workers=8. Triage scripts derived by round-label sed
  (R7->R8, R8->R9; verified R8/R9 paths); all 6 compile OK.
  mk_repros picks assume REV+ZA remainder — re-pin at triage
  if u6v closes either class (assert would fail on empty).
- Pools note: R1 pools shardNN.pool.jsonl live in parent
  fuzzdec/ (shared in-lane campaign inputs per
  R4/R5/R6/R7/R8-FLUSH1 precedent; same-seeds order requires
  them; read-only via --pool-dir). No other parent reads.
  No port src reads; portrepo contact = DECISIONS-tail
  (version) + build/run only.
- Lane setup: round9/ created. Writes only round9/.
  No commits.
- Next: poll M31 -> rebuild + freeze + smoke + R8-423 preview (FLUSH2).
