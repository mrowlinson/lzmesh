# DROP-r22-memo-memset1 (fill census: 8MB big-fill whale = 82% of fill traffic ~2.5%; family ceiling 3.1 < 5, PRICED no-lead)

lane: r22-memo | rig: mk_memcensus.py (10 memset + 6 calloc sites instrumented, warn0), bytes EXACT 12/12 + IDENT-x2 bytes/counters both flagships.

## numbers (per encode, EXACT)

- tL9e: big-fill L14013 1x8.00MB + i5-calloc 1.25MB (256Kx3+512K) + emit-payload L18217 5x79KB + f3arr/small 16KBx2 + YF L13901 59x1KB. total ~9.7MB.
- mL9e: big-fill 8.00MB + i5-calloc 0.65MB + emit 3x32KB + f3arr/small 16KBx2 + YF 384x76KB (YF 70x text volume).
- L5/L1: big-fill shrinks 8x (1MB, hb cap 18 vs 21); i5-calloc L9-only (0 at L5/L1).
- zeros/L0 all: ZERO fills (bypass confirmed, matches mblk1 blk=0).
- zero-fire on all 12 cells: u2_init x2 (L138/140, other entry path), g1_emit L16571 (p16 twin serves), h3_multi L18790 (guarded off). 0 time, no action.
- u37_parse runs 1x/encode (f3arr count), not per-block.

## verdict: PRICED, no FRESH lead (both pp; delete-everything ceiling)

- whale big-fill ~2.5% enc (82% of the measured 3.1% memset leaf, proportional split). NO MECHANISM: byte-exact blocks table-resize (slot map feeds duel outcomes); lazy-clear trades equal traffic; generation-counters add per-access cost (R19 diet-codegen class). PRICED-PARKED (garnish-eligible only inside a stack with a real lead).
- i5-calloc ~0.4% / emit ~0.03% / YF ~0.1% mixed: dust-parked (YF-decline already killed R21).
- family ceiling = whole 3.1% leaf: rel +3.1pts / gap-share +1.2pp (2.73/227.17) < 5 bar => memset CANNOT ship alone at any delete fraction. doors closed as a lead.
- L5-gate flag (load-bearing): L5 fill is 8x smaller (1MB); any fill mechanism behaves differently per level => must re-gate L5 on stage.

## consumes

- DROP-r21-tL9-dust1 (3.1% memset anchor) | DROP-r22-tL9-mblk1 (8.5ms enc + blk counts) | DROP-r16-tL9-pmu1 (YF-MEMSET precedent) | ANSWER-r21-mL9-1-Q2 (YF-decline killed).
