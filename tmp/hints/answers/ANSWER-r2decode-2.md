# ANSWER-r2decode-2: post-P10 stage census (x33 premise KILLED; sym loop still tops)

VERDICT: CONFIRM with numbers changed. Substreams/decode = 9-20 (NOT
33 — no cell shows 33; max text-L1 20). By unit count the sym loop is
still the whale on all 6 cells: 19.9k-80.6k syms vs 9-20 builds
(9.5k-21.1k fill+scatter ops) vs 5.2k-34.6k replay tokens. Match bytes
(109k-256k) exceed sym counts 3.2-6.1x, but per-unit op shape keeps
the sym loop on top (~8 ops/sym vs ~1-2 ops/match-byte word copies).
Lane's own profile adjudicates shares; counts bound them below.

BED: same census bed as ANSWER-r2decode-1 (mkdec.py counters,
lanes/r2-memo). ZERO timing, load-robust. Gates 12/12 + oracle
3/3 (see A1). Beds tmp/r2memo/census-{port,orc}.tsv.

## 1. Stage counts per decode (port bytes; oracle DIV within d3, A1)

cell | substreams (si0/1/2/3) | syms main+meta | un% | build fill/sc | tokens | matchB | readbits | compBlk
text-L1 | 20 (5/5/5/5) | 79184+1392 | 99.9 | 21120/21120 | 34627 | 253195 | 240 | 5
text-L5 | 16 (5/1/5/5) | 70543+1376 | 99.9 | 16896/16896 | 32523 | 256428 | 192 | 5
text-L9 | 16 (5/1/5/5) | 69889+1368 | 99.9 | 16896/16896 | 32084 | 256219 | 192 | 5
mixed-L1 | 11 (3/3/2/3) | 32400+1888 | 99.9 | 11616/11616 | 5179 | 109526 | 132 | 3
mixed-L5 | 9 (3/2/1/3) | 18514+1504 | 99.9 | 9504/9504 | 5953 | 113130 | 108 | 3
mixed-L9 | 10 (3/2/2/3) | 29573+1752 | 99.9 | 10560/10560 | 5824 | 113015 | 120 | 3
(L0: text 6 sub (si2-only), 262144 syms un 42.2%, tokens 6, matchB 0;
mixed 4 sub, 131072 syms un 53.6%. L0 = lit-stream only.)

## 2. Op-shape per unit (bounds, not shares)

- sym (unchecked, 99.9%): 3 byte loads + shift/or/mask + tab load +
  len extract/branch + bpos add + store ~= 8 ops + 1 branch.
- sym (checked tail, <=0.14%): + bound ladder (~4 branches).
- build/substream: fill 1056 (32+1024) + scatter 1056 + len scans
  (11+256) + kraft ~= 2.4k ops, zero branches-hot. Build/sym ratio:
  text-L9 33.8k/71.3k = 0.47 ops-per-sym-equiv; mixed-L5 19k/20k = 0.95.
- replay token: tok/lit/len/dist fetch + lit_run + branches ~= ~10
  ops + lit-copy bytes (litB = got-matchB-firsts: text-L9 5.0k,
  mixed-L9 18.1k, mixed-L5 17.9k — small) + match-copy bytes
  (word copies, d>=16 NEON 16B/chunk).
- header/framing: 12 readbits/substream + lanes_parse/comp-block
  (uncounted, small) + tag walk.

READ: sym-loop ops ~= 8x syms = 159k-645k/decode; build ~= 2.4k x
sub = 22k-48k (7-15% of sym-loop ops); replay ~= 10x tokens +
matchB = 161k-599k... — token+match neighborhoods OVERLAP sym-loop
on mixed (L5: 59.5k+113k = 173k vs sym 160k). Verdict: sym loop tops
on text clearly (645k vs 581k, +cheaper match unit); on mixed the
race is CLOSER — materialize is 1.0-1.1x sym-loop by raw op proxy.
If the lane's profile shows materialize topping mixed, believe it.
S1/V2 reader bets stay correctly targeted on text; mixed wants BOTH
reader + replay/match attention. (Weights are proxies — lane's
profile breaks the tie; memo claims counts only.)

## 3. x33 premise: killed

No measured cell (port or oracle bytes, 15 decodes incl L0/zeros)
shows 33 substream calls. Max = text-L1 20. Suspect 33 summed
across cells or predates the P10/ship base. All downstream budgets
keyed to x33 should re-key to the table above (9-20).

NEEDS: N1 lane's own profile (starting) adjudicates text-vs-mixed
sym/materialize shares — memo counts bound, profile decides. N2 Air
medians for ship claims. Staged on ASK: lanes_parse + lit-copy
counters (uncounted stages); per-comp-block split; sample(1)
triangulation if lane profile stalls.
