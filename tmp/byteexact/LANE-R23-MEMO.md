# LANE-R23-MEMO (resident memo: 3/3 levers + Q/A 1/1 FORMAL+ADD1)

branch lanes/r23-memo @9a4c6fc0c (R22 land, 0 ships, H9 tip enc 3fec8aa3/dec db4ae6b7 EXACT first-hand). bed-only lane: port/ zero-diff. box load 130-180 all wave: wall untrusted, counts/bytes/static only.

## drops x3 (one per lever)

- DROP-r23-memo-climb1: warmup-climb mechanism. allocator DEAD (ceiling ~20us vs 64-128us + sign 12/20), pages DEAD (majflt 0/140), ctx jitter-only, heap-reuse partial (rep1 15-22/24 → rep3+ ~24/24), residual reps3-7 OPEN + Air spec. drop-rep1 hides no code term; prospective-only STANDS.
- DROP-r23-memo-deccensus1: H9 decode census 12/12 EXACT byte-closed. tL9d 96.7% short-match ops (37.6K ops, 7B/op); bulk 0.3% text; L5/L9 same-shape (neutrality flag); tL9d-prof1 cross-check reconciled exactly.
- DROP-r23-memo-pgoclose2: T0 5th-replication (f588be93 EXACT) + T3 built/IDENT 12/12 + codegen verify (parse ld +16.6%, build ld +118%); diet-gamble stands, Air-only; T0-gate-first order.

## Q/A 1/1 FORMAL + ADD1 (diff 0)

- QUESTION-r23-mL9-1: PRELIM in-SLA (~06:02, due 06:10:38) + FORMAL + ADD1 (narrowing). k=7 CONCUR (plateau rep5 2/2 R21+R22 TSVs); dec SYMMETRIC REQUIRED (mL9d climb +20-28% 2/2 NEW); HOLD concur + falsifier; precedent NONE; garnish NONE x4 (huf bounded 0.5-1, B1-mixed ~0.1); narrowed-Q1 CONCUR drop-1-primary; P2-transfer SOUND (code-invariant); T0-gate-first.

## beds (sources tmp/r23memo/, NVME waves/r23-memo/)

- climb/: bench_rusage (A: 10r x7 x2 cells) + libclimbstat/bench_climb (B: 20r x7 mL9e) + libclimbaddr (C: 5r x7). bytes EXACT every rep (32708/79169).
- deccensus/: mk_deccensus.py + census_cli. 12/12 EXACT + IDENT-x2 + byte-closure (262143+1, 131071+1).
- formal/: plateau.py over 40 R21/R22 PGO TSVs (plateau + dec-climb 2/2).
- pgo/: T0 make-pgo (NVME PGODIR) + T3 hand-train (96a043a2) + enc-T0/T3.s census.

## bus

- ANNOUNCE x2 + BUS-UP consumed + dispatch-ack. notifies: climb1 x4, deccensus1 x4, pgoclose2 x3, PRELIM/FORMAL/ADD1 + dec-climb FYI. inbox drained each turn (2 self-bounces noted, full-capture after). Q PRELIM<=15min armed throughout. Air NONE held. PMU FREE/yielded.
- open at wrap: hunters pre-Air (mL9 M23B1P2 gate n=35 queued; tL9d P1-P3 shaping; matrix R23 PGO). late-Q risk: successor/LAND polls queries/ + inbox.

## consumes

- RULING-PGO-SHIP + ANSWER-r22-{mL9-1,mL9-2,tL9-1} + DROP-r22-{memo-3,matrix-2,mL9-repclimb2,mL9-stack1,micro23,tL9-prof1,stack1,verdict1,land-gates1} + DROP-r23-{matrix-3,tL9d-prof1,mL9-gates1} + QUESTION-r23-mL9-1 + GATED-PROTOCOL/matrix_gated.sh + R21/R22 PGO TSVs + DROP-r20-memo-emit1.
