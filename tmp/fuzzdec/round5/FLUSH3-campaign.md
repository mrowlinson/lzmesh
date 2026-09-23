# R5 FLUSH3 — campaign complete: M20 FIX CONFIRMED (task 3)

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET) + 2,240
  valid (109,760 pairs), workers=8, 391.3s fuzz compute. Zero
  crashes/timeouts/nondet. Rechecks 425 (all findings re-driven).
- Raw buckets: DIFF 0 / REV 8 / ZA 417 (R4: 2,698 / 1,976 / 417).
  ALL 425 findings are DEC_MUT — ZERO valid-row findings (R4: same).
  Valid streams: 2,240/2,240 agree.
- Agree: both-ok-equal 27,785 (R4 25,087, +2,698); both-refused
  81,550 (R4 79,582, +1,968). Sanity 27785+81550+425=109760 exact.
- Per-shard: 00 ZA55/REV1 47.8s; 01 55/1 47.9s; 02 47/1 48.4s;
  03 62/2 50.7s; 04 61/1 50.4s; 05 35/1 43.9s; 06 47/0 48.1s;
  07 55/1 54.1s. DIFF 0 on every shard.
- Headline: TRUNC-1024 GONE (2,698 -> 0), REV-1024 GONE
  (1,976 -> 8 carried e00, added 0), ZA 417 IDENTICAL SET
  (added 0 removed 0, same op/sel breakdown). Seeds: 425/425
  carried mut rows byte-identical (moved 0).
- Next: FLUSH4 triage (closure redrive of 4,666 R4-only rows,
  REV characterization, expansion check, repros).
