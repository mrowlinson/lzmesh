# R8 FLUSH3 — campaign complete: M24 moves 2 ZA rows, REV-8 holds (task 3 DONE)

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET) + 2,240
  valid (109,760 pairs), workers=8, 488.2s fuzz compute. Zero
  crashes/timeouts/nondet. Rechecks 423 (all findings re-driven).
- Raw buckets: DIFF 0 / REV 8 / ZA 415 — vs R7 0/8/417 (-2 ZA).
- Agree: both-ok-equal 27,787 (+2) / both-refused 81,550 (same).
  Sanity 27787+81550+423=109760 exact.
- Per-shard: 00 ZA55/REV1 51.6s; 01 55/1 58.8s; 02 47/1 69.3s;
  03 61/2 77.8s (-1 ZA vs R7); 04 61/1 62.5s; 05 34/1 62.8s
  (-1 ZA vs R7); 06 47/0 44.8s; 07 55/1 60.6s. DIFF 0 on every
  shard. All other counts == R7.
- Headline: M24 u6q is a 2-row delta on the decoder
  differential surface — 2 ZA flips (shard03 + shard05,
  matching the 2 preview flips), e00 REV-8 NOT closed,
  ZA-415 remainder persists. The 5B-overlong arm flips zero
  carried REV rows.
- Next: FLUSH4 triage (row-identity R7->R8, flip attribution,
  REV plen re-probe, expansion check, repros, verdict).
