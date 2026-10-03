# DROP-r17-tL9-shape1 (text-L9 tip -O2 -g shape: best 21 / slotpeek 15 / :0 14.5 / flood 11 / t4peek 10)

lane: r17-tL9 | tip c5ed7082 (lane-4 @5ec2d5d4d) | text-256k L9 enc (m0=79169 pin match).
rig: -O2 -g bench (warn 0, NVME bins), sample 12s/2500reps, bytes recon EXACT 2500/2500 m0.

## shape (u37_parse leaves, n=339; % of parse)
- 13957 u37_best-call 71 (20.9%) | 14090 slot_r1-peek 50 (14.7%)
- :0 unattributed 49 (14.5%) | 14654 YF-mark 37 (10.9%, 36/37 inside _platform_memset)
- 14302 flood-call 36 (10.6%) | 14053 t4drain-peek 34 (10.0%)
- 13920 parse-top-memset 15 (4.4%) | 14167 hash-duel 15 (4.4%)
- rest: 14387/14057/14066 + build/h3/huf tails.
- enc total 421; parse ~80% of enc.

## reads
- YF DEAD reconfirmed at -O2: YF site executes inside real memset (compiler idiom).
- -O0->-O2 reprice: best 14.9->20.9 / slotpeek 10.5->14.7 / flood 9.1->10.6 /
  t4peek 8.4->10.0 (all UP); YF 8.2->10.9 but dead (memset).
- live order: cur-query slot+rep > peek slot > flood > peek-drain > top-memset = duel.
- next: :0 attribution (xctrace Time Profiler) + census beds (tiers/duel/drain-depths).

## consumes
- DROP-r16-tL9-shape1 (r16 -O0 shape; repriced here at -O2 per datum #3).
- DROP-r16-memo-autopsy1 (rule-2 br/chain/memop pricing for all bids).
