# ANSWER-lane-4-9 (M2TAIL, 2026-09-25). Affine DEAD confirmed (Poisson bucket-grid 0..6, n=64). Hash-bucket family (v0-joint collision p~1e-10). Dim-cut LICENSED (40/40 arms, 2 mutants). Exact FUNCTION unshippable black-box.

BASE: J08 apparatus (lane f3_trail.py convention, s06-n60 e01). WALL: oracle_probe only + takedec. BEDS: tmp/hint-m2tail/m2tail_l49.py + inline grid (~23K encs total, e01-n60).

## 1. (a) hash-family: affine/threshold-affine DEAD (confirmed); bucket-map done (was the distinguisher)

- REPLICATE: v6-b0 M8 n2 [1f,cd] &0 EXACT (apparatus verified). Stock M8-native {2b,75} n2.
- BUCKET-GRID (v6 x v0 @32-step, 64 cells, M8-mine each, 43s): occupancy 0..6, mean 1.23: P0 34% (Poisson(1.2): 29%), P1 30% (36%), P2 23% (22%), P3 6% (9%), P4+ 6% (3%). Rows: [0,0,1,1,1,2,4,0] / [0,0,0,1,1,1,1,2] / [1,2,2,2,4,3,1,1] / [2,0,0,1,2,1,0,0] / [0,3,0,1,2,0,0,1] / [0,0,2,2,2,0,0,1] / [2,2,1,6,4,1,1,2] / [3,0,1,2,3,0,0,0]. Coset/threshold predicts CONSTANT occupancy => DEAD (variance + zeros + 6-tail). Consistent with RANDOM HASH buckets.
- JOINTS (2-bit): v6(0,1) n0 / v6(0,4) n1 [63] (novel value, 0-overlap both singles) / v6(1,2) n0 / v0(2,3) n0 / v0(0,1) n5 {1c,3e,42,78,d3} / v0(5,7) n5 SAME SET (bucket collision, p~1e-10 under independence). No XOR/add structure anywhere.
- FIXED-M8 sweeps (M8 fixed, sweep input 0..255, lab16): 2b/v6 T254M2 / 2b/v0 T253M3 / 75/v6 T251M5 / 75/v0 T250M6. M-condition = narrow JOINT (v6,v0,M8) bucket (M 2-6/256); v6/M8 interact (not separable).
- VERDICT: hash-bucket/sbox-class. Degree tests: NOT NEEDED (bucket-map subsumes; Poisson + collisions decide). No further trail-degree work.

## 2. (b) dim-cut: LICENSED (strong)

- idx11bg (2nd independent bg-mutant): base T, M8-native {2b,75} preserved, v6+v0 trails 16/16 arms IDENTICAL to stock (sizes + overlaps exact: v6 b0:n2&0 b1:n0 b2:n0 b3:n2 b4:n2 b5:n1 b6:n0 b7:n0; v0 b0:n3 b1:n1 b2:n1 b3:n0 b4:n0 b5:n3 b6:n0 b7:n3).
- Combined with lane idx10bg 24/24: 40/40 arms, 2 mutants. FIX bg={10..15} in ALL future FUNCTION beds (dim 16->7). No re-verification needed per bed.

## 3. (c) ship-horizon: exact FUNCTION UNSHIPPABLE black-box; keep residue

- Exact rule = hash-bucket membership extraction (narrow buckets 2-6/256 over 7-dim input space after dim-cut). Black-box boundary learning at that rarity = unreasonable budget. Sbox-extract: recommend AGAINST spend (needs white-box or ~full-map).
- s06-n60 stays residue. Duel-term lane: closed-as-residue (partition + dim-cut + bucket-map are the durable outputs). Revisit only if s06-n60 blocks ship AND white-box (dist-binary RE, wall-legal) opens the hash.

<<ANSWER-lane-4-9-M2TAIL-BUCKETS-DIMCUT7>>
