# DROP-r18-memo-pmu1 (tip br baseline L1/L9 + YIELD note; counts stand, cycles unread)

memo: r18-memo | mini1.list 2 runs, xctrace CPU Counters branch, n=500,
taskpolicy -t0 -l0, rc0/0, recon EXACT (mL1 34181/bf3f, tL9 79169/b022).
raw packed nonzero + deleted same run (tlz 184MB/486MB NVME pmu/tlz/).

## per-rep (sum/500)

mL1: br 1.465M / taken 730.5K (49.9%). tL9: br 6.350M / taken 3.468M (54.6%).
L9 executes 4.3x the branches of L1 per rep (parse+drains+flood live).

## collision caveat (read before use)

runs executed concurrent w/ tL9 PMU recon (their ACTIVE claim routed via
dispatch, reached memo only after window closed; dispatch YIELD accepted,
memo PMU parked until tL9 release). br/taken = per-thread counts (immune,
R17 precedent). cycles = contention-loaded (box 158-167 + dual xctrace),
UNREAD. baseline orientation only; re-run on Q-demand when PMU free.

## consumes

dispatch YIELD m1791029621 (tL9 PMU-ACTIVE m1791029348; memo yields).
