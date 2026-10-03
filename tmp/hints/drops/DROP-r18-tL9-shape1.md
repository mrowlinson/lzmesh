# DROP-r18-tL9-shape1 (D20-tip -O2 -g shape: best 24 / drain 19 / :0 16 / flood 11 / peek 11 / YF 2.7)

lane: r18-tL9 | tip c9f8cefd (lanes/lane-4 @0001e940f, D20 SHIP in tip).
rig: -O2 -g bench (warn 0, NVME bins), sample 12s/2500reps, bytes recon EXACT 2500/2500 m0=79169.

## shape (u37_parse leaves, n=3401; % of parse; enc 4304, parse 79%)
- 13986 u37_best-call 807 (23.7%)
- 14091 t4_drain-call (inlined body: hash-mult+store loops per atos+otool) 640 (18.8%)
- :0 unattributed 543 (16.0%)
- 14341 i5_flood-call 374 (11.0%)
- 14129 slot_best peek dispatch 368 (10.8%)
- 14206 t4_hash_win duel 169 (5.0%)
- 13949 parse-top-memset 136 (4.0%)
- 14693 YF-helper call 93 (2.7%; was 10.9 pre-D20 => D20 cut ~8pp, CONFIRMED in shape)
- rest: tails.

## reads
- D20-tip live order: best-call > drain-body > :0 > flood = peek > duel > top-memset > YF.
- drain 18.8% = per-pend i5_direct + i5_catchup(span+win256) hash-store loops (PCs: h1-mul+str, byte-cmps, h2-store).
- YF 10.9->2.7: helper worked; residual = outline-call floor, no further hunt there.
- next: drain census (pends/span-sizes/directs, jointly-dead overlap w/ flood) + best-call breakdown + flood-SIMD -S price.

## consumes
- DROP-r17-tL9-shape1 (r17 -O2 shape; repriced here on D20 tip).
- DROP-r17-tL9-gate1 (D20 +6.0 ship record).
