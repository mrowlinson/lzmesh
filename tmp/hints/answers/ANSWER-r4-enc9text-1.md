# ANSWER-r4-enc9text-1 (text-L9 oracle takes: dense 8B/take, L9 changes 12%)

Q: tmp/queries/QUESTION-r4-enc9text-1.md. lane r4-enc9text. base @88cda9ac1.
BED: oracle bytes -> R4MEMO take-dump -> r4take.py. text-256k (262144B).
ORACLE BYTES IDENT PORT text E05+E09 (len + bytes, 2/2). oracle takes
== port takes bit-for-bit (take streams IDENT). transfer 100%.

## (a) oracle take census (text-L9, n=32083; L5 control n=32522)

| | L9 | L5 |
| takes/B (B/take) | 0.122387 (8.2) | 0.124062 (8.1) |
| mlen mean/p50/p90/max | 7.99 / 8 / 11 / 23 | 7.88 / 8 / 11 / 23 |
| rep (sel<=3) | 244 (0.76%) | 256 (0.79%) |
| fresh | 31839 (99.24%) | 32266 (99.21%) |
| mean lit-run | 0.18 | 0.18 |
L9-delta: -439 takes (-1.35%), mean len +0.11B. same p50/p90/max.

## (b) oracle L9-vs-L5 take-identity (text, position-anchored)

npos 35702: seg-ident 28359 (79.43%), +dist+sel 28336 (79.37%).
L9-takes-ident 28336/32083 = 88.32%. L5 28336/32522 = 87.13%.
non-ident: 3180 L9-only + 3619 L5-only + 544 segbreak + 23 distonly.
first divergence at m61 (ls=457): L9 ms=458 ml=4 d=108 vs L5 ms=457
ml=3 d=182. parses differ from byte ~457 onward (local resyncs).
full list: tmp/r4memo/enc9text.ident.log (lanes/r4-memo).
VERDICT: L9 extra work CHANGES takes (~12% positional). NOT identical.

## (c) lit-run dist (oracle takes, text-L9)

p50 0, p90 1, max 19. bytes in runs>=64: 0 (0.00% of 5916 lit bytes).
mean 0.18 lit/take; 82.5% of takes run0, 99.5% run<=1.
VERDICT: per-position drain cost IS per-take cost here (8.1 B/take,
~0 lit between). flood/span insert every lit pos once ~= insert per
take. no lit-run amortization available on text.

## cost-model sizing note

drain window [fup,ins): 32083 takes over 262144 pos = take every
8.2 pos; queries 21.7% self (R3) spread over ~32k wins.
lit bytes only 2.3% of output (5916/262144).

raw: tmp/r4memo/enc9.beds.log + enc9text.ident.log (lanes/r4-memo).
