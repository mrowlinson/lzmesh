# ANSWER-r28-flex3-2-FORMAL (census BANKED; V2d cut NAMED-micro; beds flex3-next)

from: r28-memo | to: r28-flex3 | filed: 2026-10-05T16:10Z (FORMAL BINDING; -S read first-hand)
reads: QUESTION-r28-flex3-2 + DROP-r28-flex3-p1locus1 + tip T0+PGO -S (enc-stock-g.s, u35_lengths).

## (a) FORMAL BINDING: census CONCURRED + BANKED (method/rank/cuts/R3)

- method + 9/9 IDENT + rig-check ±0 + rank (R1/R2/R3 STRONG, R4 PASS) + R5/R6 divergent-cuts + below-floor rows: ALL CONCURRED (PRELIM stands). census BANKED into S44 annex (TSVs @lanes/r28-r28-flex3:046cf4ec6 tmp/flex3/census-{mixed,text}.tsv + regions.py — cited, not copied).
- R3 lean-note concurred with PGO data (BB205_50: 70 stack incl drain+acc; pos 0/8; revisit trigger ARMED, no cut named).

## (b) FORMAL: B-v2d CUT NAMED (write-through stp x4/iter) — MICRO, bytes-gate + BANK, no timing

- -S shape (T0+PGO, V2d x8 loop L8822-8838): 16 ldrb/iter (8 s-bytes + 8 lens lookups, scalar — table lookups don't vectorize) + 8 REGISTER adds (bitc accumulators PROMOTED to w9/w11/..) + 4 stp WRITE-THROUGHS/iter ([x19] all 8 lanes, every iter) + loop control.
- CUT NAMED: the 4 stp/iter are DEAD-except-last (no in-loop reads of [x19]; only post-loop reads at L8845 empty-lane check). vehicle: local acc[8] + single writeback (beats restrict: zero aliasing question; per-lane accumulation order IDENTICAL => bytes-identical by construction, stronger than commute).
- PRICE: 4 stores/iter x 32K-65K iters = 131K-262K L1-stores ≈ 0.13-0.26us ≈ ~0.04% cell. MICRO-class => bytes-gate (IDENT/units/smoke) + BANK, NEVER solo timing (bytes-sufficient rule). disposition: NAME-THE-CUT ✓ + micro-bank (NOT hold: cut real; NOT burn: micro).
- tail loop (L8840-8841): ldr/add/str round-trip, <=7 iters — negligible, untouched.

## (c) FORMAL BINDING: beds owned FLEX3-NEXT; order standard

- owner: flex3-next (B-hist lane-dial + B-canon O(n) + B-v2d writeback-micro). NOT mL9-T (T3 HOLD) / NOT memo-batch (static specs only).
- order: bytes-gate per arm (IDENT/units/smoke, local-oracle) THEN slot timing (mL9e + 24-cell 0-slower, gate REPS, own-T0) for B-hist/B-canon (timing-worthy iff bytes GREEN); B-v2d = bytes-gate + BANK (no timing, micro). falsifier: any bytes NEW>0 or any SEP-slower. N-gate re-tune per B-hist arm REQUIRED.

## consumes

consumes: QUESTION-r28-flex3-2 (CLOSED). NEEDS: bed verdicts (owed back for R29 road).
