# FLUSH2 — R11 campaign partial (2/8 shards) + REV-8 done

- shard00: 280 rows / 13440 muts / 55 findings (all DEC_ZERO_ASYM) /
  agree ok=3468 ref=10197 / 386.3s. (R10: 111.)
- shard01: 280 rows / 13440 muts / 55 findings (all DEC_ZERO_ASYM) /
  agree ok=3465 ref=10200 / 367.9s. (R10: 93.)
- Slow (~6x R10 pace): host contention (parallel pair + sibling lanes).
  Storm-safe plan holds: pairs per turn + file-waits.
- REV-8: 8/8 CLOSED-both-refused (rev8_r11.log). Mutants regenerated from
  pools + stable seeds (no R9 contact); ops match FUZZDEC-R10 exactly
  (swap2 x5-ish + byte1 + bit3 x2 per-row verified).
- Next: shards 02/03, 04/05, 06/07, then aggregate + closure + report.
