# R3 FLUSH3 — campaign complete

- 8/8 shards, 2,240 streams, 107,520 mutants (target MET), workers=8,
  ~408s fuzz compute. Zero crashes/timeouts/nondet (buckets show none).
- Raw buckets: ZA 1606 / DIFF 5 / REV 16 (R2: 1606 / 681 / 16).
  - shard00: ZA 184 / DIFF 1 / REV 2, 49.0s
  - shard01: ZA 192 / DIFF 0 / REV 1, 48.4s
  - shard02: ZA 194 / DIFF 1 / REV 6, 46.9s
  - shard03: ZA 224 / DIFF 1 / REV 3, 58.2s
  - shard04: ZA 206 / DIFF 1 / REV 2, 49.5s
  - shard05: ZA 157 / DIFF 1 / REV 1, 50.9s
  - shard06: ZA 186 / DIFF 0 / REV 0, 55.4s
  - shard07: ZA 263 / DIFF 0 / REV 1, 50.0s
- Headline: DIFF 681 -> 5 (-99.3%); ZA and REV counts IDENTICAL to R2.
  Remaining 5 DIFFs need check-split (valid vs mut) + identity in triage.
- Next: FLUSH4 triage (R2->R3 closure, 5-DIFF attribution, repros).
