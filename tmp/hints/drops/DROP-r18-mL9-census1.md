# DROP-r18-mL9-census1 (mixed-L9 flagship census: diet skips 21.8k/rep + 33k dead L5-guard evals)

lane: r18-mL9 | tip: union' 91e0c10c (union+D20 merge) | corpus: mixed-128k L9, n=1.
rig: NVME census/enc_census.c (13 hook pairs) + loop_census, -O2 warn 0.
bytes EXACT: census m0=32708 md5 efdcda5b == CLI enc e09 md5.

## volumes per rep (mixed L9)
- S1 k2: e=5590 f=0. S3 k2: e=5590 f=0. S4 k2: e=16290 f=0. S6: e=5823 i=0 f=0. S8: e=1 f=0.
- S2 t4: e=f=pf=5590 skip=457 (8.2% empty; TEXT was 0.9%).
- S5 t4: e=g=16290 f=508 skip=15782 (96.9% empty; TEXT 44% of 537).
- S7 t4: e=5823 g=5742 f=154 skip=5588 (97.3% empty; TEXT 100% of 31839).
- diet skips 21827 empty drains/rep (S2 457 + S5 15782 + S7 5588). diet already in union'.
- dead L5-guard evals on L9: 33293/rep (S1 5590 + S3 5590 + S4 16290 + S6 5823), all f=0.
  memo census4 cross-level overhead CONFIRMED on mixed (their TEXT S1 31948/rep; mixed smaller, same shape).

## hunt reads
- (b) guard-reform/dispatch-hoist: 33k dead evals/rep, biggest S4 16k. PMU prices br leg next.
- (a) outline: S2 body LIVE 5.6k fires/rep (5133 nonempty) => call overhead prices vs fetch win. A/B decides.
- diet (in union') already captures tL9-D21-class win on mixed (S5/S7 ~97% empty).

## consumes
DROP-r18-memo-census1/2/3/4 (site table, -S ceiling, arc rig, cross-level matrix) | DROP-r18-tL9-census1 (TEXT v1/v2, corroborated shape) | DROP-r18-tL9-shape1 (D20 shape).
