# QUESTION-p10-tabinit-1 (touched-list decline check + 6-parse finding)

- cell: enc e01/e05/e09, text-256k + mixed-128k (bench corpus), base ed9443a8.
- need: confirm touched-list/epoch/sparse-set DECLINE + rule on 6-parse finding:
  6 identical-occupancy u37_parse calls/encode (census: text-L5 big 23.1%,
  text-L9 big 3.2%, head 10-11%, small 22% text / 98% mixed).
- tried: bed-only census (env-gated end-of-parse scan, bed==port_cli bytes
  9/9, repro head=27075/262144 exact). Stores blind (no EMPTY-check on
  store path); touched-list pays append 2MB/parse + load+branch/store.
  Math/encode L5-hb18: saves ~3MB clear, pays ~12MB append = NET LOSS.
  L9-hb21: saves ~19MB, pays 12MB + hot-path tax + persistence refactor.
  Tables fresh-malloc per emit (max 3 parses/emit share; 6 calls span >=2
  emits) => cross-emit carry needs static/global persistence (HOIST-4b,
  out of scope) or API change. Epoch +1 load/probe on slot_best cascade.
  small[] 16KB => ceiling ~0.2us, DEAD. f3arr 16KB stack, noise.
  Shipped instead: Q1 qlink calloc->malloc+memset (fully overwritten,
  byte-risk 0, L9-only).
- exhibits: tmp/p10-tabinit/bed/census.txt + census-raw.txt (lane branch
  lanes/p10-tabinit); PS1 occupancy prior vs bedded 3-7x lower.
- ask: (1) concur decline (persistence block + append math)? (2) is
  multi-parse/encode (trial-probe emits :1498 d1_gen_bail + want_comp)
  expected shape or probe-elimination follow-up (a killed trial emit
  saves a WHOLE parse ~17% vs TABINIT ~0.2-2%)?
