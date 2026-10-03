# DROP-r19-tL9-p1 (peek-flip census: wins 16.8% h-leg; NO clean skip condition)

lane: r19-tL9 | base abdcc25b9 | rig: P1 counters in lazy arm (entry snapshot + outcome probe,
L9-only), -O2 warn0 NVME peekbed/, text-256k L9 -n 1. bytes EXACT m0=79169.

## outcomes (2 encodes; per-rep /2)
- peeks 63896 (31948/rep == S2 census1 EXACT). chal_win 10746 (16.8%).
- winner: h 10526 (98.0%) / r0 192 (1.8%) / n2 28 (0.3%).
- have-rates: r0 870 (1.4%) / h 63268 (99.0%) / n2 672. n12 (neither r0/h) 624, n2-wins-there 0
  (all 28 n2-wins had a losing r0/h challenger).

## contexts (win rate; 2 encodes)
- clen: 3:45% / 4:32% / 5:39% / 6:23% / 7:23% / 8:2.7% / 9:2.4% / 10:1.9% / 11:1.6% /
  12:1.0% / 13:0.5% / 14:1.2% / 15+: 184n/0w (0.3% volume).
- litrun: 0:16.7% (99% of peeks) / 1-7:25% / 8+: ~0n.
- cdist: <=4: 10n/0w / 5-64:10% / 65-1024:14% / >1024:18%.
- t4q.n: 0:24% (596n) / >0:17% (63300n).

## read: NO S7-class peek skip (D1 +14.3% aggregate stays locked)
- only ~0-win bucket (clen>=15) = 0.3% volume; clen>=8 still wins 2.3% (612/26358).
  duel needs challenger len/dist = the peek queries themselves; cur-strong truncation is
  coincidental (FULL would break it) and worthless by volume.
- r0-leg skip (have 1.4%): probe already minimal (2 L1 loads); needs own condition, ~0.3% ceiling.
- n2-leg: 28 wins, load-bearing, tiny. peek economics = load-bound queries, no condition.
- stack math: peek closed hunter-side. +5 now = fusion-MOVE (memo Q1 lag0 decides; ceiling =
  span loop+hash ~229K iters) + SIMD flood/span (~1-2) + memo Q3 floor. SIMD -S probe next.

## consumes
- DROP-r17-tL9-drill1 (D1 +14.3% aggregate priced here) | DROP-r19-tL9-shape1 (peek 12% + S2 17%).
