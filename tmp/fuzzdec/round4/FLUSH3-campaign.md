# R4 FLUSH3 — campaign complete: M17 REGRESSION (task 3)

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET) + 2,240
  valid (109,760 pairs), workers=8, 387.8s fuzz compute. Zero
  crashes/timeouts/nondet. Rechecks 5,091 (all findings re-driven).
- Raw buckets: DIFF 2,698 / REV 1,976 / ZA 417 (R3: 5 / 16 / 1,606).
  ALL 5,091 findings are DEC_MUT — ZERO valid-row findings (R3: 131
  valid-ZA). Valid streams: 2,240/2,240 agree (spot-verified
  both-ok-equal byte-exact, e.g. s00-n1025-textlike e00 1025B).
- Agree: both-ok-equal 25,087 (R3 26,591, -1,504); both-refused
  79,582 (R3 81,542, -1,960). Sanity 25087+79582+5091=109760 exact.
- Per-shard: 00 REV253/ZA55/DIFF336 47.7s; 01 233/55/338 48.0s;
  02 250/47/338 54.1s; 03 266/62/337 50.2s; 04 233/61/339 50.8s;
  05 250/35/336 49.6s; 06 252/47/337 45.1s; 07 239/55/337 42.3s.
- Headline: expansion-5 GONE (5/5 removed, preview 5/5 equal), but
  M17 introduced two big new classes: TRUNC-1024 (port emits exactly
  1024B prefix on trailing-data mutants, oracle full) + REV explosion
  (16 -> 1,976, port accepts mutants oracle refuses). ZA 1,606 -> 417
  (subset, zero new). Real port delta proven by hand redrive (same
  vector+env: R3 port 1025B = oracle, R4 port 1024B).
- Next: FLUSH4 triage (REV/odd-DIFF redrives, closure, repros).
