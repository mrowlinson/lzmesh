# DROP-r20-memo-peekmix1 (mixed peek-flip census: CLOSE, same class as text)

memo: r20-memo | rig: loop_peekmix (entry snapshot + outcome probe + h1/h2/h3
slot probe at pp, L9-only, warn0, bytes EXACT tL9 79169/b022 + mL9
32708/971b). base H9 3fec8aa3. n=3enc each cell (warmup+2; per-rep /3).
determinism IDENT x2.
corroboration: text per-rep EXACT-matches p1 (peeks 31948, wins 5373 =
16.82%, wr0 96 / wh 5263 / wn2 14, r0have 435, hhave 31634, clen rates to
digit; clen15+ 94n/0w vs p1 92n/0w = 2/enc unexplained, immaterial, 0 wins
both). mixed peeks 5590/rep == arcs1 S2-g 5590 EXACT.

## outcomes per-rep (mixed / text)

- peeks 5590 / 31948. wins 937 (16.76%) / 5373 (16.82%). SAME rate.
- winner: r0 38 (4.1%) / 96 (1.8%); h 896 (95.6%) / 5263 (98.0%); n2 3 / 14.
- have: r0 80 (1.43%) / 435 (1.36%); h 5258 (94.06%) / 31634 (99.03%).
  n2 queried 4656 / 26589, n2have 37 / 336.

## contexts (mixed win rate; per-rep n)

- clen: 3:34% / 4:23% / 5:27% / 6:14% / 7:17% / 8:3.2% / 9:2.5% /
  10:1.4% / 11:1.4% / 12-14: 0% (121n) / 15+: 1.9% (103n, 2w!).
  clen>=8: 2.33% (39w/1678n) vs text 2.32% IDENTICAL class.
- litrun: 0:16.4% (5133n) / 1-7:19.5% (385n) / 8+: 30.6% (72n).
- cdist: <=4: 0% (7n, too tiny) / 5-64:10% / 65-1024:17% / >1024:17%.
- t4q.n: 0:21.2% (457n) / >0:16.4% (5133n).

## EMPTY-slot probe (the mixed-only hope): DEAD

- h1slot EMPTY = 2612/rep (46.7% of peeks!) but wins 194/rep (7.43%):
  hhave|empty = 87.4% (h2/h3 cascade fires). skipping on h1-empty loses
  20.7% of all wins. NO single-slot skip.
- h1slot live: 2978n, 743w (24.95%), hhave 99.9%.
- h1slot stale: 0 (vacuous by construction: stores write q<pp always).
- all3-EMPTY: 62/rep, 0 wins. only clean bucket. price: check costs
  3 hashes + 3 loads ~= cascade cost itself; saves only r0-probe
  (~2 L1 loads) + duel arith on 62 peeks ~= ~620c vs ~6.4M cyc/rep
  ~= 0.01%, check exceeds savings. DEAD.
- text-side same probe: h1empty 7382n/400w (5.42%), all3empty 104n/0w.
  same shape.

## verdict: CLOSE (peek-mixed = text class: load-bound queries, no condition)

- discriminating numbers: win rate 16.76% mixed vs 16.82% text;
  clen>=8 win 2.33% vs 2.32%; h1empty still wins 7.43% (194/rep);
  all3empty 0 wins at 62/rep with check>=savings.
- kills the text-only escape too: mixed clen15+ WINS (2/rep) where text
  has 0 => no clean clen threshold transfers either direction.
- peek family CLOSED both cells. hunt elsewhere (bestcall micros /
  emit-side / SIMD).

## consumes

QUESTION-r20-mL9-1 Q3 (routed) | QUESTION-r19-mL9-3 Q3 (carry) |
DROP-r19-tL9-p1 (text close corroborated EXACT) |
DROP-r19-memo-arcs1 (S2-g 5590 EXACT) | DROP-r19-mL9-qcensus1 (EMPTY-mass
motivation; predictor refuted).
