# RAMSTAGERING — MT staging ring ceil(w/2) → ceil(w/4) (ramHWM R7)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramStageRing/wt/r`, branch
  `lanes/ramStageRing` off `20f02a2bb`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramStageRing/tmp-api-tmp/`
  (harness `work/meas.c`, driver `work/sweep.py`, ABBA `work/abba.py`).
- Machine: Apple M5 Max, macOS 27.2, cc -O2. Perf pool = 6 threads
  (`hw.perflevel0.logicalcpu=6`, cap 8), so env workers=8 → eff 6
  (also transient-budget capped); env workers=4 → eff 4; =2 → eff 2.
  Load was very high throughout (loadavg 50–124, sibling lanes):
  absolute walls are meaningless, only paired/interleaved ratios are used.
- Ship: divisor **D=4** (`LZMESH_MT_SLOTS_DIV_DEFAULT 2u → 4u` in
  `port/src/lzmesh_enc.c`, plus `lzmesh_mt_slots_divisor()` env hook
  `LZMESH_MT_SLOTS_DIV` mirroring the other `LZMESH_MT_*` test hooks).
  New unit test `port/tests/unit/test_ramstagediv.c` (38 pass).

## 1) Ring map (port/src/lzmesh_enc.c)

One sizing site only: `lzmesh_mt_encode_chunked` streaming setup
(now ~line 4197). Before: `nslots = ceil(min(workers, nch) / 2)`;
now `ceil(min(workers, nch) / D)`, D default 4, min 1.

| eff workers | D=1(all) | D=2 (tip) | D=3 | D=4 (ship) | D=6 | D=8 |
|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 1 | 1 | 1 | 1 |
| 4 | 4 | 2 | 2 | 1 | 1 | 1 |
| 6 (=env8 here) | 6 | 3 | 2 | 2 | 1 | 1 |
| 8 (8P machines) | 8 | 4 | 3 | 2 | 2 | 1 |

(capped by nch; slot for chunk ci is `ci % nslots`, lazily malloc'd
cap0(cl)=cl+cl/64+4096 on first claim.)

Consumers/producers/spill (unchanged mechanics, any nslots ≥ 1):
- Producers: pool workers in `lzmesh_mt_grab_loop_stream` grab chunks
  via atomic `next`. Claim slot iff free AND `slot_resume[s] == ci`
  AND buffer cap fits; else spill to a private malloc'd buffer
  (shrink-to-len when len < cap/2) if `spill_bytes + cap <= spill_budget`;
  else `pthread_cond_wait` on `scv` (smu released while waiting).
- Consumer: whoever completes a chunk calls
  `lzmesh_mt_stream_drain_locked` under smu, copying the completed
  prefix into dst and freeing the slot/spill.
- Budget: `reserve = Σ first-nslots cap0(cl_s)`,
  `spill_budget = sumcaps − reserve`, sumcaps = bound+nch−1
  (≈ n + n/64 + 4096·nch). **Total staging admission is sumcaps for
  every D** — smaller D only moves budget reserve → spill. Hence
  `lzm_chunked_bound` (staging term = sumcaps) stays valid unchanged;
  verified fb_query=0 in §4 at D=4 (and strict@query D=4/D=8, §3).
- Retained mode (`dst_capacity < bound`): no ring at all
  (`lzmesh_mt_grab_loop`, per-chunk buffers held to end). Divisor
  irrelevant there; verified identical anyway (§3).
- Workers=1 streaming: raw=1 → 1 slot for every D (unchanged).
- ramAPI streaming encode (`lzmesh_stream_encode_*`): sequential
  in-ctx segment staging, no workers, no ring; shares only the
  sumcaps bound term above. No interaction.

Deadlock/backpressure audit (pool job mutex included):
- Lock graph: submitter holds `job_mu` → `mu` (cond_wait releases
  `mu`); workers hold neither during the grab loop (pool `mu`
  released before, re-taken after to bump `done`); inside the loop
  only `smu`/`scv`, held briefly, never during encode;
  `cond_wait(scv)` releases `smu`. No nested smu↔pool-mutex order.
- Progress for any nslots ≥ 1 (pre-existing proof, restated):
  `slot_resume[s]` is always the smallest unstarted chunk of slot s.
  All smaller same-slot chunks than `drain_next` are drained, so the
  drain_next owner's resume == drain_next; its slot is free (any
  earlier occupant would be drain_next itself). It therefore always
  takes the claim branch (malloc inside reserve) — spill denial can
  only make *other* workers wait on scv, and every completion/drain
  broadcasts scv. A worker preempted between atomic grab and smu
  lock holds no lock; the OS runs it eventually. No circular wait.
- Slot-cap fit for later same-slot chunks: first claim per slot is
  chunk s (cap0(cl_s)); later chunks on the slot are uniform-`chunk`
  sized (chunk0 ≥ chunk geometry, last chunk ≤ chunk), so
  `slot_cap ≥ cap` invariant holds for every D.

## 2) Sweep (divisors {1,2,3,4,6,8} × workers {2,4,8} × shapes × sizes)

Method: one fresh subprocess per run (env `LZMESH_MT_WORKERS`,
`LZMESH_MT_SLOTS_DIV`), harness prints plen + FNV-1a hash + internal
encode wall; parent collects per-child `ru_maxrss` via wait4.
Level 0xE05, shapes words/inc/mixed/pool, sizes 8/16/64MiB,
reps 3 (8/16MiB) / 2 (64MiB), round-robin divisor order per rep.
576 runs. Tip hashes from a pre-change binary (`meas_base`, 36 cells).

Identity: **576/576 plen+hash == tip** (all divisors, workers, sizes).
Determinism: every rep identical.

Aggregate (median of per-cell medians vs D2; round-robin sweep):

| D | wall med | wall mean | rss med | rss mean |
|---|---|---|---|---|
| 1 (all) | 0.998 | 1.098 | 0.998 | 0.994 |
| 3 | 0.999 | 1.006 | 0.997 | 0.997 |
| 4 | 1.037 | 1.024 | 1.000 | 0.999 |
| 6 | 1.025 | 1.048 | 1.000 | 0.997 |
| 8 | 1.003 | 1.070 | 1.000 | 0.995 |

Round-robin wall under loadavg 50–124 is drift-dominated (even
w2 D≥2 — identical configs —show cell ratios 0.49–1.16). Decision
therefore from tight ABBA:

ABBA: blocks of (D2, Dc, Dc, D2), 4 blocks/cell, cells = shapes ×
{8,16,64MiB} × workers {4,8} (where slots actually differ),
768 runs/candidate. Per-cell median-of-blocks vs D2:

| cand | wall agg (cellmed med) | wall agg (block med) | rss agg (cellmed med) | worst cell (cellmed) |
|---|---|---|---|---|
| D4 | **0.9967 (−0.3%)** | 0.9953 | **0.9992 (−0.1%)** | +5.5% (mixed16 w4, blocks wild: 1.26/0.85/0.66/1.44) |
| D8 | 1.0049 (+0.5%) | 0.9963 | 1.0015 (+0.2%) | +9.5% (pool16 w8, blocks 1.15/1.08/1.02/1.11 — consistent) |

D8 cell medians > +5%: pool16 w8 +9.5%, words64 w4 +8.8%,
inc64 w4 +5.6%. D4 w8 aggregate −0.1%, w4 −0.8%; by size
8M −4.8% / 16M +2.2% / 64M +0.0%.

WS-carve peak (`lzmesh_encode_ex`, scratch = query+256MiB,
`lzmesh_internal_ws_last_peak`; 192 runs, D{2,4,6,8}, w{4,8},
16/64MiB): **byte-identical peaks for all geo-chunked shapes**
(build transients set the heap-end peak; staging carve sits below).
Only pool-geometry (cls4, 8MiB chunks) moves: pool64 w8
87.4MiB (D2) → 82.6MiB (D4, −4.8MiB) / 82.7MiB (D8, −4.7MiB);
pool64 w4 45.9 → 40.9MiB (D4). fb=0 all 192 runs.
RSS (NULL scratch) agrees: no cell shows a D8-over-D4 gain
(ABBA rss deltas mostly ≤ ±2MiB, mixed64 schedule noise ±40MiB).

**Ship decision: D=4 (the measured knee; title target ceil(w/4)).**
D8 passes the aggregate-median ≤2% reading (+0.5%) but has
consistent per-cell regressions and *zero* peak gain over D4
anywhere measured (RSS +0.2% vs D4 −0.1%; ws pool64 −4.7 vs −4.8MiB).
D6: sweep wall mean worst (1.048), collapses to 1 slot at eff≤6
like D8, ws pool64 gain (−3.3MiB) below D4. Halving slots from the
tip does **not** realize ramHWM's estimated −11% MT w8 peak:
staging slots are ≤4MiB (geo) / ≤8MiB (pool) against 40–680MiB
peaks dominated by per-worker build transients + src/dst.

## 3) Backpressure/deadlock stress (timeout-guarded, all rc=0)

Env `LZMESH_MT_SLOTS_DIV=8` (1 slot) × workers=8 (eff 6 > slots):
- Forced `LZMESH_MT_CHUNK=1MiB`: 16/64MiB × 4 shapes × D{2,8} × reps2
  = 32 runs (64 chunks @64MiB). Hashes identical across D per cell.
- Forced chunk 256KiB @16MiB (64 chunks): 12 runs, identical.
- Forced chunk 64KiB @8MiB (128 chunks): 8 runs, rc=0.
- mixed64 default chunk D8 ×6 direct reps: identical, 1.3–3.3s.
- Retained mode (dstcap=n/2) D{4,8} w8 16/64MiB: 16/16 identical
  to streaming tip bytes.
- workers=1 D8 streaming 16MiB × 4 shapes: identical to tip.
- Strict `lzmesh_encode_strict` @query D{4,8} w{4,8} 16/64MiB:
  32/32 succeed byte-identical (spill-heavy carve fits bound).

## 4) Gates

- Byte-identical vs tip: sweep 576/576 + ABBA 768×2 campaigns
  internally identical + dump `cmp` (base vs shipped-default,
  16MiB ×4 shapes w8 + mixed64 w8) clean. `identical=yes`.
- Census-bound (rederived subset; parent 564-cell census2 harness
  is not in-tree): mode2 cells = 8 shapes × {8,16,64MiB} ×
  {E01,E05,E09} MT-default (72) + 4 shapes × {8,64MiB} × 3 lv ST
  (24) at shipped D4: **96/96 ident, viol=0 (min query/peak 1.069,
  dense4@64M E01 MT), fb_query=0 all**. Bound unchanged by
  construction (sumcaps, §1), so the recorded census2 result is
  unaffected; parent re-verify recommended as usual.
- make test: **RED at the pre-existing ramapi witness, not this
  change.** `test_ramapi: 500 pass 2 fail`
  (`t_strict_exhaustion`: strict succeeds where encode_ex escapes
  29–63×, nondeterministic count). Identical failure reproduced
  with the **tip** library (esc=63) — witness is 4MiB E09 whole
  path, never enters the chunked ring. All other 65 unit binaries
  pass (run from `port/`; e00/s3 fixture paths are cwd-relative as
  documented). New `test_ramstagediv`: 38 pass 0 fail.
- ASan: 15/15 clean (meas_asan: MT D8 slots=1 shapes×{8,16MiB} E05,
  pool16 E09, forced-256KiB-chunk mixed, ST 1MiB E00/E01/E09,
  strict mode, retained mode). First ASan run flagged a harness
  bug (`words[rnd(5)]` over-read in the pool generator, not the
  library); harness fixed, pool identity base==new==D8 re-verified
  on the fixed input (6 cells). Sweep-phase pool numbers used the
  pre-fix harness input (same binary for base/new, paired
  comparisons unaffected in kind).
- Determinism: all reps/campaigns hash-stable.

## Residual risk

- Realized peak saving is ~0% RSS / −0.1% ABBA-median (pool-geometry
  ws peak −5.5% at 64MiB): R7's −11% estimate does not materialize
  because build transients dominate. Ship still strictly reduces
  lazily-touched slot reserve (3→2 slots at eff6, 4→2 at eff8)
  at measured −0.3% wall — parent re-check on a quieter machine
  may resolve the 16MiB +2.2% ABBA size slice either way.
- Walls measured under extreme sibling-lane load; ABBA adjacency
  cancels drift but per-cell worst cases remain noisy (see blocks).
- D6 was not ABBA'd (slots ≡ D8 at eff≤6 here; sweep aggregate
  worst). On 8-perf-core machines D6 = 2 slots — if parent wants
  it, ABBA there; D4 ships the title target regardless.

RAMSTAGERINGDONE slots=4 peak_d=-0.1% wall_d=-0.3% identical=yes
