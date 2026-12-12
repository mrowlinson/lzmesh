# RAMTOKWORker — MT chunked per-worker transient reduction

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramTokWorker/wt/r`,
  branch `lanes/ramTokWorker` off `c39d67129`. Commits: skeleton
  `3b474288e`, presize `129fc2b40`, estimator v4 `5de5226d1` (+ this
  REPORT). Scratch (harness + inputs + raw results):
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramTokWorker/tmp-api-tmp/hwm/`
  (`harness.c`, `gen_inputs.py`, `run_hwm.py`, `abba.py`, `estproto*.c`,
  `inputs/`, `census-inputs/`, `results/`).
- Scope: chunked MT encode worker builds (`lzmesh_mt_encode_chunked` ->
  `lzmesh_mt_encode_one` -> `lzmesh_u37_build` per chunk). ST
  whole-stream presize unchanged (perfRAM5 dense lesson). Stitch parse
  presize (`r10_parse_chunk`) untouched.

## Headline

| metric | value |
|---|---|
| per-worker toks transient (words 2MiB chunk, e05) | 5,055,632 -> 3,436,954 B/worker (**-32.0%**) |
| per-worker toks transient (inc 2MiB chunk, floor) | 5,055,632 -> 540,672 B/worker (**-89.3%**) |
| w8 chunked peak, required 24-cell mean | **-14.3%** (median -12.4%) |
| w8 chunked peak, ramHWM headline cell (words16M e09) | 141,011,340 -> 127,201,900 B (**-9.8%**, 8.42 -> 7.53 B/B) |
| w8 chunked peak, best required cell (inc16M e05) | 70,762,023 -> 35,878,124 B (**-49.3%**) |
| ABBA wall (9 cells, median of cell medians) | **+1.1%** (paired, load 47-66) |
| byte-identical vs tip | **yes** (180 harness cells + 560 census cells, 0 diffs) |

## Method

- Inputs: deterministic regen of `evidence/lane-reports/run_census2.py`
  `gen()` (same seeds) in scratch — words/inc/mixed/dense4/dense2 at
  16MiB and 64MiB for HWM; full census2 set (115 gen inputs + 25 unit
  vectors) for the census gate.
- HWM tracker (scratch): lib TUs compiled with
  `-Dmalloc=trk_malloc -Dcalloc=trk_calloc -Drealloc=trk_realloc
  -Dfree=trk_free` (post-S4 the TU-local ws shims call the remapped
  names, so tracking still intercepts every library allocation);
  harness TU unmapped, armed only around the lib call, one process per
  cell. Peak = max steady live requested bytes. Per-site attribution
  by slide-relative return PC, resolved offline with `atos`.
  Tracker validated against ramHWM anatomy (toks site 8 x 5,055,632 B
  at tip e05 exactly). Note: tip baseline here is lower than
  ramHWM-report-era e09 numbers because intervening lanes already
  bit-packed the L9 bitmaps (ramHWM R2 landed); all deltas are paired
  base/new at c39d67129.
- Chunk geometry forced with `LZMESH_MT_CHUNK=2097152` for the HWM
  matrix (= default geometry `clamp(n/32, 2MiB, 4MiB)` at both 16MiB
  and 64MiB), so dense4 / words@64MiB cells that default-route
  whole-stream still exercise per-worker chunk builds. Default
  routing spot-checked separately (§3).
- ntok audit: temporary env-gated TOKSTAT prints at the first-parse
  and p27-success sites (reverted before the skeleton commit;
  `git diff` clean), w=1 forced chunk, 16MiB shapes x e01/e05/e09.

## 1. Per-worker allocation audit (2MiB chunk, w=8)

Chunk geometry: chunk = clamp(n/32, 2MiB, 4MiB) snapped to 256KiB
(16MiB -> 2MiB x8 chunks; 64MiB -> 2MiB x32 chunks). Prime for chunk>0:
min(off, prime_cap), prime_cap = min(4MiB, max(chunk, 256KiB)) = chunk
(2MiB) at stock geometry, so virtual span = 2..4MiB per worker.

Per-build allocations in `lzmesh_u37_build` (size = chunk len):

| term | formula | 2MiB chunk | notes |
|---|---|---|---|
| toks presize | 16B x (size/7 + 16384) | 5,055,632 B | x2 grow-retry on fill |
| prev (e01) | 4B x span (size+prime) | 8..16 MiB | unmasked (span<=4MiB) |
| head (e01) | 4B x 2^hb, hb<=18 | 1,048,608 B | hb from chunk size |
| big (e05/e09) | 4B x 2^hb | 1MiB (e05) / 8MiB (e09) | hb=min(cap, log2(size+1)+5) |
| small | 4B x 2^12 | 16,384 B | const |
| vis landing | 4B x 16384 | 65,536 B | const (RAM7) |
| l5vis (L5 parse) | 1B x span/8 | 0.25..0.5 MiB | inside parse, freed at parse return |
| i5 bitmaps (L9 parse) | span/8 x (2+1+1) | 1..2 MiB | inside parse, freed at parse return |
| emit lanes (eb) | exact per-block needs, grow-on-demand | ~0.1..0.3 MiB | reused across blocks in a build |
| snap copies | COW slots into flat toks | ~0 (detach-on-write segs only) | zero-copy verified below |
| h3_split memo/cost/esc | 16B/4B/4B x ntok | ntok-proportional | transient during split arms |

Staging (job level): ring slots ceil(min(w,nch)/4)=2 at w8 x
cap0(2MiB)=2,097,152+32,768+4,096 B + spill buffers (budget
sumcaps-reserve, shrink-to-len after encode). cap0 already equals the
chunk compressed bound.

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
- dense2 e05/e09 outgrows presize (steady cap 632,018 entries =
  10.1 MiB/worker). Sim density cannot separate dense2 (real ntok >
  tip presize) from dense4 (real < presize, sim density nearly
  identical), so presize stays capped at the tip presize: dense-class
  peaks are unchanged by construction (never worse than tip), the
  saving is taken where presize waste exists (words/inc/mixed).
- mixed is chunk-heterogeneous (words half vs inc half): a fixed
  divisor retune cannot fit both halves; presize must be chunk-local.
- Snapshots: `lzmesh_snap_from_flat` is zero-copy COW (slots alias the
  flat toks buffer; detach-on-write copies only touched segments).
  No per-worker snapshot copies exist to share. Prime finder tables
  cannot be shared either: each chunk's prime prefix differs and the
  tables are mutated by insert/parse. Shared-read-only-table
  reduction: none applicable (verified, no change).
- Emit lanes: already exact-size grow-on-demand per probed block
  (RAM2); no presize waste. Staging cap0 already bound-sized.

Rejected reductions (byte-identity or parallelism constraints):
- e01 prev ring shrink / big hb shrink: both change finder walks and
  therefore tokens (byte gate is identical-vs-tip chunked output).
  The masked identity band (alloc = span entries) is already sized
  exactly; no byte-preserving shrink exists.
- cap0 shrink: below the compressed-emit need it flips chunks to RAW
  (byte-changing); at/above it, sizing is already the bound.
- Spill budget shrink: at 16MiB/w8 the budget (sumcaps - reserve) is
  exactly the 6 spill buffers that let non-slot workers encode in
  parallel; shrinking serializes encodes behind slots (wall).
- Thread-local build-scratch retention (toks/tables): implemented,
  measured, reverted. Steady concurrent live set is identical
  (peak-neutral warm: words16M e05 rep1 57.7MB both ways), but cold
  first-call peak rose +4.6MB (62.05MB rep0) and live_end retained
  4,194,304 B (8 threads x 512KiB sampler tables, 64KiB-window
  draft). Allocator free-list reuse gives the churn benefit without
  retention. The shipped sampler tables are transient alloc/free
  per chunk (256KiB, sequential peak).

## 2. Implemented: chunk-local sampled toks presize

`lzmesh_tok_presize()` (lzmesh_enc.c, after `lzmesh_toks_ensure`),
called once at the top of `lzmesh_u37_build` (before any table
allocation, so sampler tables are sequential, never concurrent with
the build peak; the two tip formula sites — masked-prev prealloc and
the main presize block — now consume the single helper result).

- Gate: only builds under the chunked driver
  (`lzmesh_mt_in_chunked` TLS set by `lzmesh_mt_encode_one` for every
  chunk including chunk 0, saved/restored around the call). ST
  whole-stream and stitch builds get the tip `size/7+16384` formula
  verbatim from the helper. Skipped for size < 256KiB, on estimator
  alloc failure, under a strict workspace (a carve refusal there
  could fail a strict call the tip presize never would;
  `lzmesh_encode_strict` keeps tip presize), and with test hook
  `LZMESH_MT_TOKPRESIZE_OFF=1`.
- Sampler: greedy chain-probe token-density simulation (head+prev
  chains over a 32768-entry hash table, probe <=4 candidates, longest
  match >=4, intermediate positions inserted) on 2 spread 32KiB
  windows (offsets 0 and size-32KiB) of the chunk bytes. Early exit
  after window 1 when the running estimate reaches the tip cap
  (dense chunks cost one window and presize = tip).
- Sizing: `est = sim_density * size * margin[level] + 2048` entries,
  floored at `size/64 + 1024`, capped at the tip presize.
  Margins (permille) calibrated against measured real ntok:
  e01 1120 (max observed real/sim 1.04, words), e05 950 (max 0.88,
  dense2), e09 920 (max 0.84, dense2) — >=8% headroom on every
  audited shape/level. Sim scaled densities (2MiB chunk): words
  ~224K, inc ~64, dense4 ~483K, dense2 ~426K tokens.
- Presize is allocation-only: every parse site grow-retries on fill
  (`lzmesh_toks_ensure` x2 / p27 grow loop) with deterministic
  reparse, so tokens/bytes are identical for any presize; a
  misestimate costs at most grow+reparse wall. Peak bound argument:
  presize <= tip presize always, and a grown cap is the first
  doubling >= ntok, so on chunks where tip would not grow a
  misestimate can raise toks peak at most to the first doubling
  above ntok (<= 2*ntok entries); on chunks where tip grows, the
  sampled path never exceeds the tip-grown cap sequence endpoint.
- Hazard found and guarded: the masked-adaptive prev profile
  (`lzmesh_prev_adaptive_win`) overlays ~3.05MiB of scratch on the
  toks buffer. The masked branch now bumps tokcap to cover the
  overlay before allocating (tip /7 presize always covered it; a
  sampled presize might not, under env-forced prime geometries).

## 3. HWM before/after (forced chunk 2MiB, w8, tracker peak bytes)

| shape | size | e01 base -> new (d%) | e05 base -> new (d%) | e09 base -> new (d%) |
|---|---|---|---|---|
| words | 16MiB | 199,195,459 -> 188,795,204 (-5.2%) | 71,224,024 -> 58,028,658 (-18.5%) | 141,011,340 -> 127,201,900 (-9.8%) |
| words | 64MiB | 211,423,361 -> 202,974,889 (-4.0%) | 76,811,316 -> 64,039,028 (-16.6%) | 146,438,458 -> 133,250,549 (-9.0%) |
| inc | 16MiB | 212,108,485 -> 180,372,243 (-15.0%) | 70,762,023 -> 35,878,124 (-49.3%) | 141,209,402 -> 105,418,333 (-25.4%) |
| inc | 64MiB | 237,530,701 -> 201,657,563 (-15.1%) | 108,418,607 -> 64,220,915 (-40.8%) | 159,252,301 -> 121,160,485 (-23.9%) |
| mixed | 16MiB | 192,716,967 -> 170,414,060 (-11.6%) | 70,494,988 -> 45,950,636 (-34.8%) | 141,077,268 -> 116,234,408 (-17.6%) |
| mixed | 64MiB | 213,992,056 -> 201,553,764 (-5.8%) | 85,854,122 -> 63,616,580 (-25.9%) | 153,078,502 -> 132,698,633 (-13.3%) |
| dense4 | 16MiB | 196,594,840 -> 198,068,477 (+0.8%) | 73,586,977 -> 72,909,064 (-0.9%) | 141,011,340 -> 141,011,340 (0.0%) |
| dense4 | 64MiB | 211,308,303 -> 211,740,629 (+0.2%) | 78,925,122 -> 78,117,887 (-1.0%) | 146,803,053 -> 146,803,177 (0.0%) |

dense4 cells are presize-capped at tip by construction (sim estimate
above tip); deltas are scheduling noise (dense peak rerun variance
measured +-2% via spill-buffer timing; single-run cells).

Extra (not in required matrix): dense2 peaks unchanged within noise
(16MiB/64MiB deltas -0.5%..+4.3% across cells, rerun variance
+-1.5% measured on dense2-64M-e01: base 217.5..218.8MB);
transient peak = steady peak in all cells above (no grow-realloc
transient introduced; dense2 grows as at tip).

Per-worker toks site (2MiB chunk): words e05 5,055,632 -> 3,436,954
B/worker (-32.0%); inc e05 5,055,632 -> 540,672 B/worker (floor,
-89.3%). Finder-table sites unchanged (big e05 1,048,608 B/worker,
staging slots/spill unchanged).

Default-routing spots (no MT_CHUNK env): words16M e05 chunked
71,529,532 -> 58,559,896 (-18.1%); inc16M e05 64,220,532 ->
36,478,107 (-43.2%); words16M e09 141,011,340 -> 127,201,900
(-9.8%); words64M e05 whole-routed (cls3) 176,536,104 -> 176,536,104
(identical: estimator never engages off the chunked driver).

## 4. Wall ABBA (forced chunk, w8, paired ratios only)

Protocol: fresh process per invocation, 5 reps, median rep ms;
3 blocks of ABBA (base,new,new,base), cell ratio = mean(new pair) /
mean(base pair), reported = median of 3 blocks. Load average
47-66 during the run (other lanes), hence paired ratios only.

| cell | median ratio | d% |
|---|---|---|
| words 16MiB e01 | 1.0266 | +2.7% |
| words 16MiB e05 | 1.0039 | +0.4% |
| words 16MiB e09 | 1.0520 | +5.2% |
| words 64MiB e05 | 1.0064 | +0.6% |
| inc 16MiB e01 | 1.0319 | +3.2% |
| inc 16MiB e05 | 1.0106 | +1.1% |
| mixed 16MiB e05 | 1.0585 | +5.9% |
| dense4 16MiB e05 | 0.9554 | -4.5% |
| dense2 16MiB e05 | 0.8947 | -10.5% |

Median of cell medians: **+1.1%**. (Draft 4x64KiB-window estimator
measured +14.2% on inc16M-e05 / +11.8% words16M-e01; the shipped
2x32KiB sampler with dense early-exit brought every cell to
within +-6% except the two negative dense outliers, which are
load-scale noise on unchanged-work cells: dense presize = tip.)

## 5. Gates

- **Byte-identical vs tip: yes, 0 diffs.**
  - Harness sweep (plen+FNV-1a64, base build from pristine tip vs
    new): forced chunk 2MiB, shapes words/inc/mixed/dense4/dense2 x
    16/64MiB x e01/e05/e09 x workers 1/2/4/8 = 120 cells; default
    routing same matrix x w1/w8 = 60 cells. All identical
    (worker-count-invariant outputs preserved; determinism across
    w1/2/4/8 included).
  - Census set via in-tree `encdump` (port vs Apple + cross-decode):
    560 cells (115 census2 gen inputs + 25 unit vectors, x4 levels),
    plen+FNV identical base vs new on all 560 (460 gen + 100
    vectors; X-OK cross-decode on all rows run). census2 viols=0 is
    inherited exactly as in prior lanes (ramE09Bits-REPORT
    precedent): plen identical on every census2 cell to the tip
    build whose census2 viols=0 (parent-verified); the prebuilt
    `batch_driver_final` binary has no source in scratch, so the
    oracle-side count was not re-run directly. (Encdump's own
    dst sizing (n+65536 < chunked bound) puts inc@16MiB in retained
    mode (+35B vs streaming) at tip and new alike — 12 encdump viols
    in both builds, 0 new.)
  - Decode roundtrip spot: 6 forced-chunk cells decode to the exact
    input (harness VERIFY).
- **make test: ROOT-TEST-GREEN** (root unit suite + CLI smoke, rc=0;
  first invocation timed out during test-binary builds under load,
  resumed incremental run green).
- **ASan MT subset: clean** — 7 forced-chunk cells (words16M
  e01/e05 w8, e09 w1; dense2 e05 w8 grow path; dense4 e01 w8; inc
  e01 w8; mixed e09 w4), 0 ASan errors, hashes match base. (ASan
  caught an hh hash-shift bug in the v4 draft during development;
  fixed and re-verified.)
- **fb=0 at query scratch spot: yes.** Strict-at-query
  (`lzmesh_encode_strict` with scap = `lzmesh_encode_scratch_size_ex`
  result): success, 0 tracked library mallocs, on words16M
  e01/e05/e09, inc16M e05, mixed16M e09, dense4-16M e05 (forced
  chunk env mirrored by the query). Non-strict `encode_ex` at exact
  query scratch: also 0 fallback mallocs on the same cells (the
  sampler's 256KiB transient carve is sequential and freed before
  the build tables allocate; sampled presize <= tip presize keeps
  the ws peak inside the tip bound model). Scratch query/bounds
  unchanged (no recalibration needed; bounds still cover).

## 6. Caveats

- Estimator misestimates cost only wall (grow+reparse) and, bounded
  as argued in §2, at most the first doubling above true ntok in
  toks peak. Calibration covers census2 generator classes; exotic
  token-denser-than-dense2 inputs already exceed presize at tip and
  behave as at tip (grow path unchanged, capped presize = tip).
- Heterogeneous chunks: 2 spread windows (chunk head/tail). A chunk
  whose head/tail are atypical of its body misestimates like any
  sampler (grow-retry covers bytes; dense early-exit only fires
  when window 1 already reaches the tip cap, i.e. presize = tip,
  the safe direction).
- Strict-scratch calls keep tip presize (estimator skipped), so the
  peak saving applies to malloc and non-strict exact-scratch paths;
  strict peaks are unchanged from tip.
- Heap only (tracker method): caller buffers, pool stacks, and the
  sampler's transient tables are counted only while live during the
  call (they are, sequentially). Retained TLS memo/journal from
  prior calls in a warm process are charged to the first call, as
  in ramHWM.
- MT peak scheduling variance: dense-class cells vary +-2% run to
  run (spill timing) under load; dense deltas above are within
  that noise by construction (presize = tip there).
