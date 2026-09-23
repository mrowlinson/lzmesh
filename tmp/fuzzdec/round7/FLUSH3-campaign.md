# R7 FLUSH3 — campaign complete: M23 NULL-DELTA on dec-diff (task 3 DONE)

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET) + 2,240
  valid (109,760 pairs), workers=8, 282.0s fuzz compute. Zero
  crashes/timeouts/nondet. Rechecks 425 (all findings re-driven).
- Raw buckets: DIFF 0 / REV 8 / ZA 417 — IDENTICAL to R6.
- Agree: both-ok-equal 27,785 / both-refused 81,550 — IDENTICAL
  to R6 (every shard's agree pair matches R6 exactly).
  Sanity 27785+81550+425=109760 exact.
- Per-shard: 00 ZA55/REV1 33.7s; 01 55/1 33.6s; 02 47/1 34.4s;
  03 62/2 30.7s; 04 61/1 31.9s; 05 35/1 35.0s; 06 47/0 38.4s;
  07 55/1 44.3s. DIFF 0 on every shard. All counts == R6.
- Headline: M23 u6r match-FAIL is a NULL-DELTA on the decoder
  differential surface — this fuzz family (valid oracle streams
  + 48 single-layer mutants, raw+1024 caps) exercises no
  match-wrap-adjacent path either. e00 REV-8 NOT closed;
  ZA-417 NOT closed. (Comp-lane forged vectors in COMP-R7 own
  the #53 behavioral proof; this sweep owns the no-regress leg.)
- Next: FLUSH4 triage (row-identity R6->R7, REV plen re-probe,
  expansion check, repros, verdict).
