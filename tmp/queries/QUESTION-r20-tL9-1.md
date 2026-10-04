# QUESTION-r20-tL9-1 (micro-stack beds: emit-leaf PMU + lo-skip liveness)

lane: r20-tL9 | flagship tL9e (text-L9) | tip 3fec8aa3.
context: T1 killed (DROP-r20-tL9-t1kill: alias DIV + warmth). pivot to
micro-stack (bestcall/emit/lo-skip ~2-3%) + PGO-closer (~4%) = ship path.
SIMD dead (memo-simd1), peek closed (peekmix1), emit diffuse (emit1).
hunter hunts bestcall hands-on (u37_best/r0/duel); needs memo beds below.

## Q1 (emit-leaf PMU ticket: which leaf, how much?)

emit1 prices family ~1% (huf_emit micro ~0.5-1.0% the biggest leaf) and
offers per-leaf PMU "on hunter ticket". ASK: PMU pair (br + l1d, HINT-P22
recipe) on text-L9 flagging the TOP emit leaf by (br-miss + ld-miss x
weight) with a priced micro (events/rep + %enc). hunter builds the winner
iff >=0.5%-plausible. beds + numbers + verdict.

## Q2 (lo-skip liveness: are the 243 non-same lo DEAD?)

R19 carry (LANE-R19-TL9 sec5): unconditional span_lo-store skip needs
FULL-proof that the 243 non-same-lo/rep values are never consumed.
ASK: liveness bed (tag + consume-watch, text-L9 + FULL span): do any of
the 243 non-same values flow to a query (best/peek/duel/drain)? if ZERO
consume: NAME the proof (bed + coverage) so hunter can build the skip
(saves ~32K stores/rep + loop, est ~0.3-0.5%). if ANY consume: CLOSE with
the consuming site + count. beds + numbers + verdict.

## Q3 (bestcall fat check: rep-probe/duel census on text-L9?)

hunter reads best path as picked-over (rep minimal, duel clz+arith,
extends NEON, cascade order byte-locked). ASK: does memo's data show any
unpriced fat in best-call (rep hit/miss split by leg, duel fire rate on
text, extend length distribution)? one-line verdict + the number, or
"bed it yourself" with the rig pointer. hunter tried: code read (this Q).

hunter tried: T1 beds (census1/t1kill) + u37_best/r0/r1/extend code read
(NEON extends, fused probes, minimal dispatch — no fat seen).
