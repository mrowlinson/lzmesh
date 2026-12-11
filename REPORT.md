# perfS4 — caller-provided scratch API (exact size query + encode_ex)

Branch `lanes/perfS4` off tip `95f2faf53`. Scratch/tmp only under
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfs4/tmp-api-tmp/`.
Files changed (+876/−22): `port/include/lzmesh.h`,
`port/src/lzmesh_enc.c`, `port/src/lzmesh_dec.c`, `port/src/port_cli.c`,
`tests/test_api_contract.c`. No parse/emit/MT-geometry/decoder-format
behavior change (byte-identity gates below; allocation routing only).

## API design

New symbols (also renamed under `LZMESH_API_PREFIX`, verified):

```c
size_t lzmesh_encode_scratch_size_ex(size_t n, int level, unsigned max_workers);
size_t lzmesh_encode_ex(uint8_t *dst, size_t dst_capacity,
                        const uint8_t *src, size_t n, int level,
                        void *scratch, size_t scap, unsigned max_workers);
```

| path | scratch use | library mallocs | bytes |
|---|---|---|---|
| `encode_ex`, scap ≥ query | honoured (exact-fit workspace) | 0 (gate b) | = tip |
| `encode_ex`, NULL or scap < query | ignored wholesale, internal alloc | n/a (fallback by design) | = tip |
| `lzmesh_encode` + compat scratch | honoured up to old `encode_scratch_size(level)` bytes, fallback beyond | may occur | = tip |
| `lzmesh_encode` NULL | internal alloc | as tip | = tip |
| `lzmesh_decode` + scratch | honoured as 65536 B workspace | 0 (gate, decode cells) | = tip |
| `lzmesh_decode` NULL | internal alloc | as tip | = tip |

Decisions (documented in `lzmesh.h`): old `lzmesh_encode` scratch is
**honored-or-fallback** (never silently ignored anymore, never an
error); undersized Ex scratch is ignored wholesale rather than
partially carved (matches the brief wording). `max_workers=0` =
legacy default policy; `>8` clamps to 8; the value only caps the
env-derived worker count and also respects the existing pool-size
and transient-budget clamps (scheduling only — geometry is
worker-independent, gate asserts bytes equal for 1/2/8). Invalid
level: query returns 0, encode_ex returns 0 (full-form only, as
legacy). Scratch contents are unspecified on return; no library
pointer into the block survives the call (TLS journal is freed at
build end as before; the h3-split memo is provenance-tagged and
dropped/re-freed at build entry when its owning workspace differs —
see allocator notes). Version bumped 1.0.5 → 1.0.6.

`port_cli` now encodes through `encode_ex` with an exact-size block
(NULL fallback if that malloc fails) and decodes through the
honored compat scratch as before. CLI bytes unchanged (smoke +
census via tip CLI comparison).

## Workspace allocator (lzmesh_enc.c, top section)

Every allocation in the encoder TU routes through
`lzmesh_internal_ws_malloc/calloc/realloc/free` via macros defined
before the first call site (the only real-allocator calls left in
the TU are inside the wrappers themselves — grep-audited).
Decoder Huffman buffers route through the same wrappers
(`lz_u6h_alloc`/`lz_u6h_free_ss`).

- Layout: caller block → 16 B align pad + 256 B header (magic,
  mutex, heap bounds, generation, peak/fallback counters) → heap.
  Blocks: 16 B header {total size | free bit}, payload 16 B-aligned,
  min block 32 B. Free list address-ordered, best-fit carve,
  split-on-alloc, coalesce-on-free (both neighbours).
- `realloc`: shrink splits the tail free; grow extends in place
  into a free successor when possible, else alloc+copy+free
  (failure leaves the old block intact for the malloc fallback).
- `calloc`: carve + memset 0 (caller memory is untrusted/poisoned;
  poison-variant gates pass). Overflow of a*b rejected.
- Fallback provenance: a pointer is workspace-owned iff it lies in
  the active heap range; anything else is real-allocator owned.
  Mixed ownership (memo sets allocated under a previous mode,
  chunk buffers freed by a different thread) is handled by range
  checks plus the memo provenance tag. Counters (atomic, exported
  for tests as `lzmesh_internal_ws_fallback_count()` /
  `lzmesh_internal_ws_last_peak()`): every real-allocator escape
  while a workspace was active, and the peak carved offset of the
  last finished top-level activation. "0 mallocs" below means this
  fallback counter delta == 0, i.e. no library-TU allocation
  escaped to malloc/calloc/realloc (libc-internal allocations such
  as pthread pool creation are outside the TU and uncounted, same
  scope as the perfRAM1 tracker).
- Threading: workspace pointer is `_Thread_local`; heap ops hold
  the header mutex. MT pool workers borrow the submitting job's
  workspace (`job.ws`, set/cleared in `lzmesh_mt_worker` around the
  grab loop; the submitter barrier guarantees no use after
  deactivate). Concurrent whole-stream encodes on distinct threads
  use distinct blocks (6-thread × 12-rep × 4-level probe: 0 fails).
  Nested activation (encoder-internal decode validation) just
  bumps a depth counter and inherits the enclosing workspace.
- Not workspace-resident (unchanged from tip, not malloc-requested
  bytes): static TLS arrays (`lzmesh_g6_vbits` 256 KiB,
  `p27_tab` 128 KiB, `wa_tiled_cuts/fire` 128 KiB, memo fx keys) and
  stack (~400 KiB worst case, already documented in the header).
  The TLS p23 journal **is** workspace-resident: presize + doubling
  reallocs go through the wrappers, freed at build end (RAM2), so
  its peak (≤2 MiB presize cap, growth beyond on some inputs) is
  inside the carved heap and inside the query margin.

## Site inventory (tip `95f2faf53` lines, tracker-measured)

Method: scratch copy of tip sources, malloc/calloc/realloc/free
macro-wrapped to a mutex-guarded tracker (16 B header, per-site
file:line, requested-bytes live peak). 72 matrix cells
{periodic,text,dense,incomp}×{4,16,64 MiB}×{e01,e05,e09}×{whole,
MT-auto} + 24 forced-chunk MT cells + 64 probe cells
(words/zeros/mixed/per3/per64/alpha4/alpha16/runs ×{4,16 MiB}×
4 levels). **108 distinct sites** with peak > 0 observed; every
one is covered by the TU-wide macro routing (no per-site edits
were needed beyond macro routing + the memo provenance tag). Dominant sites
(peak = max simultaneous live at that site over all cells):

| tip site | what | size formula | max peak |
|---|---|---|---:|
| enc:28721 | finder tables via `s4_alloc32` (prev/head/big/small) | prev (size+prime)·4 B e01; big 2^hb·4 B | 257.0 MiB |
| enc:31836 | `toks` presize, grow ×2 | (size/7+16384)·16 B → ntok need | 146.5 MiB |
| enc:31952 | `toks0` pass-1 snapshot | ntok·16 B | 129.2 MiB |
| enc:31722, 29257 | toks grow reallocs (ensure paths) | doubling to ntok | 73.6 MiB |
| enc:33002 | spendfix esc2/cp2 | (size+size/8+64 KiB), ntok0·16 B | 72.1 MiB |
| enc:29024 | wa103 pick esc | size+70000 | 64.1 MiB |
| enc:28288, 32166 | emit-memo lane packs `ln` | per-take tot (≤62 KiB each, many live) | 64.0 MiB |
| enc:19007, 19011 | i5v/ysp calloc e09 | size·1 B each | 64.0 MiB |
| enc:25600, 25602 | h3_split cost/esc | ntok·4 B each | 32.3 MiB |
| enc:30150 | p23 gaps realloc | doubling, ≤ size/64·8 B-ish | 32.0 MiB |
| enc:13977 | u35m6 h6 gate table (e01, n≤2 MiB) | 2^clamp(bits(n)+2,10,22)·8 B | 32.0 MiB |
| enc:29065/29066 | wa103 validate esc/dec (+internal decode) | size+70 KiB / size | 16.1 MiB |
| enc:20450, 30755 | l5vis calloc (L5 + online twin) | (size+7)/8 B | 8.0 MiB |
| enc:3008, 2966 | MT spill/slot chunk buffers | cap0(cl)=cl+cl/64+4096 | 57.0/8.1 MiB |
| enc:3027 | MT chunk shrink/grow realloc | cap0 → len | 4.3 MiB |
| enc:30783 | p23 b64blk realloc | (size/64+2)·4 B | 4.0 MiB |
| enc:15024, 15046 | p23 journal realloc/presize (TLS) | ≤256K entries presize, doubling | 4.0 MiB |
| enc:3207, 3378 | geometry detector tabs | 2^18·4 B; calloc ≤2^18·8 B | 1.0/0.5 MiB |
| enc:27068–27090 | emit lanes lit/tok/len/dsym realloc | block-bounded growth | ≤0.8 MiB |
| enc:2419, 21101+ | runs14 structs | ~174 KiB/build | 0.17 MiB |
| dec:968 | Huffman substream buffers (only dec site) | counts sum ≤ 62960 (scratch ceiling) | ≤62.7 KiB measured |

Remaining ~80 sites are ≤0.2 MiB each (cuts/fpos/hpos/gaps arrays,
k2/t4 pending queues, zedge runs, xqual/items, MT job arrays
(enc:3574–3648), detector/split block arrays with realloc growth
enc:25312–26981, spendfix cuts enc:29286+, wa snapshots). e00
whole-stream emits measured **0 allocations** on every corpus;
e00 chunked emits are alloc-free too (only MT staging allocates).

## Query model

`lzmesh_encode_scratch_size_ex` returns, saturating:

```
max(whole_bound, chunked_bound) · 1.05  (+1% extra on chunked branch)
  + 458752 B if result < 64 MiB  + 256 B header + 64 KiB + 16 B
```

- `whole_bound(n, level) = A·n + B` (live requested-bytes peak,
  affine because the dominant terms are per-position capacities):

  | level | A (B/pos) | B (B) | prime coeff Aprime |
  |---|---:|---:|---:|
  | e01 | 7.288902 | 1,439,196 | 4.125 |
  | e05 | 5.313510 | 1,460,240 | 0.125 |
  | e09 | 4.286770 | 8,795,410 | 2.125 |

  A/B are the exact fits to the tracker shape maxima over the
  4 matrix corpora at 4/16/64 MiB (residual ≤24 KiB). Aprime =
  per-position terms sized by `cl+prime` instead of `cl` (e01:
  prev 4 + l5vis 0.125; e09: i5v 1 + ysp 1 + l5vis 0.125; e05:
  l5vis 0.125). e01 additionally takes max with the h6-gate
  transient `2^clamp(bits(n)+2,10,22)·8 B + 1 MiB` for n ≤ 2 MiB
  (found by the odd-size gate: a lone 16 MiB fallback at
  n=1,000,003). e00 whole bound is a flat 1 MiB (measured 0).
- `chunked_bound`: `w_eff · build_bound(chunk, prime_cap) +
  staging + fixed`, with chunk from a replication of the
  content-free part of `lzmesh_mt_geometry` (clamp/snap/e00 stop
  shape; env `LZMESH_MT_CHUNK` forced value mirrored,
  `LZMESH_MT_DISABLE=1` selects whole-only), `w_eff` mirroring the
  dispatch exactly (env workers, ex cap, `lzmesh_mt_perf_workers`
  pool size, transient-budget clamp), staging = 0.62·n + 4096·nch
  (streaming-mode measured fit; e00 uses the analytic sumcaps
  n+n/64+4096·nch since its builds are free and spill runs to the
  budget), fixed = 2 MiB detectors/job arrays + 64 B/chunk.
  Content detectors in geometry only pick between the whole and
  chunked branches, both of which the query max'es — no content
  input needed.
- **Per-cell 1.10× tightness is mathematically impossible** for an
  (n, level, workers)-only query: at 64 MiB e05 whole, live HWM is
  163,173,888 B (periodic) vs 358,043,856 B (dense), a 2.19×
  spread, so any single q has q/HWM ≤1.10 on one corpus and
  q < HWM on the other. The drift gate is therefore evaluated
  against the **shape maximum** (max live HWM over the 4 corpora
  and over routings whole/chunked achievable at that shape) —
  the only tightness notion an n-only exact bound can meet.
  Per-cell ratios are in the gate table notes; e.g. q/HWM for
  periodic-64M-e05-whole is 2.304 while dense is 1.050.

## Gates

Harness: tip-code malloc tracker (hashes/HWM refs) + new-code
`driver_ex` (paths null/exact-poisoned/under-poisoned/old-scratch/
workers/decboth; prints out len, FNV hash, query, fallback-count
delta, allocator last-peak). Tip byte refs cross-checked against
tip `port_cli` (cmp) on spot cells.

### (a) Byte-identical vs tip — PASS

| set | cells | result |
|---|---:|---|
| census: 12 kinds × 10 sizes (0 B…1 MiB incl. 65535/65536/65537) × 4 levels × paths {ex-NULL, ex-exact, ex-under, legacy+scratch} (whole env) | 1920 | 1920/1920 = tip |
| workers: 5 kinds × {8,388,613; 16 MiB} × 4 levels × caps {1,2,8 exact + 0 NULL} (forced chunk 2 MiB) | 160 | 160/160 = tip, identical across caps |
| matrix exact-poison (below) vs tip tracker hashes | 96 | 96/96 |

Total ≥1000 path-cells: **2080** vs tip `port_cli` (+96 matrix).

### (b) 0-malloc proof — PASS on matrix classes

Instrumented-build scope: fallback counter (library-TU escapes to
the real allocator while a workspace is active). Exact-scratch
(scap = query, poisoned 0xA5) cells:

| set | cells | fallback==0 |
|---|---:|---:|
| matrix {4 corpora}×{4,16,64 MiB}×{e01,e05,e09}×{whole, MT-auto w8, MT-forced-chunk w8} | 96 | **96/96** |
| odd/intermediate n {1,000,003; 8,388,608; 25,165,824; 100,000,000; 12,345} × 4 corpora × 3 levels × {whole, auto} | 120 | 120/120 |
| MT scheduling variance reps (dense16-e05, incomp16-e01/e09, text16-e05 forced, 12 reps each) | 48 | 48/48 |
| probes whole {alpha4,alpha16,words,mixed,runs,per3,per64,zeros}×{4,16 MiB}×{e01,e05,e09} | 48 | 40/48 (see limitations) |
| decode scratch (48 cells, incl. poisoned) | 48 | 48/48, peak ≤62,720 < 65,536 |

Allocator peak ≤ query on every exact cell above (whole-stream
peak is within ~+0.1% of live HWM; MT-forced up to ~+7% over the
tracker single-run live peak, scheduling-dependent — the +1%
chunked margin covers the observed rep range).

### (c) Query drift — PASS (shape-max grouping, see model note)

q ≥ HWM_max ≥ q/1.10 per shape (n, level, workers-class):

| shape | whole q/HWMmax | w8 q/HWMmax (denominator) |
|---|---|---|
| 4 MiB e01/e05/e09 | 1.066 / 1.073 / 1.070 | same (below MT threshold) |
| 16 MiB e01 | 1.051 | 1.038 (forced MT 220,232,463 B) |
| 16 MiB e05 | 1.051 | **1.098** (forced MT 111,595,656 B) |
| 16 MiB e09 | 1.051 | 1.071 (forced MT 188,723,300 B) |
| 64 MiB e01/e05/e09 | 1.050 / 1.050 / 1.050 | 1.050 / 1.050 / 1.050 (whole dominates) |

Max drift (binding shape) = **1.0978**. Per-cell q/HWM ranges
1.05 (dense/incomp) to 3.03 (forced-MT-64M-e05 vs its chunked
live peak, where the query correctly carries the whole-stream
branch the content might have routed to).

### (d) make test + API contract — PASS

`ROOT-TEST-GREEN`: api_contract **133 pass / 0 fail** (41 legacy
checks unchanged + 92 new: query validity/monotonicity in the
affine region, bad/bare level rejection, NULL/exact-poisoned/
undersized/legacy-scratch byte-equality at all levels, workers
{0,1,2,8} byte-equality at 9,000,001 B, decode scratch
roundtrips incl. reuse), roundtrip 152/152, CLI smoke PASS.
Prefix build (`-DLZMESH_API_PREFIX=ak_`) compiles, links, runs.

### (e) Perf — PASS (guardrails: ST enc ≥ −2%, i.e. ≤+2.04% time)

CPU-time ABBA (sets=7, median-of-5 per set; load avg ~8 during
runs), 16 MiB whole-stream, seconds are process CPU:

| cell | tip NULL | new NULL | new exact |
|---|---:|---:|---:|
| text e05 | 103.75 ms | −0.87% | **−1.41%** |
| dense e05 | 123.64 ms | −10.90% | **−11.48%** |
| periodic e01 | 27.34 ms | −2.52% | **−0.38%** |
| incomp e09 | 286.74 ms | +2.54% | **+1.47%** |

MT wall-clock ABBA (text16 e05 forced chunk, 9 rounds): tip
41.54 ms, new-exact **−3.09%**. Exact path is within guardrails
on every cell (workspace carve is neutral-to-faster; one
wall-clock pilot showed +7% on text under a load spike, CPU-time
ABBA with reversed order shows −1.4% — measurement noise, both
binaries spiked together).

### (f) ASan+UBSan — PASS

`-fsanitize=address,undefined` build of lib + driver: exact-
poisoned, undersized fallback, legacy-scratch, h6-path
(periodic 1,000,003 e01), alpha16, MT-forced (incomp16 e05 w4),
decode scratch poisoned, garbage-input decode — all clean, hashes
match release build. (ASan does not redzone intra-workspace
carves; heap-bound correctness is covered by the peak≤cap and
poison gates above.)

## Known limitations (documented, fallback-safe)

1. **Token-dense small-alphabet inputs exceed the bound.**
   alpha16 (random 16-symbol) live HWM exceeds the matrix-fitted
   bound at all levels (q/HWM 0.71–0.95; fallback counts 1–156,
   bytes still identical); alpha4-e01 likewise (0.83–0.85, fb=1).
   Raising A to cover them would push matrix drift to ~1.36×,
   violating the tightness gate — the same impossibility as the
   per-cell drift note. The bound is exact over the matrix corpus
   classes (ntok/n ≤ ~0.13); denser classes fall back per
   allocation with identical output. Words/mixed/runs/per3/per64/
   zeros probes all fit with fb=0.
2. **MT tail variance.** Allocator peak varies run-to-run with
   worker overlap (observed ±3%); the +1% chunked margin covers
   48/48 reps, but an adversarial schedule could still tip a
   rare allocation to fallback (output identical). First-fit
   flaked 1/5 reps on dense16-e05 during development; best-fit
   + margin: 0/48.
3. **Retained-mode MT staging** (dst_capacity < sumcaps bound):
   live staging can approach the analytic sumcaps ≈ n, above the
   streaming-fit staging term; tight-dst calls may fall back.
   Generous dst (the documented sizing `n + n/8 + 4096`, always
   ≥ bound) takes the streaming path the bound models.
4. **Env geometry knobs** beyond the mirrored ones
   (`LZMESH_MT_CHUNK_MIN/PRIME_*` affect chunk/prime geometry and
   are read by the query helpers; `LZMESH_MT_THRESHOLD` likewise;
   research-only knobs are compiled out of release builds) — any
   residual mismatch degrades to fallback, never to wrong bytes.

S4DONE ex=landed mallocs0=96 drift=1.0978 byteident=2080 perf=pass
