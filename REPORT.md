# fixfib — Fibonacci-word / alphabet-2 self-similar parse cost (timing Item 1)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixfib/wt/r` (`lanes/fixfib` off `f79fe76d2`). Scratch/TMPDIR: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixfib/tmp-api-tmp/` ONLY. No merge/push.
- This file replaces the merged timing REPORT at WT root in this lane branch (preserved at `f79fe76d2` and `evidence/lane-reports/timing-REPORT.md`).
- Host: Studio (arm64). All ABBA below interleaved (base/fix/Apple per round); ranges in `tmp-api-tmp/work/abba_results.txt`.

## Verdict

**Size semantics fixed on every family cell; time target (<2×) NOT met.** All fib/tm/debruijn cells now encode ≤ Apple bytes (were: fib e09 8–11× Apple, fib e05 MT 5× Apple, debruijn e09 MT +0.4% over). Census2 clean (viols=0, 5 enumerated sparse diffs all ≤Apple), `make test` green, ASan clean, scratch query identical. Residual time ratios: fib e05 ≈19–21×, fib e09 ≈29–32×, tm e05 ST ≈9.5× / e09 ST ≈8.1×, debruijn e05 ≈5.8× / e09 ≈1.8×. Partial improvements: fib e09 ST time 2.2–2.6× faster, debruijn e09 3.8× faster (ratio <2× there only), fib MT sizes corrected (e09 MT time regresses: chunked-parallel → whole-single-stream trade for size correctness, §Residual).

## Root cause (counters; fib16 = 16MiB Fibonacci word unless stated)

Hypotheses from brief tested: chain-walk explosion — **refuted** for e05/e09 (G6 single-slot cascade, no chains; L1 MX chains not on these paths). Hash aliasing — **confirmed in effect** (2-symbol alphabet → 8 distinct 3-mers / 128 distinct 7-mers; single-slot donors are nearest-pattern occurrences, extension ≤178B). e09 limits — **confirmed twice** (long-period verdict + span-store donor poisoning, below). Stitch override — **confirmed**.

### 1. MT e05 stitch misroute (size FAIL)
`R11CLS lvl=5 cls=2 mean=984 gcd=1 want=1`: sampled lags are coprime Fibonacci distances (gcd=1), mean 984 permille lands in the pool-tile stitch legs (mean∈[960,995) gcd<1MiB, and mean∈[850,995) gcd≤4096). Stitch output 169,694B vs routed-whole/Apple 33,680B (fib64: 775,494 vs 129,899). Pool tiles (gcd = tile period ≥2) and runs (gcd=256, mean871 — verified `runs8: cls=2 mean=871 gcd=256 want=1`) legitimately use the legs.

### 2. MT e09 chunked route (size FAIL)
Level-9 long-period verdict requires mean≥986 (`lzmesh_mt_long_period_info`); fib measures mean=984, gcd=1 → declines → pool_sig ineligible (32B windows have 2 distinct bytes <8) → chunked. Chunk-local parses lose the long matches: 279,876B @16M (580,687→1,068,095 base @64M class). ST whole = 33,680B = Apple.

### 3. e09 whole-parse donor poisoning (size FAIL + slow)
Token dumps (first parse of ST whole encode):
- L5 (`lzmesh_u37_parse_L5`): ntok=168,616, maxlen=178; rep chain len55–178 @dist55/89 (e.g. `TOK8 pos=285 len=178 dist=89`). Slot query log: `pos=14 tier=7 q=1 dist=13 len=18`.
- L9 (`lzmesh_u37_parse` i5): ntok=1,869,924, maxlen=16; len5–16 @dist5/8 forever (e.g. `TOK2 pos=13 len=10 dist=5`, donor q=8).

Counters per parse: L9 i5span=14,907,288 positions, extends=3,739,850 calls/45,676,708B, best queries=1,869,926. L5: span inserts (g6_store_ng)=16,608,553, extends (t5e5)=337,233, visits store=168,663.

Mechanism: L9 span h1 stores (catchup/main8) overwrite the slot's same-head donor with the nearest occurrence. On the Fibonacci word the nearest same-7-mer donor extends ≤16B; the older donor at the Fibonacci-distance occurrence extends 18B+ and seeds the dist-55/89 rep chain L5 takes. L5's K2 queue delays its span flush past the next query (donor pos1 survives at pos14 → len18@13), so L5 tokens == Apple size. Decisive experiment (scratch env-gate, reverted): disabling L9 span inserts → fib16 e09 ST 356,206→33,680B, 86→11.9ms. T4 drain-delay variant (drain-except-last): no size change (rejected). L5 span-off / L5 same-head-skip: fib e05 size 53,285 > Apple (rejected — L5 delay already correct).

### 4. e05 ST residual cost (no size bug; time only)
Phase timers (per build, fib16 e05 ST): parse ≈17.4ms + split/emit/arms ≈7.1ms of ≈24.5ms encode. Span inserts ≈16.6M cost only ≈3ms/parse (span-off ablation: 24.1→18.3ms, size breaks). Extends are NEON (64B blocks) and few (337K). Remainder is per-token loop + split/emit over 168,616 tokens (~140ns/token vs Apple ~7ns/token at equal output size). No gated-safe byte-identical speedup found in scope; L5-side experiments (span-off, same-head skip) break fib size. Reported honestly as residual.

## Fix (all in `port/src/lzmesh_enc.c`, +109/−4, commit `f0f23b4f5`)

1. **Stitch legs gate** (`lzmesh_encode_dispatch`): both cls=2 stitch legs require `gcd_d >= 2u`. Coprime-lag self-similar inputs (gcd==1) stay routed whole; pool tiles/runs unchanged.
2. **e09 coprime whole route** (`lzmesh_mt_geometry2`, after pool-signature leg): `level==9 && mean∈[960,995) && gcd==1` → cls=2, return `n` (whole). Dispatch stitch legs are level≠9-only, so e09 stays whole. Fragment pools (gcd≥2, cls7/9 above) unaffected.
3. **Oldest-same-head h1 span keep** (`lzmesh_i5_span` sites): at `size≥2MiB` under a per-parse dense-small-alphabet gate, span h1 store skips when the slot occupant's 7B head equals the inserting head (keep oldest same-head donor; combined with existing rule5 skip-on-differing-head, span h1 claims empty slots only). Sites: `lzmesh_i5_span_main8_loop` (both unroll branches + tail) and qbr gm/tail legs. Landing stores (`lzmesh_i5_direct`) unchanged. Gate: set at `lzmesh_u37_parse` entry (level 9, ≥2MiB): ≤8 distinct bytes over 4096 strided probes (`lzmesh_fixfib_small_alphabet`, TLS `lzmesh_span_oldest_ok`, read once per span call). Enables: fib/tm/debruijn-cycle/zero/per7-class + sparse (see census diffs). Disables: runs/words/pool/longrep/mixed/sparse-text classes (tip bytes restored — verified pool16/runs16 byte-identical sizes vs base).

Rejected variants (scratch experiments, not landed): L5 span-off, L5 same-head skip (fib size break), L9 drain-delay E5 (no effect), L9 full span-skip E6 (fib 10.9ms but tm 706,299 > Apple 706,257), L9 h1-only-stores E7 (slower + tm break).

## Gates

### 1. census2 (adapted ROOT→scratch, batch_driver built from WT; levels e00/e01/e05/e09 --full)
- Fix: **cells=564 lines (560 unique; gen-inc-16777216 duplicated in manifest), viols=0 dualfail=0 fullfail=0.**
- Plen diffs vs tip baseline (`f79fe76d2` driver, same manifest): **5 cells**, all `gen-sparse-* e09`, all ≤ Apple:
  - sparse-16777216 e09: base 110725 → fix 110770 (Apple 110891, −121)
  - sparse-8388609 e09: 55325 → 55358 (Apple 55411, −53)
  - sparse-4194304 e09: 27441 → 27439 (Apple 27476, −37)
  - sparse-8388607 e09: 55381 → 55438 (Apple 55475, −37)
  - sparse-8388608 e09: 55020 → 55051 (Apple 55065, −14)
- Sparse probes see ≤8 distinct bytes (≈1 + ~4 nonzero hits per 4096 probes) so the gate enables there; diffs are ≤+57B and stay under Apple. Baseline viols=0.

### 2. Family ABBA (this lane harness; 5 rounds × interleaved base/fix/Apple×2/fix/base, medians; Studio)
Before-medians corroborate timing REPORT Item 1 (e.g. fib64 e09 ST base 441ms vs REPORT 436ms; fib16 e05 ST 28.1 vs 26.1). My de Bruijn generator (byte values 0–3) differs from timing lane's encoding (Apple 16M e05: mine 1,152,263 vs REPORT 1,080,810) — before/after internally consistent.

| cell | base ms (ratio) | fix ms (ratio) | Apple ms | plen base→fix (Apple) |
|---|---|---|---|---|
| fib4 e05 ST | 6.17 (18.8×) | 6.12 (18.6×) | 0.33 | 9364→9364 (9364) |
| fib4 e05 MT | 6.15 (18.6×) | 6.03 (18.2×) | 0.33 | 9364→9364 |
| fib4 e09 ST | 26.69 (75.2×) | 10.31 (29.1×) | 0.35 | 90097→9364 |
| fib4 e09 MT | 27.35 (73.2×) | 10.87 (29.1×) | 0.37 | 90097→9364 |
| fib16 e05 ST | 28.08 (19.5×) | 27.78 (19.3×) | 1.44 | 33680→33680 |
| fib16 e05 MT | 58.17 (42.2×) | 27.88 (20.2×) | 1.38 | 169694→33680 |
| fib16 e09 ST | 95.71 (64.9×) | 43.95 (29.8×) | 1.47 | 356206→33680 |
| fib16 e09 MT | 29.02 (19.8×) | 45.51 (31.0×) | 1.47 | 279876→33680 |
| fib64 e05 ST | 111.31 (20.6×) | 112.15 (20.8×) | 5.40 | 129899→129899 |
| fib64 e05 MT | 213.69 (38.4×) | 111.70 (20.1×) | 5.56 | 775494→129899 |
| fib64 e09 ST | 441.21 (81.7×) | 173.16 (32.1×) | 5.40 | 1424566→129899 |
| fib64 e09 MT | 89.95 (16.9×) | 162.58 (30.6×) | 5.32 | 1068095→129899 |
| tm16 e05 ST | 107.44 (9.7×) | 105.48 (9.5×) | 11.06 | 706257→706257 |
| tm16 e05 MT | 23.00 (2.1×) | 22.62 (2.1×) | 10.71 | 668115→668115 (706257) |
| tm16 e09 ST | 113.72 (10.7×) | 85.72 (8.1×) | 10.63 | 706257→354662 |
| tm16 e09 MT | 30.64 (2.8×) | 27.81 (2.6×) | 10.92 | 709727→362411 |
| deb16 e05 ST | 135.30 (5.8×) | 134.29 (5.8×) | 23.30 | 1139397→1139397 (1152263) |
| deb16 e05 MT | 141.10 (5.8×) | 139.79 (5.8×) | 24.16 | ″ |
| deb16 e09 ST | 169.64 (7.1×) | 45.06 (1.9×) | 23.80 | 1102395→4973 (1108629) |
| deb16 e09 MT | 177.82 (6.8×) | 45.02 (1.7×) | 26.20 | ″ |

Notes: tm16 e09 MT base plen 709,727 > Apple 706,257 (pre-existing +0.5% — timing REPORT noted ~0.4% class); fix 362,411 < Apple. Ranges: round spreads tight (Apple fib64 e09 rounds within ±5%); full rounds in `work/abba_results.txt` medians only — raw per-round ns in harness stdout retained in scratch session log.

### 3. `make test` + ASan
- `make test BUILDDIR=scratch`: **ROOT-TEST-GREEN** (port unit suite + CLI smoke).
- ASan (`-fsanitize=address` harness, fix build): fib16/tm16/debruijn16/runs16 × e05/e09 × ST/MT spots — no reports, plens match release build.

### 4. RAM / query
- `lzmesh_encode_scratch_size_ex` probe (n∈{256K,4M,8M,16M,64M} × e01/e05/e09 × w∈{0,8}, 30 cells): **identical** base vs fix. No new allocations (gate is a 256B stack probe array + TLS int per parse).
- Worker determinism spot (`port_cli_fix`, workers 1/2/4/8): fib16 e05/e09, tm16 e09, debruijn16 e09 sha256 unanimous per cell; roundtrip `enc|dec` byte-equal (fib16, debruijn16 e09).

## Residual

- fib time ratios remain 19–32× (target <2× unattainable in gated scope): e05 cost is per-token parse+emit over 168K tokens (identical tokens/sizes to Apple already at e05 ST); e09 now takes the same tokens but L9 parse+span work remains ~30× Apple. Closing this needs parse-loop/emit restructuring (byte-identical micro-work rejected variants show donor policy is load-bearing) — recommend a dedicated perf lane, not a gated fix.
- fib e09 MT time regresses vs base (29.0→45.5ms @16M, 90→163ms @64M): base was chunked-parallel but 8–11× oversize (size FAIL); fix routes whole-stream single-thread for correctness. A parallel whole-token stitch with whole-identical tokens would recover MT time but changes bytes per chunk boundary — census-gated follow-up if wanted.
- tm e05 (9.5× ST) and debruijn e05 (5.8×) unchanged (L5 path untouched; L5 span experiments broke fib size).
- Ship-candidate assessment per brief (≥5× improvement + clean census): census is clean and sizes are fixed everywhere; time improvement ≥5× holds only on debruijn e09 size (222×) / time (3.8×) and fib e09/fib MT sizes (5–11×). Median fib time ratio ≈28×→≈25×. **Not a clean ≥5× time ship candidate — size-correctness fix with partial time wins; owner decides.**

## Reproduction (scratch)

```
W=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixfib/tmp-api-tmp/work
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $W/harness_base $W/harness.c <tip enc/dec> -ldl -lpthread
cc -O2 -std=c11 -Wall -Wextra -Iport/include -o $W/harness_fix $W/harness.c port/src/lzmesh_enc.c port/src/lzmesh_dec.c -ldl -lpthread
python3 $W/gen.py fib 16 $W/fib16.bin   # (tm/debruijn likewise)
python3 $W/abba.py                      # family ABBA table above
python3 /Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixfib/tmp-api-tmp/census2/run_census2_fix.py
make test BUILDDIR=/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fixfib/tmp-api-tmp/build-fix
```
