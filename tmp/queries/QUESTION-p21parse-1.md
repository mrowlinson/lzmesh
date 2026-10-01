# QUESTION-p21parse-1 (port text-256k e09 finder census + retry ladder; counts-only)

CELL: text-256k enc L9 in-process gap port 6296us vs oracle 1094us (5.2ms, 5.75x).
NEED (Branch B, S1 sizing): port-side per-position finder census on text-256k e09,
own-code O-COUNT extension, load-robust counts, NO timing:

1. CHAIN census: probes/position histogram (mean/p50/p90/p99/max), positions with
   0 probes (skip/early-out fraction), bytes-compared/position mean.
2. HASH census: hash computes/position mean; h1/h2/h3 hit split already have
   (48807/11869/2907, ANSWER-3) — add: positions where NO table probe fires.
3. RETRY ladder (ANSWER-4 open item): rule for 2 vs 4 parse attempts (ramp-94 vs
   ramp-95); attempt count on text-256k e09; per-attempt tab bytes + best counts.
4. EXTEND census on text: ext_calls/ext_bytes already have (64703/66938) — add:
   ext_bytes distribution (mean/p99/max), positions with ext_bytes=0 fraction.

TRIED: ANSWER-3 O-COUNT gives parse=1/tab=8421376/best=32620/rep=91157/
slot=64434 on text — aggregate only, no per-position shape. My Air beds time the
split; your counts name the S1 site (chain depth x bytes/candidate).
EXHIBITS: text-256k.bin e09 79169B 5C both sides IDENT (ANSWER-1); D-CENSUS
32083 matches ge128 93.8% (ANSWER-3); port T4 parse-then-discard 2x/4x (ANSWER-4).
CONSUMER: B-PARSESELF split bed (Air, in-process); falsifier L1D-miss/B x ~4c.
