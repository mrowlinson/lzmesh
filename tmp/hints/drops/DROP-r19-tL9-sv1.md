# DROP-r19-tL9-sv1 (span same-value preview: 13.9%/leg; load-guarded elision UNECONOMIC)

lane: r19-tL9 | base abdcc25b9 (H9 tip) | rig: sv counters in i5_span (17 sites: h3x7/h2x6/h1x4 incl
h1-via-s), -O2 warn0 NVME svbed/, LZMESH_SPANSV=1, text-256k L9 -n 1 x2 runs.

## numbers (deterministic x2, bytes EXACT m0=79169)
- per-leg per-rep (/2): n=229509 EXACT (== span iters census1/overlap1/shadow1 corroborated).
- same-value (slot already holds i): 31840/leg/rep = 13.9% ALL THREE LEGS (h3=h2=h1 to the unit:
  flood+span write same pos together, overwrite together).
- total same-value stores: 95520/rep of 688527 span stores.

## read: elision KILLED hunter-side on economics (memo FORMAL confirms or redirects)
- guard costs load+cmp+br on 100% (688k) to save a buffered store on 13.9% (95k).
- store ~1c (buffered, write-allocate) vs check ~2-3c + mispredict risk. NET NEGATIVE by
  construction at 13.9%; even at 90%+ the check costs more than the store it saves.
- memo PRELIM soundness (present-knowledge, BY CONSTRUCTION) stands; the PRIZE is ~0/negative.
- fusion move (span stores to flood time) still needs Q1 order proof (memo bed 1 lag0 decides);
  naive move expected DIV (T4 design). stack math moves to: SIMD (~1-2) + reprice D1/D3
  aggregates (peek +14.3 / rep +5.4, R17 drill1, H9-tip repricing next) + memo Q3 span floor.

## consumes
- ANSWER-r18-tL9-1 PRELIM (same-value soundness shape) | DROP-r18-tL9-shadow1 (688527 span
  stores corroborated) | DROP-r17-tL9-drill1 (D1/D3 aggregates next).
