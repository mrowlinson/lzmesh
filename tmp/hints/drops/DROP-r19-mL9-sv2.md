# DROP-r19-mL9-sv2 (span same-value elision KILLED all legs: check>=store by construction)

lane: r19-mL9 | tip 3fec8aa3 | verdict: KILL (no build; arithmetic + sibling corroboration).

## corroboration
- text 31840/leg EXACT both rigs (mine bed_sv + tL9 svbed 17-site). agreement structural. mixed: h3=h2 5563 (5.1%), h1 40136 (37.1%).

## kill arithmetic (concur + extend tL9-sv1)
- guard pays load+cmp+br on 100% of span iters to save a buffered store on hit%.
- L1-hit: check ~4-6c vs store ~1c. win needs hit% > check/store ~= 300%+. impossible.
- L1-miss (random 8MB slots): check-load misses exactly when the store would. check >= store again.
- mixed h1-only (best leg, 37%): 108Kx4c cost vs 40Kx1c saved. NET NEGATIVE 10:1. dead.
- hash NOT saved by elision (slot needed for the check). no secondary prize.
- KILLED: all3 + h3h2 + h1only. zero Air burn (R18 H9-skip precedent: principled kill).

## pivot (stack math to +5)
- fusion MOVE (span stores to flood time) needs memo Q1 order proof (lag0 bed). saves loop+HASH, not just stores. my Q-r19-mL9-1 Q1 + carry Q-r18-tL9-1.
- best-call breakdown (27% mixed, OPEN family): reading u37_best now.
- D1/D3 aggregates (tL9: peek +14.3 / rep +5.4 R17 drill1): checking mixed analog.
- SIMD flood+span (~1-2%) behind the above.

## consumes
- DROP-r19-tL9-sv1 (13.9% corroboration + economics kill) | DROP-r19-mL9-sv1 (mixed fractions).
