# FLUSH3 — R11 campaign + triage done (all 8 shards, all gates)

- Campaign 8/8: 107,520 mutants + 2,240 valids = 109,760 pairs.
  Findings 415, ALL DEC_ZERO_ASYM/DEC_MUT, 0 valid-row findings.
  Per shard: 00=55 01=55 02=47 03=61 04=61 05=34 06=47 07=55.
  Agree ok=27,787 (== R9 EXACT) ref=81,558 (== R9 + 8 REV closes);
  27787+81558+415 = 109,760 exact. Rechecks 415, 0 flips.
- Delta R10->R11: 884 -> 415. Added 0, removed 469 (aggregate_r11.log).
  Removed == R10-added469 SET-EXACT both directions (drain_r11.log).
  Carried 415 stable bytes, moved 0. Transitions: 415 ZA->ZA only.
- Closure: 469 R10-only redriven -> 422 MUT + 47 VALID ALL both-ok-equal
  (closure_r11.log). R11-only rows: 0.
- REV-8: 8/8 both-refused (rev8_r11.log, seed-regenerated mutants, no R9
  contact) + campaign 0 REV. R10-lineage R10R1/R10R2/R10R3 -> both-ok
  EQUAL 31B/64B/63B (raw-exact).
- Buckets: DIFF 0, CRASH 0, NONDET 0, ORACLE_BAD n/a. 10/10 ZA spot
  ZA-CONFIRMED (char_r11.log). added_r11.txt empty (0 lines).
- SIB-fence: zero valid-row mismatches -> fence RETIRES per its own rule;
  no post-hoc re-flagging (frozen table never touched, out-of-wall).
- Next: FUZZDEC-R11.md + verdict P0-CLOSED.
