# R2 FLUSH3 — campaign complete
- 8 shards x 280 rows x 48 muts = 107,520 mutants + 2,240 valid = 109,760 pairs. Target >=100k: MET.
- Findings 2,303 (R1: 12,679): DEC_ZERO_ASYM 1,606 / DEC_DIFF 681 (NEW) / REVERSE_ASYM 16 (NEW).
- Agree: both_ok_equal 25,915 / both_refused 81,542. CRASH 0 / TIMEOUT 0 / NONDET 0.
- Compute 453.2s (~7.6 min), 8 workers/shard. Per-shard FAIL. campaign.log regenerated (one-liner quoting bug ate inline flush; summary.json per shard was durable).
