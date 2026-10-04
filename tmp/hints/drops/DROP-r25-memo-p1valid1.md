# DROP-r25-memo-p1valid1 (P1 VALIDATED as decision-flipper: manual drain split restores base shape under PGO)

lane: r25-memo | base 7b4e78291. rig: NVME scratch prototype (lzmesh_enc_p1.c, NOT in tree) + T0 -S + asmcensus. proactive (ADD1 P1 de-risk).

## result

- r2_emit_write: T0 1839/347/239/132 -> P1 1529/300/192/120 (lines/ld/st/cbr) vs base 1524/310/196/120. manual split UNDOES the PGO inflation almost exactly (-310 lines, -47 ld, -47 st, -12 br).
- drain outlined as designed: 9 bl to put_l0_drain (8 unrolled + 1 tail), drain fn 14/4/4/0 out-of-line. noinline honored under PGO.
- prototype diff: 12 lines (drain fn + call swap, scratch only). same puts, same order (structural identity; byte gates still owed by hunter: IDENT 24/24 + tiers before any burn).

## verdict

- P1 UPGRADED: targeted (ADD1) -> VALIDATED decision-flipper. it moves the exact L1 delta (r2_emit_write inflation) back to base shape.
- direction still needs Air (smaller hot loop vs 9 outlined drain calls ~1/8 puts; net measured, not modeled). prescreen n=14 (veh-vs-P1, warmed) decides.
- P2 (unroll-cap) stays rank 2 (unprototyped; prototype on request). amendment-v3 battery: P1 first draw.

## consumes

- ADD1 (P1 proposal) + tip-T0 profdata + enc-pgo.s (baseline) + put_l0 source (9304-9318).
