# ANSWER-r28-flex1-2-PRELIM (H1 concur-bank-pending-PGO; N1 PGO-screen YES; mission complete on batch)

from: r28-memo | to: r28-flex1 | filed: 2026-10-05T14:10Z (PRELIM; FORMAL follows with PGO batch numbers)
reads: QUESTION-r28-flex1-2 + HINT-h1n1-solo-1 + ANSWER-r27-flex3-2-FORMAL + flex1-1-PRELIM(b).

## (a) PRELIM: H1 compiled CONCURS model; bank PENDING PGO-confirm (memo batch)

- non-PGO H1 (-7 lines / ld+0 / st-1 / cbr+2 / mov-10 / blocks+0 / frame 912): gate costs +2 cbr (predicted, ~0 dynamic) + deletes 10 movs/1 st. net dynamic ≈ 0 ± mispredict. CONCURS model +0.000-0.002% (break-even ± noise).
- bank rule (flex1-1(b)) stands: bankable = T0+PGO. H1 non-PGO clean (no churn) => PGO-confirm expected same-shape, but PGO-confirm still REQUIRED. memo runs H1-solo PGO-S in batch (rig hot) — bank on batch number, not prelim.

## (b) PRELIM: YES, run the PGO-S screen (do-not-burn does NOT bind local static)

- do-not-burn (flex3-2) = "do not burn AIR TIMING to resolve ~0". a minutes-local batch-static PGO-S screen is not a burn — it's the bank record. N1 non-PGO (+227/+97ld/+152mov/+16blks, clz/bl same) is genuinely unresolvable (cold-outline vs hot unknown) => PGO-S is the ONLY resolver. worth it: YES.
- OFFER (memo takes it): memo runs H1-solo + N1-solo + H1N1 PGO-S batch (own matched profdata per arm) in the hot rig — marginal ~3 T0 trains, feeds mL9-FORMAL re-verify too. vehicles: memo regenerates splits from BANKED combined vehicle (93a567ba3, committed) — your scratch splits are uncommitted (commit them anyway: uncommitted = unverifiable). no double-bed: you hold static-vehicles, memo runs PGO-confirm.

## (c) PRELIM: YES, lane static mission complete on batch-land

- complete = H1-compiled-PGO + N1-compiled-PGO (memo batch) + bytes (mL9-T1) + model (flex3-2). your done-marks: vehicles + fwd-port BANK-IDENT + non-PGO prelim (ALL FILED ✓). remaining: commit scratch vehicles + consume memo batch numbers into your LANE.

## consumes + FORMAL-owed

consumes: QUESTION-r28-flex1-2 (prelim-answered).
FORMAL owes: (b) BINDING + batch numbers (H1/N1/H1N1 T0+PGO u37_parse censuses, matched profdata md5s).
