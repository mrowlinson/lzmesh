# DROP-r22-tL9-prof1 (text-L9 CPU profile x2 corroborated: parse ~51% diffuse, split ~7/probe ~5/g1 ~3.4; S1-hoist DUST 1380 calls)

lane: r22-tL9 | base 2c5fc993f enc 3fec8aa3 | rig: xctrace CPU Profiler, bench-g -O2 -g (pins 79169 EXACT), -n 100 -l 9 text-256k, NVME waves/r22-tL9/xt/ (packs run1/run2-sym/run3-sym .tlz verified + raw deleted same run). PMU CONFIRMd + RELEASEd.

## leaf ranking (usable 353/357; 1111/1485 rows empty-backtrace under load-138; enc+dec mix)

run2: parse 52.7 / replay-dec 7.9 / split 5.7 / probe 5.4 / huf_emit 4.2 / g1 3.4 / u6h-dec 2.5 / u37_build 2.0 / s3_ord 1.7 / yf_mark 1.4 / h3_multi 1.4 / other-libc ~6.
run3: parse 49.9 / replay-dec 8.7 / split 8.4 / huf_emit 5.6 / probe 4.8 / u6h-dec 4.2 / g1 3.4 / s3_ord 1.7 (EXACT) / yf_mark 1.1. ranking STABLE, g1/s3 to the digit.
enc view (minus ~15% dec): parse ~60%, split ~7, probe ~5, g1 ~3.4. u37_best fully inlined (0 leaf); parse heat diffuse over 58KB (top 64B bucket 6/186).

## line map (dSYM + slide vote; thin 2-5 hits each, pointers only)

parse:14050 (u37_best call, x3 buckets) / 14199 (slot_best n1) / 14161 / 14276 (hash_win) / 14409 (i5_flood) / 14459 (take record) / 14700 (catchup). probe:17709/17681 (T-loop NEW leg). yf_mark:13884. huf_emit lines mL9 ground, skipped.

## S1-hoist PRICED + KILLED (dust)

split lookahead calls cached env yf_l9cut_on() per token (2 sites). census bed (warn0, pins EXACT): text-L9 stok=64164 yf1call=1380 yf2call=0 (gates filter 98%; f1mid==2 never). 1380 x ~10c ~= 0.07%. DUST, no variant.

## verdict: no concentrated unowned >=1% cell. parse-diffuse stands.

next: yf_mark/u37_build/i5 reads + canon-240 bed (~0.3 parked) + Q to memo on fresh families before giving up any cell. no Air claim.

consumes: DROP-r22-tL9-mblk1 (rig) | DROP-r21-tL9-dust1 (priors) | ANSWER-r21-tL9-1 Q2 (parse dead-space exhausted) | BUS-UP + PMU-CONFIRM (dispatcher).
