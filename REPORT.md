# ENCFUZZ2 — structure-aware encoder fuzz (ASan+UBSan) + decoder coverage quantification

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/encfuzz2/wt/r`, branch
  `lanes/encfuzz2` off `2e243bed8`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/encfuzz2/tmp-api-tmp/` only.
- Items: Opus R2 item 1 (encoder fuzz on new routes: cls=8 far-repeat,
  stitch gcd gate, keep-best bands, fixfib span-oldest, loose-span) and
  item 16 (decoder fuzz coverage quantification).

## Item 1 — encoder fuzz: 1 real bug found + fixed, then CLEAN

### Harness

- New `port/fuzz/lzmesh_enc_harness.c` (committed): generator
  prefix(rand) + block(L) + filler(D) + block(L)×k; every encode
  roundtrip-checked (our decode == input; caller-scratch + strict
  decode every 3rd cell; Apple libcompression decode == input every
  5th cell). Workers {1,8} via `LZMESH_MT_WORKERS` set per cell.
  Seeds exclude worker count, so w1/w8 pairs share content.
- Build: clang `-O1 -fsanitize=address,undefined
  -fno-sanitize-recover=all`, codec sources `lzmesh_enc.c` +
  `lzmesh_dec.c`.

### Sweep grid (390 cells/seed)

Window constants read from code first: `LZMESH_MT_THRESHOLD` 8MiB,
`CHUNK_MIN` 2MiB, `CHUNK_MAX` 4MiB, `SNAP` 256KiB, prime max 4MiB,
RAM9 span 64KiB / loose 4MiB, stream window [256KiB, 32MiB], parsegap
bands [20KiB, 256KiB) and [256KiB, 2MiB).

| family | grid | cells |
|---|---|---|
| A D×k×L factorial | D ∈ {2MiB∓1, 4MiB∓1, 8MiB∓1}, k ∈ {2,3,4}, L ∈ {256, 4KiB, 64KiB}, filler random, e05, workers {1,8} | 162 |
| B filler×level OFAT | bases (D=2MiB,k=3,L=4KiB) and (D=8MiB,k=2,L=64KiB); fillers {random, sa2, sa4, per7, per251}; levels {e01,e05,e09}; workers {1,8} | 60 |
| C total-n boundaries | n ∈ {256KiB∓1, 2MiB∓1, 4MiB∓1, 8MiB∓1}, fillers {random, sa4}, levels {e01,e09}, workers {1,8} | 96 |
| D small-band edges | n ∈ {20KiB∓1, 64KiB∓1}, levels {e01,e05,e09}, fillers {random, sa2}, workers {1,8} | 72 |

### Finding (pre-fix): heap-buffer-overflow WRITE in `lzmesh_h3_multi`

- Seed 16, cell B-211 (per251 filler, e01, D=8MiB base): ASan
  heap-buffer-overflow, WRITE size 1, 0 bytes after a 132176-byte
  region; frames `lzmesh_h3_multi` ← `lzmesh_wa103_emit_score_work`
  ← `lzmesh_wa103_score` ← `lzmesh_u37_build`. Deterministic
  single-cell repro via `enc_harness one ... B`.
- Root cause: loop 1 (`dst==NULL` measure) accounts `fo+10` bytes
  per COMP block; loop 2 accepts the Huffman emit at
  `hsz <= fo+11` (exactall +1 acceptance). When the Huffman block
  is last, `s == need` at the final `dst[s++] = TAG_END` write
  (need = outpos+1 reserves exactly the END byte), so the END
  write lands 1 byte past the exact-size `esc` buffer
  (`malloc(meas)` in `lzmesh_wa103_emit_score_work`). In release
  builds the byte corrupted heap slack and the post-write
  `s <= need` check declined the candidate anyway.
- Fix (`e830d41ea`, `port/src/lzmesh_enc.c`): guard `s >= need`
  before the END write → decline. Bytes identical to pre-fix
  release on the repro cell (plen 133164, FNV-1a
  `a6adfc21e38402df` before and after).
- Regression test `port/tests/unit/test_encfuzz2_huf_end.c`
  regenerates the cell byte-for-byte: aborts pre-fix under ASan,
  passes post-fix (release + ASan). Runs in `make test` (wildcard).
  Reproducer size: single generated cell, **8,650,752 B** input
  (64KiB prefix + 64KiB block + 8MiB per251 filler + block×2),
  encoded plen 133164.
- Continuation re-verification of `e830d41ea` (own rerun): ASan
  regression build against a `2e243bed8` worktree aborts with the
  identical signature (heap-buffer-overflow WRITE size 1, 0 bytes
  after the 132176-byte region, `lzmesh_h3_multi` ←
  `lzmesh_wa103_emit_score_work` ← `lzmesh_wa103_score` ←
  `lzmesh_u37_build`); the same build against HEAD passes
  (5 pass 0 fail). Release harness `one` on the cell gives
  identical plen/FNV-1a pre- and post-fix (133164 /
  `a6adfc21e38402df`). (Scratch `round16.log/tsv` hold the
  post-fix rerun: 390 cells OK.)

### Post-fix campaign (final numbers)

- 52 seeds × 390 cells = **20,280 encodes**, fails **0**
  (roundtrip ours + Apple-subset), CPU **2440.6 s = 40.7 CPU-min**
  (requirement ≥30 CPU-min), wall parallel ×6.
  (Pre-fix campaign for reference: 51/52 rounds complete, 19,890
  cells, 2278.8 CPU-s, round 16 crashed at cell 211.)
- Worker invariance: 10,140 w1/w8 pairs, **0 mismatches**
  (plen + FNV-1a identical).
- Apple-decode subset: 4,056 cells (every 5th), all memcmp-equal.
- 256MiB parity cell (n=256MiB, D=8MiB, L=64KiB, k=4, random
  filler, e05, workers 8): release == assert-build (`-UNDEBUG`,
  no assert fires) == ASan+UBSan build — plen 268201648,
  FNV-1a `1a200582ef58a478`, roundtrip + Apple decode OK on all
  three.

### Bitfield/shift/pack audit since `1e1860c19`

`git diff 1e1860c19..HEAD -- port/src` (pre-fix tree): **no new
bitfield declarations, no new pack field writes.** Added shift
sites, each proven safe (no asserts needed):

| site | proof |
|---|---|
| `(2u<<20)`, `(20u<<10)`, `(256u<<10)` size gates | compile-time constants |
| `src_size>>3`, `src_size/40` in keep-best caps | unsigned right shift; `cap = n+n/8+4096` cannot wrap 64-bit `size_t` at n ≤ DS_MAX |
| `tsize <<= 1` (far-repeat table sizing) | loop guard `tsize < 1MiB` bounds result ≤ 2MiB |
| `1ull << (by & 63u)`, `by >> 6` (distinct-byte masks) | shift masked < 64; `by` is `uint8_t` |
| `(key >> 32) ^ key` (slot hash) | `uint64_t`, shift 32 < 64 |
| `(uint32_t)pos` narrowing in far-repeat | only caller chain dispatch→geometry2 runs under `src_size ≤ DS_MAX` (0x7FFFFFFF) gate; `pos < n` fits |
| `return (unsigned)v` (mxdeep, research-only) | `v<0` clamped to `MXDEEP_N` above; int→unsigned conversion defined |
| `_Atomic` once-init replacements (edges) | no shifts; TSan lane already gated |

New-route coverage: cls=8 (family A/B D=8MiB cells), gcd gate
(odd D values give coprime lags; family B periodic fillers),
keep-best bands (families C/D at 20KiB/256KiB/2MiB edges),
fixfib (sa2/sa4 e09 at ≥2MiB, family B), loose-span (e01
<2MiB cells, family C/D).

## Item 16 — decoder coverage: 66.82% → 76.92% branches (below 90%)

- Corpus regenerated in-scratch (fuzzdec lane scratch deleted):
  53 valid streams (9 shapes × 5 sizes × rotating levels +
  3 large shapes × 4 levels) via release `port_cli`, plus
  per-stream truncations {1B, 2B, ⅓, ½, len−1} and 6 seeded
  byte-flip mutations → **636 files**.
- Replay driver (scratch `dec_replay.c`): fuzzdec harness
  sequence per file (decoded_size; decode NULL/scratch/strict at
  full/half/1/0 caps; derived truncations) + API entry-guard
  edge calls (NULL/oversize/overlap rejections; final replay
  also calls `lzmesh_decode_scratch_size()`). Profile build:
  clang `-fprofile-instr-generate -fcoverage-mapping`; merged
  with `llvm-profdata`, measured with `llvm-cov report`
  (Xcode toolchain; no Homebrew LLVM present — `command -v
  llvm-cov` empty, `/opt/homebrew/opt/llvm` absent; install would
  need owner approval, not attempted).
- There is no streaming decode TU (decode is buffer-only per
  `lzmesh.h`; streaming exists for encode only), so coverage
  target is `lzmesh_dec.c` alone: **2682 branches, 64 functions**.

| stage | branches | lines | regions |
|---|---|---|---|
| seed corpus replay | 66.82% (1792/2682) | 88.56% | 73.08% |
| + trace-pc-guard feedback round 1 | 73.79% | 93.45% | 77.80% |
| + API edge calls in replay | 74.20% | 93.93% | 77.95% |
| + feedback round 2 (enriched seed) | 76.92% (2063/2682) | 94.46% | 80.37% |

Continuation re-measurement (fresh `-O1 -fprofile-instr-generate`
build, seed+round1+edges replay): 74.16% (1989/2682), lines
93.93%, regions 77.95% — lines/regions identical to the stage-3
row, one branch below its 74.20%. Final row replays all 2745
files (636 seed + 954 round-1 finds + 1155 round-2 finds); its
replay driver also calls `lzmesh_decode_scratch_size()`, so all
64 decoder functions execute (branches unchanged: 2063/2682).

- Feedback driver (scratch `dec_fuzz_feedback.c`): standalone
  trace-pc-guard mutational loop (libFuzzer unlinkable on host
  clang, as in fuzzdec), ASan+UBSan, mutations = byte/bit flips,
  truncation, splice, block copy, interesting-bytes; keeps
  inputs hitting new guards.
- Round 1: 6 workers × 330 CPU-s = **1980 CPU-s = 33.0 CPU-min**
  (≥30 required), **379,388 execs**, 954 new-coverage inputs
  saved (+83 from smoke), **0 sanitizer reports**.
- Round 2: seeded with seed+round-1 corpus (1673 files),
  6 × 330 CPU-s = **1980 CPU-s = 33.0 CPU-min** (threshold rule:
  seed replay <90% → guided rerun ≥30 CPU-min; rounds 1 and 2
  each deliver 33.0), **282,851 execs**, 1155 new-coverage
  inputs saved, **0 sanitizer reports**. Combined feedback:
  662,239 execs / 66.0 CPU-min, still 0 reports.
- Residual missed branches (619 of 2682) concentrate in deep
  Huffman/replay reject paths (`lz_u6h_unchecked_budget`,
  `lz_u3_replay` per llvm-cov export) plus defensive entry
  guards unreachable via the public API on 64-bit (e.g.
  decoded_size total-overflow saturation: with the DS_MAX entry
  gate the sum cannot wrap `size_t`). Final branch coverage
  **76.92%** remains **below 90%** after two feedback rounds
  (+10.10 pts over seed replay; round 2 alone +2.76 pts /
  +74 branches over the seed+round1+edges replay); the delta is
  reported honestly rather than chased with unreachable-input
  crafting. Zero sanitizer reports in all decoder runs.

## Gates

- Census2-subset (fix gate): every 4th row of finalcensus2
  (141 of 564 cells) re-encoded post-fix via release `port_cli`
  vs tip `results.tsv`: **diffs 0, viols 0, breaks 0** (roundtrip
  checked per cell). Re-run in continuation against the settled
  564-cell `results.tsv` with a freshly built HEAD `port_cli`:
  identical result (`subset=141 diffs=0 viols=0 breaks=0`).
- `make test` (BUILDDIR in scratch): **ROOT-TEST-GREEN**
  (includes new `test_encfuzz2_huf_end`). Re-run in continuation
  on the final tree: ROOT-TEST-GREEN.
- ASan spot: regression test + 256MiB cell + full campaigns
  above, all clean post-fix. Continuation additionally verified
  the pre-fix abort / post-fix pass pair from a `2e243bed8`
  worktree (see Finding).

## Commits

- `e830d41ea` encfuzz2: fix + harness + regression test (above).
- This REPORT (final: item-16 round-2 coverage measured at
  76.92% branches, fix re-verified pre/post from a `2e243bed8`
  worktree, gates re-run green).

No merge/push.
