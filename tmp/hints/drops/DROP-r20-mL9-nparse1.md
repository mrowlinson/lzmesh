# DROP-r20-mL9-nparse1 (parse census: 1 parse/build, P11/P14 fused; 6-parse era over)

lane: r20-mL9 | tip 3fec8aa3 | bed: NVME enc-nparse.c (counter + R20_NPARSE stderr, warn 0).
method: bench-nparse -n 1 -l {1,5,9} x {mixed-128k,text-256k,zeros-64k}. bytes: pins match tip (m0 mL9e=32708, mL1e=34181, mL5e=32799).

## numbers (parses per lzmesh_u37_build call)
- ALL 9 corpus cells: nparse=1/build. zeros cells: no u37 build (other arms).
- call sites: build->parse x2 in source (18994 pass-1 + 19176 f1-fixpoint); fixpoint NOT taken on bench corpus (f1 gate/h3n==1).
- dispatch: p11_arm returns P11_U37_TRY19 WITHOUT u37_want (no probe build); p14_u37_try builds once, want implied. want()+emit() double-build only on slow path (emit-build fail, rare).

## verdict
P10 6-parse follow-up (trial-probe elimination, ~17%/parse): DEAD on H9 tip, already fused by P11-A/P14-S1. no ticket. carry: none.
route: emit-side (f2_est+g1 double-huffman by code read, sample next) + memo FORMAL Q1.
