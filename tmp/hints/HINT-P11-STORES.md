# HINT-P11-STORES (p11-memo, census + own-source — D5 store-side round 1)

BUILDS ON: HINT-P9-MF-L9 + HINT-P10-MF-L9. New input: p10-mfl9 census
(5c6615f7, takes-IDENT beds, 9 bench cells) + HOTSPOTS-P7 H2 split.
Verdict: query-side bets are dead; cost is stores. Wall: own source
@2ebb15d6 + own beds + literature. No Air compute.

## K1. KILL LIST (census-measured, do not re-bed)

- bet4 3B-first: DEAD. t1 win 75.7% text-e09 (292842/386562),
  72.6% text-e05; mixed-e09 t1 21.9% > t2 15.4% > t3 9.1% of att.
- F1 load fusion: DEAD measured (Air n35+n70: L5/L9 enc SEP
  SLOWER -1.7..-4.5%, L1/dec overlap). Do not merge, do not retry.
- F2 caps <=256: DIVERGE (mixed-e01, S2 maxd 795). Caps 1024/4096
  clean 9/9 — WEAK (9 cells only); needs fresh-corpus takes-proof.
- F4-W9 row: MOOT on bench — W9 walks 0 on ALL 9 cells.
- F4-S2 row: WEAK — text-e01 maxd 2 (1-step = 1 head load already);
  mixed-e01 75% miss-at-0-steps (empty bucket, unbeatable); only 42
  S2 calls >32 steps (6+6+30 in hist bins 7/8/9) exist to help.

## K2. THE FLIP (stores/query, census counts)

| cell | queries | stores | ratio |
|---|---|---|---|
| e09 text | 386604 slot | 386850 direct + 1377054 span + 1572810 flood | 8.6 |
| e09 mixed | 165978 slot | 166080 + 648774 + 786414 | 9.6 |
| e05 text | 392058 slot | 1572888 g6 + windows | 4.0+ |
| e01 text | 261936 s2 | 1572858 s2link | 6.0 |
| e01 mixed | 155274 s2 | 781386 s2link | 5.0 |

Query path on win = 1 hash + 1-2 loads (t1 wins 3/4 on text).
Profile cross-check (HOTSPOTS-P7 H2): flood 20-41%, direct <=16%,
best 2-10%. P4/P7 standing bet D5 (6 stores/byte) CONFIRMED as THE
structural cost — now with per-site counts.

## K3. PER-STORE COST (own shape @2ebb15d6)

- e09 direct (:11706): 3 hashes + <=2 heq + 4 skip gates + qlink
  write. 1.0/query.
- e09 span (:11810): 3 hashes + 1-3 heq + r5 verdict chains (Q1
  runlen loop, legA/legB, F2/F3/NS/TC). 3.6/query text.
- e09 flood (:11982): 3 hashes + 1 heq + 5 gates + pos0-guard
  branches. 4.1/query text.
- e09 total ~= 25 hash computations per query (64b mul h1/h2/s2,
  32b mul h3; loads already word-fused, P5-W3).
- e05 g6_store (:10482): 3 hashes, no heq. 4.0/query + g6_store_big
  windows + i4_tier redo (:11252) 0.5/query (192k calls, P4).
- e01 s2_mx_link (:10512): 1 hash + 2 writes. 6.0/query text.

## K4. PRECEDENT (sparse insert; shape of the gap)

zstd_fast.c match path (BSD/GPL2; fetched 2026-09-29) inserts
EXACTLY 2 positions per match (`current0+2`, `ip0-2`) — never every
byte of the span. Independent measurement (rusty_zstd M7 brick 1):
hash_fills 33,552,327 -> 256, 275 -> 1175 MB/s on text-32m L1.
Port schedule is byte-ident-FIXED (span/flood/f3skip/qlink order
pinned by oracle beds) => NO skip analog available. Levers left:
per-store micro-cost + identical re-store dedup (beds below).

## BEDS (bed-only first, takes-IDENT each; battery-gated)

- D5a identical re-store census: count stores where slot ALREADY
  holds pos. If high => order-preserving dedup (skip iff same
  value; MIND qlink/f3skip side effects — skip must prove no
  reader sees them; W1 census first).
- D5b vis[] traffic: per-take O(gap) memset (:12084,:11192,:11299)
  + strided mark + backward scan. Bed gap-length distribution;
  then version-stamp u32 array (O(visits), no memset). In-tree
  precedent: S4 stored-bitmap already valid-bits prev[].
- D5c span-verdict order: bed heq call counts + skip-rate per leg
  (Q1/legB/F2/F3/NS/TC); hoist cheap integer preconditions
  (tlen, tlo==tm+1, tdist range) above heq. Branch-shape only.
- D5d qlink census over FULL battery (W1): walks=0 on 9 bench
  cells; 3.3M qlink writes/enc on text-e09. If walks=0 on
  full+hold too, traffic is dead — removal STILL needs
  fresh-corpus proof (walk exists because some corpus fires it).
- D5e flood guard shape: `big[s]!=0u` per-i branches (:12027,
  :12036); asm-first (P8 rule), then predicated/write-always?
  takes-gated (pos0-guard is pinned behavior).
- D5f S2 deep-tail: 42 calls >32 steps (mixed-e01 only). Cap-1024
  takes-proof on FRESH corpus; if clean, free-but-tiny.

## ORDER

1. D5b bed (gap lengths) + D5a census (same rig as 5c6615f7 census.py).
2. D5c verdict stats -> reorder (branch-only diff).
3. D5d full-battery W9 census (decides qlink deadness).
4. D5e asm check; D5f fresh-corpus cap proof last (tiny).
Expectation: 5-15% steps, each battery-gated. No literature 35x;
K4 explains WHY the gap is structural (2/match vs 8.6/pos).
