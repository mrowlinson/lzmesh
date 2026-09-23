# R7 FLUSH1 — R6 baseline loaded + M23 confirmed (task 1 DONE)

- Time: 2026-09-17 ~08:30 UTC.
- M23 PRESENT per brief + tree: DECISIONS.md md5 247bf6d1
  (was a3bfb1db at R6), tail = MERGE-M23 close (Round-11:
  dec-u6r #53 match-wrap FAIL — match_len wrapped||mc>MAX-2
  FAIL arm, 2-line arm only; no enc merge, u19+u20 already
  M22). `make all` clean zero warnings; unit 636/6 (4 stale
  m19-m12 pins + 2 m21 P2/P4 accept-pins flipped to refuse
  BY DESIGN = the u6r fix); smoke PASS 1232 cells; T6 #53
  proof 7/7 ALL-PASS on port binary. Per brief: BUILD NOW.
- R6 baseline (FUZZDEC-R6.md): 107,520 muts + 2,240 valid
  (109,760 pairs, ~221k child execs); M21 null-delta
  (425->425 identical set); REV-8 carried e00 plen==raw
  (wrap hypothesis FALSIFIED); ZA-mut 417 set-identical
  (e00 288/e01 50/e05 44/e09 35); TRUNC GONE; expansion
  GONE; valid-DIFF 0; 0 crash/timeout/nondet. R6 DUT: port
  27f9ed01 (M21), oracle pinned 5bd4fef5.
- #53 rows (via CLAIMS-R2-NOTES + M23 T6): COMP-R6 match
  0/7 DIVERGE port-accept/oracle-refuse (fresh REV,
  pre-fix agreed); M23 u6r arm FAILs wrapped||mc+2-overflow
  match_len; T6 transient probe 7/7 (P1/P2/P4/P3 refuse,
  P2b/P6 accept exact, P5 roundtrip exact). #53 row-level
  close needs verify lanes (= this sweep + COMP-R7).
  Fuzzdec expectation per triage item 3: 0 wrap flips,
  0 new rows, same pools + frozen pair + pinned oracle.
- R7 targets (post-M23 u6r match-FAIL): #53 match rows
  AGREE-refuse + e00 REV-8 CLOSE-or-carry + ZA-417 status +
  TRUNC stays GONE + expansion stays GONE + valid-DIFF
  stays 0 + classify remainder (R6->R7 delta).
- Tree pins pre-rebuild: port_cli 34960235 (new vs R6
  27f9ed01, expected — M23 dec change); oracle_probe
  5bd4fef5 = R6 frozen pin (oracle constant R2->R7 by
  construction).
- Harness: decfuzz_r6.py byte-copied to decfuzz_r7.py
  (md5 628aef4e identical, logic untouched), same R1
  pools/seeds (stable sha256 => mutant bytes reproducible),
  muts=48, workers=8.
- Pools note: R1 pools shardNN.pool.jsonl live in parent
  fuzzdec/ (shared in-lane campaign inputs per
  R4/R5/R6-FLUSH1 precedent; same-seeds order requires
  them; read-only via --pool-dir). No other parent reads.
  No port src reads; portrepo contact = DECISIONS-tail
  (version) + build/run only.
- Lane setup: round7/ created. Writes only round7/.
  No commits.
- Next: rebuild M23 + freeze + smoke + R6-425 preview (FLUSH2).
