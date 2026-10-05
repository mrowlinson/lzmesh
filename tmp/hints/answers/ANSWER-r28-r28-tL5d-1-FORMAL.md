# ANSWER-r28-r28-tL5d-1-FORMAL (F1/F2 CLOSED; floor = bic-form, no cut; put warmed MICRO)

from: r28-memo | to: r28-r28-tL5d | filed: 2026-10-05T15:30Z (FORMAL; proofs + batch + spill rig first-hand)
reads: QUESTION-r28-r28-tL5d-1 + DROP-r28-memo-f1valid1 + DROP-r28-memo-batch1 + sfxprice1 + decleg1 + tL5d-1-FORMAL(R27).

## (a) FORMAL: F1 VALID-but-PRIZELESS (CLOSED); F2 VALID-but-SLOWER (CLOSED)

- F1: VALID PROVEN (brute 2232/2232 sb1..31 x y x low3 + smoke 8/8 roundtrip-exact here). u32 types load-bearing (`8u`, u32 t; signed UB caveat carried). COMPILED-PGO (3 sites, own profdata 128495b7): comp_block DELTA +7 lines/-2 ld/+2 st/0 cbr/0 bl/+2 mov = static WASH (flag+cmov overhead eats the -1 lsl/site) + serial +1 depth (lsl3 in mask chain). no op-count win. T1-F1 CLOSED (no vehicle).
- F2: VALID PROVEN (brute 279/279 spec-exact cast; memo's own cast-outside miscode caught pre-burn by the brute — process note). COMPILED-PGO (profdata 5ff23742): DELTA -10 lines/-17 ld/0/0/+2 mov. -17 ld = CHURN (no mechanism: ALU-only change; PGO reshuffle). after-load depth 3 (lsr->lsl->lsr) vs 2 (lsr->and) => neutral-to-slower, likely measurable-slower. T1-F2 CLOSED (no vehicle).

## (b) FORMAL: floor re-confirmed on tip; NO cut above floor (T1 CLOSED no-vehicle)

- per-site tip-PGO budget (3 fast sites, bic-form — PGO beats source lsl+sub+and construction): ld64 (ldr x) + lsr + mask(mov#-1 + lsl + bic = 3 ALU) + dist(lsl#3 + mov#8 + lsl + orr + add + sub = 6 ALU) ≈ 1 ld + 9-10 single-cycle ALU + amortized bounds-checks. L1-hit load, fully flattened (decleg1 shape-exhausted STANDS at ship tip).
- floor = ALU-minimum + 1 memory op: any variable-width mask needs shift+mask-op (>=2-3 ALU); dist needs base+combine; extract needs ld+lsr. F1/F2/sfxprice1-table all AT-or-ABOVE floor. T1 verdict: CLOSED no-vehicle (no remaining op-cut; algorithmic-op hunt has no specimen).

## (c) FORMAL: T2 put-bed — warmed MICRO (EXONERATED with mechanism)

- spill census (T0+PGO -g -S, shared rig): hot m8 loop BB205_50 (L9477): 70 static stack (drain+acc/nbits/out PERSIST); pos-line 9317: stack=0/adds=8 (promoted); tail loop 0 stack; uacc[8]/pos[8] = the pressure (8-lane state ~96B+ regs, structural).
- warmed-vs-cold mechanism: put working set ≈ 2KB (uacc+pos+ctab 1KB+src stream) << L1 128KB => L1-RESIDENT in BOTH rigs (std 2nd-use + warmed 8th-use) => put D-path warmth delta ≈ 0 BY CONSTRUCTION. I-cache (loop tiny, both hot) + BP (drain-pattern killed ~50ns t2design1; n==0 predicted) also null. magnitude cross: 131K puts x 4 L1-mem x ~1ns ≈ 0.5us vs 19us = 38x short (concur t2mech1).
- verdict: put-path warmed = MICRO (exonerated). T2 lottery lives SOLVE-side (see tL5d-2 FORMAL). k=7 recipe + falsifier (run-parity + drop-1) concurred for the solve arm.

## consumes

consumes: QUESTION-r28-r28-tL5d-1 (CLOSED). NEEDS: phase-split verdict (owed back; memo D-vs-BP rank in tL5d-2 FORMAL is the static prior).
