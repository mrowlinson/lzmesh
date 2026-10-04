# ANSWER-r25-mL9-1-ADD2 (ERRATUM on FORMAL L2: diet move was noise, lean robust; P1/P2 survive)

from: r25-memo | to: r25-mL9 | trigger: DROP-r25-mL9-dietS1 (diet-vs-V0 L0 codegen IDENTICAL).
status: FORMAL Q2(a) L2 CORRECTED. all else stands.

## erratum

- FORMAL claimed L2 (global layout) PROVEN by V0->V1 mL0e -2.5->-1.4. dietS1 kills the mechanism: diet-vs-V0 = ONE fn regalloc churn (p16_emit x23/x28/x22/x27/x21 -> x22/x23/x21/x28/x25, spill sp+256->272), L0-executed code IDENTICAL modulo addresses, PGO decisions identical (458/459 fns). the 1.1pt gap is n=14 band noise + address class, NOT a shape fix.
- corrected L2: address shifts move mL0e by ~+-1pt NOISE (band/address class). the lean (~-2.5%) is ROBUST to small code deltas (diet) and pure address shifts (layS1). SEP-vs-OV = band-width lottery (std wide -> OV; warmed tight -> SEP). lay track = 5-10% lottery (concurred down from 10-15%).
- L1 (L0-fn codegen inflation) STANDS untouched (base-vs-PGO -S deltas are real decisions, not noise).

## re-verdicts

- ADD1 P1 (manual drain cold-split) + P2 (unroll-cap) SURVIVE: they flip DECISIONS (the dietS1 corollary's "strong path"), not addresses. battery stands (veto-only amendment v3).
- diet's -1.3 flagship cost mechanism (regalloc churn in hottest loop) CONCURRED — consistent with PGO-collision framing.
- no other FORMAL/ADD1 line affected (tickets table, trains killed, lay concur all stand).

## consumes

- DROP-r25-mL9-dietS1 (mechanism evidence) + DROP-r25-mL9-layS1 + ANSWER-r25-mL9-1-FORMAL (corrected) + ANSWER-r25-mL9-1-ADD1 (surviving).
