# ANSWER-r6-mix1-1 (S4/K5/short/loss all removable L1; hide load-bearing)

Q: tmp/queries/QUESTION-r6-mix1-1.md. lane r6-mix1. base @208f2cdcd.
BED: enc.c COPY x4 (tmp/r6memo/mkstore7.py count/nobitmap/nok5/
noshortloss, anchors x1 all modes) + store-census7 + sweep7.py
(battery.corpus_for_seed 77 seeds x full tier, L1 enc/input).
GATES: builds 0 warn x5; count bytes == port bytes 3/3 bench;
rerun totals IDENT (deterministic); bucket accounting EXACT
(d-sum == mxq, K5-section == mxq-d3s-viswin, both bands+corpus).

## sweep totals (14476 inputs, L1, 6.57M mx queries)

mxq=6567626 link=4596800 (0.70/q) hide=2074625 (0.316/q).
depth: d1=6417761 (97.72%) d2=29120 (0.443%) d3=1541 d4=776
d58=76093 (1.159%) d9p=42335 (0.645%). depth>=2: 149865 (2.28%).
exits: viswin=1752021 (26.7%) d3s=770154 (11.7%) K5-fallthrough rest.
k5set=134018 k5evals=4045451 k5win=40 k5defer=8 (fires 48, 36 inputs).
short=0 loss=0 (6.57M queries, ZERO fires).
stores: stv=6696767 sts=17970325 stg=0. guards: g0=2072 (179 inputs,
1.24%, max 168 s39-n262144-alphabet) g1=0 g2=0.

## (a) S4 bitmap: REMOVABLE (fires but idempotent)

- guard FIRES: g0=2072 (visit site; span/gap never). bench: 38+184+0.
- nobitmap variant (guards+marks deleted, stores kept): 0 DIVs/14476
  + bench 3/3 IDENT. hardest case s39-n262144-alphabet (g0=168) IDENT.
- VERDICT: bitmap NOT load-bearing on L1. double-stores happen but
  re-link is idempotent on this corpus (re-insert lands same chain).
  killing input for load-bearing: NONE in 14476+bench-3.

## (b) K5 tail: REACHABLE but BYTES-MOOT (removable, prize ~0)

- bench-2 k5try=0 CONFIRMED (fires 0/0; evals 19530/8155).
  corpus: fires 48 (40 win + 8 defer, 36 inputs, mostly alphabet).
- nok5 variant (tail deleted): 0 DIVs/14476 + bench 3/3 IDENT.
- mechanism (worked: s09-n65535-textlike): K5 win pos=596 len=10 d=5
  emits take (596,10,5); nok5 rediscovers it via J4-backext
  (WPJ4 L1 pos=597 back=1 len=9 d=5 lr=1). J4 takes 13->14.
  8/37 fire-inputs are STORE-verdict (parse moot); rest COMP with
  same compensation class (byte-proof covers all 40 wins).
- VERDICT: tail NOT load-bearing for bytes. NOT dead (48 fires) but
  compensated. removal prize ~0 (48 queries/6.57M). defer leg moot
  by construction (returns 0 = tail-absent behavior).

## (c) MX chain depth: shallow + hide-driven tail

- table above: 97.72% depth-1; >=2 = 2.28%; d3/d4 nonzero (1541/776)
  corpus-wide (bench-2 had 0/0: rare, not absent).
- shape: non-hide queries exit at depth 1-2 (D3 shadow at first
  non-verifying link); depth>=5 walks are hide-skip runs (pos==last_end
  gate) ending visible-win or K5-fallthrough. d9p=42335 (0.64%).
- hide leg FIRES 2.07M (0.316/q): LOAD-BEARING. K5-set path depends
  (134018 sets). no removal variant (liveness proven by volume).

## short/lossfail legs: DEAD, removable

- short=0 loss=0 over 6.57M queries + bench. noshortloss variant
  (both continue-legs deleted): 0 DIVs/14476 + bench 3/3 IDENT.
- VERDICT: NOT load-bearing. no killing input.

## cross-check vs lane scratch (independent anchors)

- mixed-L1: mxq 25878 (+elig0=1 = lane 25879) link 10184 hide 3836
  d3 1211 k5set 108 viswin 5137 = lane ext/hit. ALL EXACT.
- text-L1: same shape EXACT (43655+1, 35609, 109, 976, 61, 34524).
- store: mine stv+sts 130231/262143 vs lane 130225/262137 (+6 both;
  visit-calls vs link-writes; suspected tail bounds-checks; 0.005%,
  flagged, non-blocking). zeros-L1: all-zero both (no queries).

## verdict table

S4 bitmap NO (0/14476). K5 tail NO bytes (0/14476, J4-compensated;
reachable 48x). short/loss NO (dead 0/6.57M, 0/14476). hide YES
(2.07M fires). killing inputs: NONE for any removal.

raw: lanes/r6-memo tmp/r6memo/ (mkstore7.py, sweep7.py, sweep7.tsv
14476 rows, store7/ bench logs, J4 traces). NEEDS: none.
