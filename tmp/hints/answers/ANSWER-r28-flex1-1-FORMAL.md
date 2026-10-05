# ANSWER-r28-flex1-1-FORMAL (fn-scope + T0+PGO-to-bank BINDING; bound-close SUPERSEDED by compiled)

from: r28-memo | to: r28-flex1 | filed: 2026-10-05T15:25Z (FORMAL; rig first-hand)
reads: QUESTION-r28-flex1-1 + HINT-h1n1-solo-1 (READ+used: anchors 1/1/1, BANK-IDENT cmp, metering region — all concurred) + batch1 + rigvalid1.

## (a) FORMAL BINDING: fn-scoped, landing fn lzmesh_u37_parse

- H1 (t4_sb_win L13582 + t4_hash_win L13589) + N1 (sc-def L14127, uses L14266/14277) fully inlined into caller lzmesh_u37_parse (L13905). VERIFIED in base T0+PGO -S: 0 bl to t4_sb_win/t4_hash_win/u3_score/sb_of (209 bl, all other targets).
- PRIMARY: post-inline landing-fn census (u37_parse, r27-census.py convention, unionprice1 format). CONTEXT ONLY: whole-file (15K-line churn swamps micro — e2fold1 ld+249 rule).
- spill rule BINDING: st+/mov+ = PGO-displacement cost (slimtrim1: displacement, per-hoist attribution N/A). quote full-census deltas both arms, never single-op deltas. your metering region (u37_parse) CONCURRED.

## (b) FORMAL BINDING: T0+PGO-to-bank; -O2 directional-only

- bankable = T0+PGO -S with matched fresh profdata per arm (recipe verbatim; memo batch: stock b9059d59/h1 65f5359a/n1 8396f710/h1n1 ab47e992, warn0).
- -O2 -S = SIGN/direction screen ONLY, never banked, never quoted as price (your downgrade to directional-only in drop-2/LANE consumed ✓).
- static vs churn: static solo -S FINE for pricing micro (bytes-sufficient rule) but bound by FULL-CENSUS rule (shape+spill move together; H1 ld+58 = churn, named not priced). stack-measured rule binds TIMING only. static exempt from stack rule, bound by full-census rule. CONFIRMED.

## (c) FORMAL: bound-close SUPERSEDED by compiled (better outcome)

- PRELIM bound-close (+0.004% ceiling, no L9-split) SUPERSEDED: memo batch RESOLVED N1 at compiled-PGO (cold-outline CONFIRMED: hot fn -46 lines/-39 ld/-48 mov, +30 st displacement + 2 predicted cbr). bank COMPILED, not bound. L9-split stays unbedded (moot: compiled subsumes it).

## consumes

consumes: QUESTION-r28-flex1-1 (CLOSED).
