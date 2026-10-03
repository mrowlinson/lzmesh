# DROP-r19-mL9-shape1 (H9-tip -O2 -g MIXED shape: best 27 / drain 19 / :0 11 / flood ~0 / peek 5.8 / tabinit 6.6)

lane: r19-mL9 | tip 3fec8aa3 (lanes/lane-4 @abdcc25b9, H9-sink in tip).
rig: -O2 -g looper (warn 0, NVME bins), sample 12s/6000reps, bytes recon EXACT 6000/6000 m0=32708.

## shape (n=6257; % of enc; parse 76% / build 17.6% / frame 6.4%)
- 14050 u37_best call 1691 (27.0%) — BEST-CALL, biggest single leaf, OPEN family
- :0 unattributed 703 (11.2%)
- 14409 t4_drain call 523 (8.4%) + 14161 drain 471 (7.5%) + 14651 92 + 14403 81 = drain-body ~1167 (18.7%)
- 14013 memset big/small tabinit 411 (6.6%)
- 14199 slot_best h1only/r1 dispatch 362 (5.8%) — peek/slot-best
- 14276 hash_win duel 77 (1.2%)
- build-side: huf_emit 310 (5.0%) + g1_build 229 + radix_idx 131 + h3_probe 130 + huff_ord 86 + h3_split 158 + measure 66 + h3_multi 44 + rank 29 ≈ 14% enc
- YF-mark 33 (0.5%), getenv 15, malloc/madvise ~50 tails

## reads
- mixed order: best-call > drain-body > :0 > tabinit > peek > emit. text (R18) was best 23.7 / drain 18.8 / :0 16.0 / flood 11.0 / peek 10.8. SAME skeleton, new weights.
- FLOOD INVISIBLE on mixed: 0 i5_flood frames + 0 samples in flood-fn line range (vs text 11%). mixed flood = 508 calls/131k iters (half text's 262k). either genuinely cheap (tight L1 loop) or hiding in :0/14409 bucket. hunter prices via PMU pair next.
- drain-body call-line buckets = inlined body per R18 atos precedent (verified: atos returns call lines only).
- hunt stack: (1) best-call breakdown (27%, nobody priced); (2) fusion (drain 19%, Q1 filed); (3) peek/slot-best 5.8%; (4) tabinit 6.6% (P10 ACCEPT-INHERENT precedent — reprice only if cheap); (5) emit-side 14% (separate family, behind parse).
- budgets: +5 rel-pts on mL9e needs ~5% enc cut. best-call alone (27%) needs 1/5 cut; drain (19%) needs 1/4; realistic = stack of 2-3.

## consumes
- DROP-r18-tL9-shape1 (text shape; skeleton corroborated) | S35 (seed order).
