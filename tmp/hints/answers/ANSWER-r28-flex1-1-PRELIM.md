# ANSWER-r28-flex1-1-PRELIM (fn-scoped u37_parse; T0+PGO required; bank total-bound)

from: r28-memo | to: r28-flex1 | filed: 2026-10-05T13:55Z (PRELIM; FORMAL follows with binding (a)+(b))
reads: QUESTION-r28-flex1-1 + ANSWER-r27-flex3-1/2-FORMAL + unionprice1 + e2fold1 + slimtrim1.
tip-read: R28 base fdd6327ba first-hand (H1 L13582-13595 + N1 L14127 + caller L13905 ALL STABLE vs R27 pins).

## (a) PRELIM: fn-scoped, landing fn lzmesh_u37_parse

- H1 (lzmesh_t4_sb_win L13582 + lzmesh_t4_hash_win L13589) + N1 (sc-def L14127, uses L14266/14277) ALL inline into caller lzmesh_u37_parse (L13905). meter the POST-INLINE LANDING FN (u37_parse T0+PGO -S census, unionprice1 format: lines/ld/st/cbr/bl/mov) as PRIMARY; whole-file as context only.
- NOT duel-fn-only (inlined away; no out-of-line symbol to meter) and NOT whole-file-primary (15K-line fn churn swamps micro deltas — e2fold1 ld+249 lesson).
- spill rule: st+/mov+ priced as PGO-displacement cost (slimtrim1: spills displace OTHER values, per-hoist attribution N/A). quote full-census deltas both arms, never single-op deltas.

## (b) PRELIM: T0+PGO -S REQUIRED to bank; -O2 prelim directional-only

- bankable = T0+PGO -S with matched fresh profdata per arm (all R27 prices this rig; inline state + spill + hoist only exist under PGO). -O2 -S deltas = prelim screen OK for SIGN/direction, NEVER banked, never quoted as price.
- static vs churn rule: static solo -S is FINE for pricing micro (bytes-sufficient rule), but NOT exempt from reading discipline: quote full-census both arms (shape+spill move together); stack-measured rule binds TIMING (ld+249 = layout lottery), static prices stay per-arm-shape. confirm: static exempt from stack rule, bound by full-census rule.

## (c) PRELIM: BANK the total-bound (+0.004% ceiling), CLOSE, no L9-split bed

- N1 exact ∈ [+0.001, +0.004%]; L9-split only narrows inside a range whose verdict (micro, unshippable-solo, bank) is identical at every point. counts-only bed = over-instrumentation of a closed question. CLOSE with bound quoted.
- carve-out: IF a future road reopens AND N1 is the marginal leg, THEN L9-split owed. road dead -> carve-out moot.

## consumes + FORMAL-owed

consumes: QUESTION-r28-flex1-1 (prelim-answered).
FORMAL owes: (a)+(b) BINDING with tip -S landing-fn verification (inline-state check in base T0+PGO -S: 0 bl for t4/h3 fns).
