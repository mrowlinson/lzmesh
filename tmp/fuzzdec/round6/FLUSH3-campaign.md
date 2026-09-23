# R6 FLUSH3 — campaign complete: M21 NULL-DELTA on dec-diff (task 3 DONE)

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET) + 2,240
  valid (109,760 pairs), workers=8, 368.9s fuzz compute. Zero
  crashes/timeouts/nondet. Rechecks 425 (all findings re-driven).
- Raw buckets: DIFF 0 / REV 8 / ZA 417 — IDENTICAL to R5.
- Agree: both-ok-equal 27,785 / both-refused 81,550 — IDENTICAL
  to R5 (every shard's agree pair matches R5 exactly).
  Sanity 27785+81550+425=109760 exact.
- Per-shard: 00 ZA55/REV1 40.0s; 01 55/1 38.3s; 02 47/1 39.7s;
  03 62/2 39.7s; 04 61/1 47.8s; 05 35/1 48.5s; 06 47/0 55.4s;
  07 55/1 59.5s. DIFF 0 on every shard. All counts == R5.
- Headline: M21 u6p wrap-split is a NULL-DELTA on the decoder
  differential surface — this fuzz family (valid oracle streams
  + 48 single-layer mutants, raw+1024 caps) exercises no
  wrap-adjacent path. e00 REV-8 NOT closed; ZA-417 NOT closed.
- Next: FLUSH4 triage (row-identity R5->R6, REV plen re-probe,
  expansion check, repros, verdict).
