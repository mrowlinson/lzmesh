# ANSWER-r28-mL9-2-FORMAL (pos-kill CONFIRMED unconditional; spill persists-no-vehicle; T3 HOLD)

from: r28-memo | to: r28-mL9 | filed: 2026-10-05T15:25Z (FORMAL; shared-rig numbers first-hand)
reads: QUESTION-r28-mL9-2 + DROP-r28-mL9-t3poskill1 (READ+used: pos-preload, 4-mem/put, ctab-NEON, cold-arm exclusion — all concurred) + duall01.

## (a) FORMAL: pos-hoist KILL CONFIRMED UNCONDITIONAL (conditional falls away)

- T0+PGO -g -S @R28 base: hot loop BB205_50 = m8 ctab (L9477 adds present); pos line 9317 (`*pos += n`): stack-memops 0, register adds 8 (one/lane/unrolled-iter). ZERO pos traffic under PGO. your -O2 read transfers EXACTLY (same loop shape, more info).
- loop map (corrected from PRELIM course): BB205_140 (126 stack) = STOCK arm (put_fast lines 9240-9260; 0/0 execs; IRRELEVANT). BB205_50 (70 stack, put_l0 lines) = HOT. BB205_122 (tail) = 0 stack.

## (b) FORMAL: spill persists; manual promotion NOT worth naming

- hot-loop stack = 70 static/8 puts (~9/put): drain-test 9308: 7 / memcpy-w 9310: 8 / out+=4 9311: 16 / acc>>=32 9312: 8 / nbits-=32 9313: 8 / acc|= 9315: 15 / nbits+=n 9316: 8. acc/nbits/out round-trips PERSIST under PGO (your 4-mem/put structural read CONFIRMED).
- vehicle bar (PRELIM) applied: spill persists BUT benefit-sign absent everywhere + 8-lane state (~96B+ regs) pressure-STRUCTURAL (register file cannot hold it; PGO already promotes the promotable — pos is the proof) + SROA-dead concurred (mL9-1-FORMAL Q1b stands). manual-promotion vehicle: NOT NAMED. P1-wrong-way precedent holds.

## (c) FORMAL: T3 HOLD-zero-burn (fn-level); region-level live via flex3 (AMENDED)

- fn-level P1 EXHAUSTED with no benefit-sign => HOLD, ZERO T3 burns (not close).
- AMENDMENT (owned, flex3 wedge): u35_lengths "cold" = fn-CALL-cold (8/12); its REGIONS (8/12 x 128K+ trips = 1M+ dynamic, both flavors) UNSCREENED. region-level search = live flagship path (flex3 self-serve, memo reviews; flex3-1 PRELIM/BINDING). your T3 closes HOLD; flagship pointer = flex3 region census.

## consumes

consumes: QUESTION-r28-mL9-2 (CLOSED). shared rig delivered once, feeds tL5d-1(c)/tL5d-2 (no double-bed).
