# DROP-r18-tL9-pmu1 (D21b-vs-base br pair: taken -1.06% med, br wash, overlap)

lane: r18-tL9 | base c9f8cefd vs D21b 65ad1f37 | xctrace CPU Counters branch,
tL9 -n 200, 3x3 interleave, taskpolicy -t0 -l0. 6/6 rc0, recon EXACT (non-m0:0).
raw NVME pmu/tlz/ packed + deleted same run. box load 67-110 (cycles UNREAD).

## per-rep medians (spread)
- branch: base 7.432M (1.6%) vs d21b 7.427M (0.1%) => -0.07% wash.
- taken: base 4.090M (2.9%) vs d21b 4.047M (0.3%) => -1.06% med, OVERLAP
  (base r1 3.979M low outlier; base-r1 export 2x buckets, sampling artifact?).
- cycle: -2.29% med, UNREAD (contention-loaded box, memo-pmu1 precedent).

## reads
- direction consistent with S7-skip (guard adds not-taken, skips body br) +
  codegen reshape (-216 asm); d21b spreads tight (0.1-0.3%) vs base noisy.
- NOT separated (base overlap) => no timing claim; pre-gate GREEN (no br/taken
  increase), Air prescreen decides. PMU RELEASED to memo after this pair.

## consumes
- DROP-r18-tL9-census1 (S7 100%-empty motivated D21b).
- DROP-r18-memo-pmu1 (cycles-unread precedent + L9 br baseline orientation).
- DROP-r18-memo-census4 (t4q.n hot-eval read).
