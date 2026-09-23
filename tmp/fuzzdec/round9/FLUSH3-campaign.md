# R9 FLUSH3 — campaign complete: null-delta, 423 identical (task 3 DONE)

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET) + 2,240
  valid (109,760 pairs), workers=8, 967.5s fuzz compute (wall;
  box loaded, R8 was 488.2s — timing only). Zero
  crashes/timeouts/nondet. Rechecks 423 (all findings re-driven).
- Raw buckets: DIFF 0 / REV 8 / ZA 415 — vs R8 0/8/415 (IDENTICAL).
- Agree: both-ok-equal 27,787 (same) / both-refused 81,550 (same).
  Sanity 27787+81550+423=109760 exact.
- Per-shard (find + agree ALL == R8): 00 ZA55/REV1 86.0s;
  01 55/1 66.3s; 02 47/1 110.6s; 03 61/2 268.7s; 04 61/1 245.9s;
  05 34/1 128.2s; 06 47/0 30.8s; 07 55/1 31.0s. DIFF 0 on every
  shard.
- Headline: M31's refuse+revert is a byte-null-delta on the decoder
  differential surface — every shard count and every agree cell
  == R8. u6v closes 0 rows (0 bytes in tree, as M31 states).
- Next: FLUSH4 triage (row-identity R8->R9, REV plen re-probe,
  expansion check, repros, verdict).
