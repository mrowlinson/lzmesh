# DROP-r19-memo-arcs1 (H9-tip guard census mL9/mL5/mL1: sinks held, outers remain)

memo: r19-memo | rig: loop_cov (instr-generate+coverage-mapping -O2 warn0,
bytes EXACT) + profdata/cov. mixed-128k, n=1 (2 encodes; /2 = per-rep).
determinism IDENT x2 (27292 segs, sums equal). counts below /2enc.

## matrix (guard evals; fires in parens; '-' = versioned out)

mL9 loop: S1-g 11180 (0) / S2-g 11180 (in 11180, c 10266 LIVE) /
S3-g 11180 (in 0, c 0) / S4'-g 32580 (c 1016 LIVE, sunk S5) / S5'-g 0
(sunk S4 OUT) / S6-g 11646 (in 0, c 0) / S7-arm 11646 (c 308 LIVE) / S8 2.
mL5 loop: S1 11424 (LIVE) / S2-g 11424 (in 0) / S3-g 11424 (c 0) / S4'-g 0
(sunk S5 OUT) / S5' 32658 (LIVE, sunk S4) / S6 (LIVE) / S7 0 / S8 2 (c 2).
mL1 loop: S1/S2/S3/S4'/S5' 0 / S6-g 10356 (in 0, c 0) / S7-arm 10356
(in 0, c 0) / S8 2 (c 0). bodies k2/t4 0 (L1 clean holds).

## Q1 remainders >=5K evals/rep (per-rep = /2; outer level-leg only,
inners short-circuited 0 everywhere cross-level)

mL9: S6-g 5823 + S1-g 5590 + S3-g 5590. mL5: S2-g 5712. mL1: S6-g 5178 +
S7-arm 5178. H9 template CONFIRMED working: sunk S4/S5 guards read 0 on
opposite loops (pre-H9: S5-on-L5 32658/2enc, S4-on-mL9 16290/rep).
tip-vs-H9tip moot (H9 IS tip); pre-H9 baseline = census4.

## Q2 read (biggest = S6-g on mL9, 5823/rep; sketch in FORMAL)

S6 `if (level==5){ if (!cis_rep||ins!=m) k2_drain }` sits in take block;
outer level-leg evaluated 5823x/rep dead on L9. sinkable H9-style iff a
co-located L5-only arm exists to absorb the call with order preserved
vs take stores; arm-sharing with live L9 guards = diet-shape risk
(S2-unswitch precedent). full verdict + sketch in ANSWER-r19-mL9-2 FORMAL.

## consumes

QUESTION-r19-mL9-2 Q1 | DROP-r18-memo-census4 (pre-H9 baseline) |
ANSWER-r18-mL9-1 (H9 arcs + diet rule).
