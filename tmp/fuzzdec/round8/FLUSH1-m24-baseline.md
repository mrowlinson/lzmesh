# R8 FLUSH1 — M24 confirmed + R7 baseline loaded (task 1 DONE)

- Time: 2026-09-17 ~12:44 UTC.
- M24 PRESENT: DECISIONS.md md5 095f19808596f0b5e9c1ab7611928af6
  (was 247bf6d1 at R7), tail = MERGE-M24 close (Round-12:
  dec-u6q P1-mech 2 surgical hunks — fetch off!=br_len ->
  off>br_len slack-ACCEPT + decode_len 5B-overlong u<=254 FAIL;
  enc-u22 E2a-remainder 11 edits — SPLITMIN 9/RAWMAX 12 + RAW-tail
  branches). Gates: build zero warnings; unit 649/5 (5 m22-e2a
  sliver pins flipped BY DESIGN to R7-oracle split shapes, rest
  green incl m21-wrap 8/0 + m19-m12 9/0 + roundtrip 127/0);
  selftest OK; smoke PASS 1232 cells; T6 u6q 5/5 + u22 9/9
  ALL-PASS on port binary. Close entry present; racers u6s/u21
  planning-only zero code (ignored). Per brief: BUILD NOW.
- R7 baseline (FUZZDEC-R7.md): 107,520 muts + 2,240 valid
  (109,760 pairs, ~221k child execs); M23 null-delta
  (425->425 identical set); REV-8 carried e00 plen==raw
  (R7R1 s01-n100-sparse e00 swap2 m13 raw100 len51
  oracle-refused/port-ok-100B; wrap family FULLY excluded);
  ZA-mut 417 set-identical (R7R2 s06-n33-run e00 byte1 m39
  raw33 len23 oracle-ok-33B/port-refused; e00 288/e01 50/
  e05 44/e09 35); TRUNC GONE; expansion GONE; valid-DIFF 0;
  0 crash/timeout/nondet. R7 DUT: port 34960235 (M23),
  oracle pinned 5bd4fef5.
- u6q mechanism (GAPLOG-u6q FLUSH5): e00 fix = 5B-overlong
  u<=254 -> C16-FAIL (predicts e00 REV rows with 5B-overlong
  flip to both-refused); ZA fix = fetch slack off>br_len
  accept (predicts ZA rows with byte-region slack flip to
  both-ok-equal). P1 20->0 / P3 0->20 discriminator on forged
  probes; valid-safe (P2/P4 accept). R7-row proof NOT claimable
  in-lane — this sweep decides.
- R8 targets (post-M24 u6q): e00 REV-8 CLOSE + ZA-417 CLOSE +
  TRUNC stays GONE + expansion stays GONE + valid-DIFF stays 0
  + classify remainder (R7->R8 delta). enc-u22 is enc-side;
  campaign exercises dec only — immaterial (M22 precedent).
- Tree pins pre-rebuild: port_cli beef761f (new vs R7
  34960235, expected — M24 dec+enc change); oracle_probe
  5bd4fef5 = R7 frozen pin (oracle constant R2->R8 by
  construction). src mtimes: dec 08:38:22 (M24) / enc
  08:39:24 (M24) / cli 07:11:17 (M20).
- Harness: decfuzz_r7.py byte-copied to decfuzz_r8.py
  (md5 628aef4e identical, logic untouched), same R1
  pools/seeds (stable sha256 => mutant bytes reproducible),
  muts=48, workers=8.
- Pools note: R1 pools shardNN.pool.jsonl live in parent
  fuzzdec/ (shared in-lane campaign inputs per
  R4/R5/R6/R7-FLUSH1 precedent; same-seeds order requires
  them; read-only via --pool-dir). No other parent reads.
  No port src reads; portrepo contact = DECISIONS-tail
  (version) + build/run only.
- Lane setup: round8/ created. Writes only round8/.
  No commits.
- Next: rebuild M24 + freeze + smoke + R7-425 preview (FLUSH2).
