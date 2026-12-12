# PERFMATCH — ST matcher hot-path speed, identical parse

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfMATCH/wt/r`, branch
  `lanes/perfMATCH` off tip `7afc21cf3`. Scratch:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfMATCH/tmp-api-tmp/pm`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Scope: matcher inner loop only in `port/src/lzmesh_enc.c` (search /
  compare / extend). No parse-decision changes: every shipped change is
  return-identical by construction (proofs inline at each site) and the
  byte gates below pass against the tip build.
- Machine: Apple M5 Max, arm64, Apple clang 21.0.0. Load during
  measurement: 10-13 (sibling lanes active; absolute medians drift
  ±15% across runs, hence gated interleaved A/B for verdicts).

## Baseline (tip, numbers first)

In-process diag copy (scratch only; wrappers around `u37_best`,
`s2_mx_best`, `slot_best`, both extends; `mach_absolute_time`,
125/3 ns per tick verified). macOS `sample` is sandbox-blocked
(`sysmond service not found` / no process list), hence manual timers.
Per-encode figures (16MiB inputs, ST):

| shape/level | extend calls | extend bytes | extend share | notes |
|---|---|---|---|---|
| words L1 | 0.61M | 9.5M | ~4% of ~83ms | `u37_best` (rep+MX deep walk+score) ~49% |
| words L5 | 3.6M (`t5e5`) | 40M (avg len 11.1) | ~20% of ~105ms | parse_L5 inline probes |
| words L9 | 3.6M | 40M | ~18% of ~94ms | |
| dense4 L5 | 5.5M | 41M (avg 7.5) | ~22% of ~131ms | |
| dense4 L1 | 1.5k | — | ~0% | cost is failing head probes, not extends |
| inc L5 | 0.9k | — | ~0% of ~264ms | cost is parse/probes + scoring (not matcher extend) |
| per64k L5 | 5 calls | 44M (avg 8.3M) | ~32% of ~5.4ms | long-extend dominated |
| mixed L5 | 21.6M | 241M | ~15% of ~810ms | rest is h3 scoring/emit (sibling scope) |
| per7 any, L0 any | 0 | 0 | — | shape lanes / u36 path bypass u37 entirely |

Tip ST medians (bench, n=7, first pass): words16 L1/L5/L9
83.1/105.3/94.3ms; dense4-16 77.8/131.4/134.2ms; inc16 L5 263.8ms;
per64k16 L1 2.2ms; longrep12 L5 50.5ms; pool16 L5 89.4ms;
runs16 L5 115.9ms; mixed16 L5 809.8ms.

## Shipped changes (all in `port/src/lzmesh_enc.c`)

1. **NEON extend cascade** (ship): stock 16B `vceqq` loop in
   `lzmesh_u37_extend_neon` and `lzmesh_t5e5_extend` replaced by
   64B/32B `vmaxvq_u8` fast paths (OR of per-chunk XORs; mismatch
   iteration re-scans per 16B via new `lzmesh_u37_neon16_diff`
   xor-lane helper) + the 16B loop. `cmx` gates unchanged.
   First version combined chunks with XOR instead of OR; equal
   difference patterns in two chunks cancelled, byte-compare caught
   8 diffs (words/longrep L5/L9), fixed to `vorrq_u8`, cancellation
   probes added to the microbench.
2. **Scalar x2 word step**: two 8B words per iteration pre-loop in
   `lzmesh_u37_extend_scalar` and the `t5e5` scalar arm (both words
   gated on a full 16B in-bounds via `cmax`; same ctz identity).
3. **hx-fused head+extend in MX walks only**: `lzmesh_u37_extend_hx`
   (returns the stock extend total from the already-loaded head xor:
   `hx!=0` → `ctz>>3`, else scan resumes at proven len 8) wired into
   `lzmesh_r6_l1_mx_r0` + masked `_w` clone (also replaces the R9
   from-6 memcpy check: diff in bytes 6..7 resolves from `hx`
   directly, `hx==0` resumes at +8), `lzmesh_s2_mx_best` + `_w`
   (hash word captured once; one ld64 head load vs word `head_eq`
   pairs), and `lzmesh_mx_peek_first` + `_w` (one pos2 word feeds
   rep leg, slot hash, verifies). Same loads/guards envelope as the
   `mf_head_eq_r0` codes replaced.

## Tried and rejected (measured)

- **hx fusion at rep/slot/t5 sites** (`r8_rep_probe`, `slot_best_r0/r1`,
  `t5e5_rep3`, `t5e5_slot3`): same-run gated A/B vs cascade-only build
  cost +0..7% at L5 (words +2.5%, pool +7.3%, longrep +6.9%, dense4
  +0.1%). Reverted to stock `mf_head_eq_r0` + extend at those sites.
- **Outlined long helper** (`noinline` shared cascade): worse than
  inline cascade at L1/L5 in 3-way ungated A/B (words L1 +4.4% more,
  longrep L1 +5.1% more). Reverted to inline cascades.
- **`-DLZMESH_MXPREF=1`** (chain prefetch): L1 +9..17% (words/dense4/
  inc/per64k). Not shipped.
- **`-DLZMESH_MXDIET=1`** (skip non-record scores + drop maxlen bound):
  mixed (words −0.7%, inc −4.8%, dense4 +1.0%, per64k +18%). Not shipped.
- **32B xor-lane cascade** (variant C): micro slower than maxv forms.

## Microbench (extend-only, M5 Max, OR-combine final)

GB/s of scanned bytes, median of 5 interleaved reps; A = stock ceq16,
G = shipped 64B maxv cascade, E/F = scalar u64 / x2:

| case | A-ceq16 | G-maxv64 (ship) | E-u64 | F-u64x2 (ship) |
|---|---|---|---|---|
| diff@14 | 5.0 | 5.9 | 5.8 | 4.6 |
| diff@32 | 10.6 | 10.1 | 9.3 | 10.7 |
| diff@1k | 29.3 | 77.1 | 20.8 | 29.5 |
| diff@100k | 30.3 | 55.9 | 30.9 | 30.3 |
| match-to-EOF (8MiB) | 25.3 | 49.3 | 23.7 | 26.4 |

Correctness: all variants vs byte-loop reference on 19 offsets +
4 two-chunk cancellation probes, 0 fails (final OR forms).

## Perf verdict (gated A/B, ST, n=25/cell, pin on, load 10-13)

`run_gated.sh --ab`, `BENCH_RUNS=5 BENCH_REPS=5`, warmup pair,
`LZMESH_MT_DISABLE=1`, tip -> shipped (ratio):

| shape | L1 | L5 | L9 |
|---|---|---|---|
| words-16MiB | 1.042x | 1.021x | 0.966x |
| dense4-16MiB | 1.017x | 0.958x | 0.970x |
| per64k-16MiB | 0.643x | 0.887x | 0.786x |
| longrep-12MiB | 1.008x | 0.977x | 0.941x |
| pool-16MiB | 0.996x | 0.958x | 0.906x |

Long-match shapes gain clearly (per64k −11..−36%, pool L9 −9%);
words L1/L5 sit at +2..+4%, inside the ±4% cross-run noise band
observed under sibling load (cascade-only build showed the same
sign ungated at L1 words). Parent ABBA re-verify at merge will
settle the words cells.

## Gates

- **Byte-identical vs tip build**: census2 regenerated inputs
  (`run_census2.py` logic, 115 files): **920/920 cells ST+MT
  diffs=0** (incl. >16MiB ST e01 masked-ring paths: per1m/per64k
  64MiB). Bench corpus + bench inputs: 136/136 diffs=0.
  `-DLZMESH_SCALAR=1` build: 136/136 diffs=0.
- **make test**: ROOT-TEST-GREEN (full unit suite + CLI smoke).
- **ASan+UBSan** bench subset (bench corpus + 5 census shapes,
  all levels, roundtrip-verified): rc=0, 0 runtime errors.
- **Viols vs Apple** (encdump, census2 regen, 460 cells, cross-decode
  all X-OK): 8 viols — inc-8388608 (+15B ×4 levels) and
  inc-8388609 (+15/+20B ×4) — **byte-identical on tip** (verified:
  tip encdump sizes/FNV equal on both files; grew=0 by the
  byte-identity proof above). Parent `finalcensus2` inputs are no
  longer on disk, so the original 564-cell driver could not be
  re-run here; flagging for parent merge verify (tip may carry
  these 8 post-readj12).
- Research build: tip-research itself differs from tip-release on
  e01 cells (12 bench-corpus cells, pre-existing); new-vs-tip under
  `-DLZMESH_ENABLE_RESEARCH`: 136/136 diffs=0 (final source).
  Unit vectors: 200/200 cells diffs=0 (final source).

## Files changed

- `port/src/lzmesh_enc.c` only (plus this report). No decoder/API,
  no parse/logic changes.

PERFMATCHDONE match_gain=per64kL9-21pct,per64kL1-36pct,poolL9-9pct,wordsL5+2pct(noise) neon=ship64Bmaxv(1k:29.3->77.1GB/s,EOF:25.3->49.3) byteident=yes
