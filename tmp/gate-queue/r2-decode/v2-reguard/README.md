# V2: re-guard loop (on V1)

File: lzmesh_dec.c (md5 dcfcb8832355526a13479aca8427e1a4).
Diffs: v2-vs-v1.diff (delta, 6 sites) + v2-vs-base.diff (cumulative).
One file, dec-only.

## Design

V1's single guard-once prefix is bit-leg-capped on L0 (budget assumes
10 bits/sym; L0 consumes 4.2-5.3): text-L0 ran 58% of main syms (151624)
through the 5-branch checked tail. V2 wraps both round phases in a
re-guard loop: each phase proves a FRESH guard-once prefix from current
bpos (budget monotone in start => re-guard still sufficient), runs u32
rounds, WB8, repeats while >=8 symbols provable. Lane alignment holds
every phase (i stays %8==0); i strictly grows => terminates; npre
capped by remaining => no overshoot. FAIL exits unchanged (WB8+sync,
same symbol/index).

## Prescreen (local, load-robust)

- Build: 0 warnings. Units: 1076 PASS default + 1076 PASS scalar, fail=0.
- Smoke base-vs-V2: 1088 cells, buckets {}, PASS (tmp/r2decode/pre-v2-smoke/).
- FULL base-vs-V2 (seeds 0..16, e00,e01,e05,e09): 12784 cells, buckets {},
  PASS (tmp/r2decode/pre-v2-full/summary.json). NEW=0 FIXED=0.
- FAIL-parity fuzz: 482/482 identical rc+bytes (tmp/r2decode/failparity-v2.tsv).
- Census: text-L0 main tail 151624 -> 8 syms (99.997% rounds, 65 phases);
  mixed-L0 tail 60864 -> 8; L1/L5/L9 splits bit-identical to V1/base.

## PMU (local xctrace, decode-only looper, text-256k L0 x300, r1..3)

V1 -> V2 (retired spreads <=0.2%):

- branch retired: 5.221e8 -> 1.182e8 = -77.4% (-1.35M branches/decode;
  151616 tail syms x ~8.9 branches/sym — mechanism-confirmed).
- taken: 2.469e8 -> 2.505e7 = -89.9%.
- ld_uop_spec: 4.311e8 -> 2.555e8 = -40.7% (-585k loads/decode).
- st_uop_spec: 2.287e8 -> 9.223e7 = -59.7% (stack bpos round-trips gone).
- cycles: ~4.1e8 -> ~2.0e8 = -51% (corroboration only, NOT a timing claim).
- l1d miss: overlap/noise, tiny absolutes — no claim.
- Method/cells: tmp/r2decode/run_pmu_l0.sh + pmu-l0/cells.csv.

## Ask of gate lane

Air matrix-gated base-vs-V2 ALL decode cells (FULL-V2 PASS confirmed
locally, summary in tmp/r2decode/pre-v2-full/). Expect: large L0 dec
win (volume -77% branches); L1/L5/L9 dec == V1 (identical code path there).
Ship V2 if green (contains V1); V1 is the fallback.
