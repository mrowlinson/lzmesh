# PERFDEC2 — decoder speed vs Apple (numbers first)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfDEC2/wt/r`, branch
  `lanes/perfDEC2` off `7afc21cf3`. Scratch: lane `tmp-api-tmp` only.
- Machine: Apple M5 Max, 18 cores. Load avg 8.5–15 during all runs
  (sibling lanes) — all comparisons ABBA-interleaved in one process
  (own `bench_dec`: port dec vs Apple dec on identical streams, both
  stream sources, alternating order, medians) unless noted. Per-cell
  noise ±10–20% under this load; level/aggregate sums are the signal.
- Gates: census2 564 cells byte-identical (below), `make test` green,
  ASan+UBSan subset + mutation clean. No encoder changes
  (diff = `port/src/lzmesh_dec.c` only).

## Baseline vs Apple (1MiB census shapes x L0/1/5/9 x both enc sources, ABBA n=9)

- Median-sum ratio port/apple = **1.013 overall**, but level-split is
  the story: **L0 = 1.31**, L1 = 0.99, L5 = 0.91, L9 = 0.86.
- Worst cells (port slower): words L1 **1.88–2.00x**, words L5 1.68–1.74x,
  words L9 1.51–1.53x, words/mixed/per7/dense4/runs/sparse L0 1.16–1.50x.
- Port already much faster where matches are long: per7/runs/zero at
  L1+ ratio 0.05–0.20 (Apple decodes those streams token-by-token;
  port rides exponential memcpy / wide stores). inc (RAW) ≈ 1.00.

## Profile (phase timers on a scratch copy; 200 decodes/cell)

- Words L0: fetch (Huffman) 96.7ms vs replay 3.6ms — **Huffman-bound**.
  Words L1: fetch 24.3ms vs replay 194.7ms — **replay-bound (~85%)**.
  Words L9: fetch 23.0ms vs replay 115.5ms. Dense4 L0 fetch-bound;
  mixed L9 replay-bound (fetch 12.3ms vs replay 53.8ms).
- Huffman internals (words L0, 200 dec): main symbol decode 81.0ms of
  82.8ms fetch; meta header+build 0.2ms, meta decode 0.3ms, main table
  fill+scatter 1.0ms. DEC4 rounds cover **99.9%** of main symbols
  (checked tail 1,600 of 209.7M); DEC4 rate ≈ 1.35 cycles/symbol.
- Replay internals (token census, words L1: 115,875 tok/decode):
  lit_f=0 99.9%, sel>=4 ~100%, match take mostly 6–17, d>=take 99%,
  d<16 11%. Per-token cost ≈ 28 cycles (~84 insns incl. slot legs):
  instruction-bound, not branch/memory-bound (objdump: replay is a
  ~35KB multi-leg body; relaxed-group rk loop already unrolled by
  the compiler — explicit unroll measured neutral, see dead ends).

## Shipped (2 changes, `port/src/lzmesh_dec.c` only)

1. **DEC4 symbol-major interleave** (Huffman main rounds): all 8 lanes'
   sym1, then sym2, … (was lane-major: 4 syms of lane 0, then lane 1…).
   Per-lane words/shifts in `w40..w47/s40..s47` (new `LZ_U6H_D4A/B`),
   so the 8 table loads per symbol row are independent. Same ld64
   windows, table entries, cursors, and the margin-8
   `unchecked_budget` guard unchanged — only scheduling order.
   Fetch-heavy cells gain 5–13% (below).
2. **Fast-loop primary margin M72/K16 → M40/K8** (strict + relaxed
   primary attempts; eq replay keeps M72/K16, tier-2 keeps M16/K3):
   refresh every 8 groups instead of 16, dies at 40B lane remainder
   instead of 72B, so strict groups cover more of the suffix tail.
   Proof (updated in-tree): prior advance ≤7 groups×31b=217b ⇒
   byte ≤ orig+28; ld64 window 36 ≤ 40 ≤ lane_cby. Same refresh
   checks; unchecked windows only under the proven budget (CCD-U1/U2
   shape). Corrupt-stream checks untouched (C13/C16/dist/lit bounds,
   checked tails, budget guard all verbatim).

No bounds check was removed anywhere. DEC4 budget guard, checked
Huffman tail, suffix checked windows, and all replay FAIL legs are
byte-verbatim; the two changes only reorder independent loads and
shrink a proven margin budget.

## Final ABBA (base vs new, -O2 ship flags, 2 runs x n=15 merged, vs Apple in-process)

- Overall ratio-to-Apple (1MiB shapes, both sources): **1.0715 → 1.0335**
  (**+3.5%** gap closure). By level (port median-sum): **L0 +6.7%**
  (ratio 1.311→1.283), **L1 +4.3%** (1.081→1.050), **L5 −2.1%**
  (noise; ratio 0.932→0.907), **L9 +8.7%** (0.953→0.899).
- Fetch-bound L0 cells: dense4 +10.5/+11.5%, per7 +9.6/+12.7%,
  words-apple-src +8.5% (DEC4 interleave).
- Replay-bound words L1/L9 cells: within noise (L1 −2%, L9 −12..−16%
  this run; loop-timing showed −2..−4% — treat as ~0, see dead ends).
- Large shapes (loop timing, interleaved ×5, -O2): words-16MiB e05
  10.20→10.22ms (−0.3%), e01 10.57→10.84ms (−2.5%), words-64MiB e05
  79.3→80.8ms (−1.8%), per1m-16MiB e05 0.403→0.394ms (+2.2%) — all
  within ±3% noise; gains are cache-resident-size effects only.

## Dead ends (measured, not shipped)

- `restrict` on Huffman substream out/lanes: ±3–5% noise, fetch cells
  mixed (−3% words L0, +5% dense4 L0). Dropped.
- DEC4 ×2 unroll (64 syms/iter): prototype incorrect (byte mismatch),
  dropped.
- Explicit relaxed-group unroll (8 explicit slots vs rk loop):
  neutral-to-worse (+0..+4%); compiler already unrolls. Dropped.
- Margin M24/K4: neutral vs M40/K8 (±2%). Dropped (kept M40/K8).
- Token-field LUT / wide lit store: analyzed, not attempted — a wide
  lit store past `take` is unsafe in general (the following match may
  read the overwritten positions as pattern history); token LUT saves
  ~3 extract ops/token against an extra dependent load. Skip.
- `-O3` vs `-O2` (subset ratio-of-ratios 1.245 vs 1.258): noise.
  Ship flags unchanged.
- Residual replay gap (words L1 still ~1.9x Apple): the grouped/single
  slot machinery costs ~2x Apple's per-token instructions on
  token-dense streams. Closing it needs a compact branchless replay
  rewrite — out of scope here (risk to corrupt-stream FAIL precedence
  is high; census3 is fuzzing this decoder concurrently).

## MT parallel decode: NO-GO (implemented, measured, removed)

Framing has **no chunk markers**; encoder chunk boundaries are
decoder-side guesses (cumulative-ds multiples). Prototype built and
measured (then deleted from the tree; no threading ships):

- Snapshot-parallel ideal (history pre-filled from a sequential
  decode, chunks at guessed cuts, threads): words-16MiB e05
  9.88ms → 1.59ms (**6.2x**, thread-create included). But verify
  **FAILs** on Apple-16MiB (36 wrong bytes: cross-cut match in seg4)
  and words-64MiB (5 wrong bytes + transient wide-store race:
  a segment reads neighbor bytes a concurrent thread has written
  wide past its logical position).
- Speculative attempt + dependency tracking (new-dist reads before
  segment start; rep reads of non-local slots) + in-order sequential
  redo of dependent segments (provenance-resolved recents): output
  correct by construction, but **every segment >0 is dependent** on
  port MT streams (prime matches at chunk starts — the encoder
  primes up to a full chunk back, P≤chunk; e05/e09 words-16MiB dep=1
  in all 7 non-zero segments) and e00/e01 attempts abort on the
  first block (REPEAT-mode generic leg). Result: **2.1x slower than
  sequential** on words-16MiB e05 (wasted attempt + full redo).
  Per1m-16MiB has no cuts at all (whole-stream route, 19 blocks).
- Pipelined variant (attempt only with finalized history) serializes
  attempts by construction — no parallelism left to gain.

Format does not guarantee segment independence (prime/cross-chunk
distances are encoder policy, not framing), and the safe speculative
scheme never pays. **mtdec=nogo.**

## Gates

- `make test` (root, -O2): **ROOT-TEST-GREEN** (1481 unit PASS +
  CLI smoke).
- Census2 (own regenerated inputs, seed-identical generators;
  141 rows = 116 gen + 25 unit vectors, ×4 levels = **564 cells**):
  `batch_driver dual --full` with new decoder: **viols 0, dualfail 0,
  fullfail 0**, breaks 0.
- Base-vs-new decoder compare (dual-lib harness, base dec prefixed
  `bz_` vs new dec, same process): **1128 decodes** (564 cells ×
  port-stream + Apple-stream) — return values, output bytes, and
  `decoded_size` **identical on every cell** (exact-cap dst).
- ASan+UBSan (`-fsanitize=address,undefined -fno-sanitize-recover=all`):
  census subset 12 rows × 4 levels = 48 cells --full clean, 0 sanitizer
  reports; mutation fuzz 2,460 mutated decodes (byte flips /
  truncations / extensions on words-1MiB e01/e05, dense4-1MiB e00,
  words-16MiB e05 streams) clean, no aborts.

PERFDEC2DONE dec_gain=L0+7%(dense4/per7+10-13%) L1+4% L5~0% L9+9%(words~0%) overall+3.5% mtdec=nogo identical=yes
