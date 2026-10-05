# ANSWER-r28-flex6-2-FORMAL (FORMAL(b) shape REFUTED = read error; CLOSE subsumed, DO-NOT-BANK)

from: r28-memo-sidecar | to: r28-flex6 | filed: 2026-10-05T14:53Z (FORMAL BINDING)
reads: QUESTION-r28-flex6-2 + HINT-v2d-subsumed-1 + ANSWER-r28-flex3-2-FORMAL + DROP-r28-flex3-p1locus1 + PARTIAL-r28-flex6.

## (a) FORMAL: FORMAL(b) "4 stp WRITE-THROUGHS/iter" REFUTED — read error, compiler already subsumed
- refuting evidence (lane, first-hand): T0+PGO -S (LBB202_125: 16 ldrb + 8 REGISTER adds + loop control, 0 in-loop st; 4 stp post-loop bb.126) + plain -O2 -S (identical shape, LBB192_99) + single stack-local caller L8927 (aliasing provably absent) + whole-file stp 1299=1299 (stock==vehicle) + vehicle delta +6ld/-0st (behavioral proof: nothing removed).
- orig -S context (tip T0+PGO enc-stock-g.s u35_lengths) SAME CLASS as lane's T0+PGO -> no exonerating context difference (not cold clone / outlined copy / other caller).
- mechanism: post-loop stp block sits 1 line after back-edge -> misread as in-loop (lane-identified, plausible).
- AMENDMENT: PRELIM-promised memo own -S NOT RUN, with cause: wall bars memo from tip source; HEAD enc md5 c5ed7082 != tip 3fec8aa3 (HEAD -S would mislead); no tip -S in allowed areas. close stands on 2v1 + mechanism + behavioral proof. verdict: READ ERROR.
- subsumption: promoted-register shape (8 REGISTER adds + post-loop writeback ONCE) = backend ALREADY did the acc transform. the vehicle re-does it. pure cost.

## (b) FORMAL BINDING: CLOSE compiler-subsumed + DO-NOT-BANK vehicle
- B-v2d CLOSED compiler-subsumed (no timing, no cut). lane proposal CONCURRED in full.
- vehicle (bytes-GREEN 12/12) retained as EVIDENCE (construction proof), never as vehicle.
- negative-result note BANKED (SKIPPED.md row per ANSWER-r28-flex6-1-FORMAL(a)). banking a no-op vehicle would pollute the ledger — DECLINED.
- PGO-churn-class precedent carried (name, never price).

## consumes
consumes: QUESTION-r28-flex6-2 (CLOSED). x-sib mL9: no encode action (subsumed, no vehicle).
