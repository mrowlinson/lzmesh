# RAMTOKWORker — MT chunked per-worker transient reduction

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramTokWorker/wt/r`,
  branch `lanes/ramTokWorker` off `c39d67129`. Scratch (harness + inputs +
  raw results): `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramTokWorker/tmp-api-tmp/hwm/`
  (`harness.c` tracker/plain, `gen_inputs.py`, `inputs/`, `results/`).
- Scope: chunked MT encode worker builds (`lzmesh_mt_encode_chunked` ->
  `lzmesh_mt_encode_one` -> `lzmesh_u37_build` per chunk). ST whole-stream
  presize unchanged (perfRAM5 dense lesson). Stitch parse presize
  (`r10_parse_chunk`) out of scope.
- Status: IN PROGRESS (skeleton committed early per brief).

## Method

- Inputs: deterministic regen of `evidence/lane-reports/run_census2.py`
  `gen()` (same seeds) in scratch — words/inc/mixed/dense4/dense2 at
  16MiB and 64MiB.
- HWM tracker (scratch): lib TUs compiled with
  `-Dmalloc=trk_malloc -Dcalloc=trk_calloc -Drealloc=trk_realloc
  -Dfree=trk_free` (note: post-S4 the TU-local ws shims call the remapped
  names, so tracking still intercepts every library allocation); harness
  TU unmapped. One process per cell, armed only around the lib call.
  Peak = max steady live requested bytes; trans = max live+new sampled
  at realloc. Per-site attribution by return PC (slide-relative),
  resolved offline with `atos` (function + file:line). Site peaks are
  per-site maxima (sum may exceed total peak).
- Chunked geometry forced with `LZMESH_MT_CHUNK=2097152` for the HWM
  matrix (2MiB chunks = default geometry at 16MiB and 64MiB:
  `clamp(n/32, 2MiB, 4MiB)` snapped), so dense4 / words@64MiB cells that
  default-route whole-stream still exercise per-worker chunk builds.
  Default-routing peaks spot-checked separately.
- ntok audit: temporary env-gated TOKSTAT prints at the first-parse and
  p27-success sites (reverted; `git diff` clean at skeleton commit),
  w=1 forced chunk, 16MiB shapes x e01/e05/e09.

## 1. Per-worker allocation audit (2MiB chunk, w=8)

Chunk geometry: chunk = clamp(n/32, 2MiB, 4MiB) snapped to 256KiB
(16MiB -> 2MiB x8 chunks; 64MiB -> 2MiB x32 chunks). Prime for chunk>0:
min(off, prime_cap), prime_cap = min(4MiB, max(chunk, 256KiB)) = chunk
(2MiB) at stock geometry, so virtual span = 2..4MiB per worker.

Per-build allocations in `lzmesh_u37_build` (size = chunk len):

| term | formula | 2MiB chunk | notes |
|---|---|---|---|
| toks presize | 16B x (size/7 + 16384) | 5,055,632 B | x2 grow-retry on fill |
| prev (e01) | 4B x span (size+prime) | 8..16 MiB | unmasked (span<=4MiB); masked identity band above |
| head (e01) | 4B x 2^hb, hb<=18 | 1,048,608 B | hb from chunk size |
| big (e05/e09) | 4B x 2^hb | 1MiB (e05) / 8MiB (e09) | hb=min(cap, log2(size+1)+5) |
| small | 4B x 2^12 | 16,384 B | const |
| vis landing | 4B x 16384 | 65,536 B | const (RAM7) |
| l5vis (L5 parse) | 1B x span/8 | 0.25..0.5 MiB | inside parse, freed at parse return |
| i5 bitmaps (L9 parse) | span/8 x (2+1+1) | 1..2 MiB | inside parse, freed at parse return |
| emit lanes (eb) | exact per-block needs, grow-on-demand | ~0.1..0.3 MiB | reused across blocks in a build |
| snap copies | COW slots into flat toks | ~0 (detach-on-write segs only) | zero-copy verified, see below |
| h3_split memo/cost/esc | 16B/4B/4B x ntok | ntok-proportional | transient during split arms |

Staging (job level, not per-build): ring slots ceil(min(w,nch)/4)=2 at
w8 x cap0(2MiB)=2,097,152+32,768+4,096 B + spill buffers (budget
sumcaps-reserve, shrink-to-len after encode). cap0 already equals the
chunk compressed bound; shrinking it would flip emits to RAW
(byte-changing) — rejected, see §2.

Measured first-parse ntok per 2MiB chunk (presize = 315,977 entries):

| shape | e01 | e05 | e09 |
|---|---|---|---|
| words | 231,914..232,318 (0.111) | 168,943..169,353 (0.081) | 169,187..169,635 (0.081) |
| inc | 1..3 (~0) | 1 (~0) | 1..5 (~0) |
| mixed | 1..232,137 (words half / inc half) | 1..169,349 | 1..169,632 |
| dense4 | 258,730..260,050 (0.123) | 264,556..266,025 (0.126) | 263,719..265,207 (0.126) |
| dense2 | 210,724..227,404 (0.100..0.108) | 373,685..374,624 (0.178, grows x2) | 354,097..359,549 (0.169, grows x2) |

Findings:
- Presize waste at tip: words e05/e09 toks live 46% unused; inc ~100%.
- dense2 e05/e09 outgrows presize: steady toks peak = grown cap
  632,018 entries = 10.1 MiB/worker (plus realloc-copy transient).
  A density-accurate presize cuts even this case below tip.
- mixed is chunk-heterogeneous (words half vs inc half): a fixed
  divisor retune cannot fit both halves; presize must be chunk-local.
- Snapshots: `lzmesh_snap_from_flat` is zero-copy COW (slots alias the
  flat toks buffer; detach-on-write copies only touched segments).
  No per-worker snapshot copies to share. Prime finder tables cannot
  be shared: each chunk's prime prefix differs and tables are mutated
  by insert/parse. Shared-read-only-table reduction: none applicable
  (verified, no change).
- Emit lanes: already exact-size grow-on-demand per probed block
  (RAM2); no presize waste to reclaim. Staging cap0 already bound-sized.

## 2. Reductions (implemented: TBD)

TBD

## 3. HWM before/after (TBD)

TBD

## 4. Wall ABBA (TBD)

TBD

## 5. Gates (TBD)

TBD

## 6. Caveats (TBD)

TBD
