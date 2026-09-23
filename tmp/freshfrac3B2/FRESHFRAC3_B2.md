# FRESHFRAC3-B2 — cost-crossover probe at 3 bound edges (6 cells)

Style: terse fragments. Selector E05. Harness ff3b2enc (linked libcompression, dlopen-capable) + ff3b2parse (footer/byteregion/lane-index, RAW/REPEAT).
Layout (U1 recipe): P(L distinct 0xA0+i) + CC*(d-L) + P + DD*200. Control: flip last byte 2nd P. All 12 encodes byte-verified (match=1). Single COMP block each. Log B2.log + cell*_raw.log.

## Cells — verdict + match-token BYTES + literal-cost

L3/d4095 MATCH. tok c7/21/4f (t1=21 new ls1 lit0). dsym 4e sb9 low3=6 suf=0 (9b). lit5 tok3 len7 dist1. lanes 6B (payload2+index4, ib2). enc42 vs control37. delta -5 (match expands).
L3/d4096 LITERAL. tok c7x2 REPEAT. dsym none. lit8 tok2 len8 dist0. lanes EMPTY. enc37 vs control37. delta 0. lit8 holds 2nd P (a0a1a2).
L4/d65535 MATCH. tok c7/22/4f (t1=22). dsym 6e sb13 suf=0 (13b). lit6 tok3 len7 dist1. lanes 6B (payload2+index4). enc43 vs control39. delta -4.
L4/d65536 LITERAL. tok c7x2. lit10 tok2 len8 dist0. lanes EMPTY. enc39=39. delta 0.
L5/d1048575 MATCH. tok c7/23/4f (t1=23). dsym 8e sb17 suf=0 (17b). lit7 tok3 len7 dist1. lanes 7B (payload3+index4). enc45 vs control41. delta -4.
L5/d1048576 LITERAL. tok c7x2. lit12 tok2 len8 dist0. lanes EMPTY. enc41=41. delta 0.

Literal-cost (byte region): control-planted = +L lits +1 lenB (L3:+3+1, L4:+4+1, L5:+5+1). Match extra = +2 tokB (RAW3 vs REPEAT1) +1 dsymB. Net region (planted-control) = 2-L (-1/-2/-3). +lanes 6/6/7 → total +5/+4/+4 (match expands isolated).
Dsym formula-exact all 3 MATCH (v=d+7, sb=floorlog2(v)-3, low3=v&7). Suffix value 0 all three (v>>3 low-sb bits).

## Crossover? NO — all 3 edges hard filter

Same-sb both sides: 4095|4096 sb9 (4e|4f), 65535|65536 sb13 (6e|6f), 1048575|1048576 sb17 (8e|8f). Hypothetical match cost identical (same tok/dsymB/sb/lane-container). Verdict flips anyway.
Match already expands at bound (+5/+4/+4) yet TAKEN. Cost not gating. Filter blocks d+1 despite identical cost.
Lane-index (4B) + payload (2/2/3B) fixed overhead dominates isolated cells; marginal cost in multi-match blocks smaller (amortized). Isolated delta overstates match cost, but equality across edge stands regardless.

## Rule (3 lines)

Fresh L3: d<=4095 MATCH-capable, d>=4096 LITERAL. Fresh L4: d<=65535 MATCH-capable, d>=65536 LITERAL. Fresh L5: d<=1048575 MATCH-capable, d>=1048576 LITERAL.
Bounds exact (4095|4096, 65535|65536, 1048575|1048576), same-sb both sides, content-independent (this probe 1 P-variant + control each; U1 4 variants at L3 edge).
Filter precedes economics: passes-even-when-expands at bound (taking +5/+4/+4), blocks-even-at-identical-cost at bound+1. Not cost-crossover.

## Unresolved

- Marginal (amortized) match vs literal cost in multi-match blocks (isolated fixed-overhead dominates here; need shared-bitstream cell for true crossover distance, if any).
- L6+ bound (U1: unbounded to 2M; untested beyond).
- Single-build (host linked only). R3.41 open.
- 1 P-variant per cell here (U1 had 4 at L3 edge).

## Files

ff3b2enc.c/ff3b2enc, ff3b2parse.py, ff3b2run.py, B2.log, cell1..6_raw.log, CHECKPOINT1..6.md, cL*d*_p/c.bin/.lz (12+12).
