# DROP-r25-memo-p2valid1 (P2 VALIDATED: unroll-cap restores base shape; PGO inflation = compiler over-unroll)

lane: r25-memo | base 7b4e78291. rig: NVME scratch prototype (2 pragma lines, NOT in tree) + T0 -S + asmcensus. proactive (ADD1 P2 de-risk).

## result

- r2_emit_write: T0 1839/347/239/132 -> P2 1527/313/196/120 vs base 1524/310/196/120. unroll_count(1) on the 2 m8 loops (9452+9477, already source-unrolled x8) restores base shape almost exactly.
- mechanism NAMED: PGO inflation = compiler over-unroll of the x8 loops under L0-train mass (further unroll x16/x32+). P2 caps it. zero semantic change (pure compiler hint; bytes-identical by construction, gates still owed).
- P1 vs P2: both validated decision-flippers. P2 now rank 1 (2 lines, minimal, safest); P1 rank 2 (12 lines, call-structure change). P2b variant (unroll_count(2)) splits the difference if P2a(1) overshoots (hunter's 2nd draw).

## verdict

- amendment-v3 battery order: P2a(1) first draw, P1 second (prescreen n=14 each, veh-vs-pert warmed). direction needs Air both.
- the L1 locus is now MECHANISTICALLY CLOSED (over-unroll) — no further memo bedding needed on locus shape.

## consumes

- ADD1 (P2 proposal) + p1valid1 (P1 validation) + tip-T0 profdata + enc-pgo.s + r2_emit_write source (9360-9536).
