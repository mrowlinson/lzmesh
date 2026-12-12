# PERFMT2 — MT scaling + geometry tuning

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfMT2/wt/r`, branch
  `lanes/perfMT2` off tip `7afc21cf3`. Scratch:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfMT2/tmp-api-tmp/perfMT2sc/`
  (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Machine: Apple M5 Max, 18 physical/logical cores (`hw.ncpu=18`;
  `sysctlbyname hw.perflevel1count` FAILS here, rc=-1, so the chunked
  pool falls back to `hw.ncpu` capped at `LZMESH_MT_WORKERS_MAX`=8).
  Load averages ~8 during measurement (other lanes active): all ns
  below are min-of-reps (round-robin interleaved across worker counts),
  so treat ±20% as noise; orderings and >2x effects are solid.
- Harness: scratch `bench.c` (in-process, env `LZMESH_MT_WORKERS` set per
  round, decode self-check + FNV hash every cell, Apple outlen via
  dlopen libcompression per cell) + `gen_inputs.py` (census2-shaped
  bulk generators; shapes words/mixed/inc/runs/per64k/pool).
  Workers 16/32 measured with a scratch-only MAX=32 variant binary
  (tip caps workers at 8 in code and in the `lzmesh_encode_ex` API);
  shipped cap unchanged. Census: `batch_driver` (evidence
  perfharness1-src) + adapted `run_census2.py` gen/manifest, 564 cells.

## Result (numbers first)

- Shipped geometry/detector fixes: **3**. Census2 full (final code):
  **564 cells, viols 0, dualfail 0, fullfail 0**; vs tip sizes
  **same 559, shrank 1 (gen-runs-8388608 e01, -81B), grew 0**.
  Census `port_enc` total 6.94s (tip) -> 5.53s (final), same-session
  reruns (load caveat; single-cell numbers below are the evidence).
- Determinism: 6 spot cells x workers {1,2,4,8,16} byte-identical
  (hash + decode-ok every cell; w16 via MAX32 scratch variant).
- `make test`: ROOT-TEST-GREEN (rc=0). ASan+UBSan subset: 99 cells
  (33 inputs >=8MiB x e01/e05/e09, dual+full), viols 0, rc=0, no
  sanitizer output.
- Pool: **nogo** (spawn overhead 0.5-3% on stitch calls at production
  sizes; chunked path already uses the persistent pool). See below.

## Shipped changes (all in `port/src/lzmesh_enc.c`, no API change)

### 1. `lzmesh_mt_long_repeat`: verify the 7 sampled bytes on a hash hit

The detector counted 18-bit hash-slot collisions as long-range
repeats. With 65536 samples into 262144 slots, pure random data
exceeds the >10% hit gate at >=16MiB and false-routes to slow
whole-stream. Fix: `memcmp(src+q, src+i, 7)==0` in addition to
slot+distance (genuine repeats still fire; words-64MiB routes whole
identically before/after).

| cell | tip (whole-ST) | shipped (chunked MT) | bytes |
|---|---|---|---|
| inc-16MiB e05 | 246.8ms | 17.1ms w8-empty-env (15.3ms w8) | identical (RAW merge) |
| inc-64MiB e09 | 2409ms | 241ms once / 197ms w8 | identical |
| inc-16MiB e05 scale | flat ~1.0x all w | w1 54.1ms -> w8 15.3ms (3.5x) | identical |

Census2 sizes unchanged by this fix alone (560/560 same plen in the
G1-isolated run; inc census cells are RAW either way).

### 2. Stitch band edges `lzmesh_mt_geometry2` dispatch (cls=2, non-e09)

- Upper edge 990 -> 995 permille: 1/256-flip tile (mean991) stitch
  36.5ms e01 / 77.2ms e05 vs whole-ST 120ms, size -84B/-331B vs whole.
  Pure mean~1000 tiles (per64k/per1m) stay routed whole.
- Spurious-lag leg: mean in [850,995) with lag gcd <= 4096 also
  un-routes to stitch. runs-8MiB (mean871, gcd256): 48.9 -> 3.9ms
  e01 (12.4x), 59.0 -> 7.5ms e05 (7.9x); census size -81B vs tip.
  True-period tiles (gcd>=65536) stay routed: RAM11 measured stitch
  +2478B over Apple on its heavier-corrupt pool tile (mean~928,
  gcd 393216) — a blanket [850,995) widening was tested and
  **rejected** for that reason (my replica tile at mean866 passed
  stitch at -5530B vs Apple, but the bedded ladder measurement
  wins). nt16-class (mean882, gcd65536) stays whole-ST.

### 3. `lzmesh_mt_pool_frag`: gate 75% -> 20%, early reject 50% -> 5%

Heavily diluted fragment pools violate at tip thresholds: invented
pool70-16MiB (70% exact 4KiB fragments) chunked = **+17457B (e05) /
+8690B (e09) over Apple**; whole-stream passes (-4191/-13567B),
forced stitch still fails (+16385/+7492B). Its hit rate is in
[20%,50%): gates of 75/60/50% all miss it (50% is unreachable due
to the old early-reject). At the shipped 20% gate it routes whole
(86/75ms — a 4-5x speed cost on that class, paid for size).
Census2 impact: zero cells flip (all census classes measure <=2%
or >=88% hits; final diff same 559 / shrank 1 / grew 0 with all
three fixes). Raising the gate to 85% was tested and **rejected**:
pool90-16MiB un-routes and violates (+21279B e05). The band is
load-bearing both ways; 20% keeps the 85%-side failure out while
covering the diluted-pool side.

## Scaling curves (tip code, pre-fix routing; workers {1,2,4,8,16,32})

54 cells (6 shapes x {8,16,64}MiB x e01/e05/e09), min-ns, decode-ok
and hash-identical across all worker counts in every cell, Apple
size viol 0 in all 54. Mean speedups vs w1:

| group | sp8 | sp16 | sp32 |
|---|---|---|---|
| words | 4.01 | 3.93 | 3.99 |
| mixed | 4.85 | 5.44 | 5.46 |
| inc (tip routing, see fix 1) | 1.36 | 1.37 | 1.38 |
| runs | 3.58 | 3.88 | 3.98 |
| per64k (cls2 whole-ST) | 0.99 | 1.01 | 0.98 |
| pool | 2.57 | 2.80 | 2.78 |
| by size 8MiB / 16MiB / 64MiB (sp8) | 2.25 | 3.54 | 2.88 |

Knees and ceilings, honestly:

- **Chunk-count ceiling dominates at 8MiB.** Auto chunk is the 2MiB
  floor, so 8MiB = 4 chunks: words-8MiB sp8 = 4.09 (every level),
  mixed-8MiB sp8 = 2.5-2.9. Workers beyond nch idle. 16MiB = 8
  chunks (words sp8 6.4-7.3). This is geometry, not cores.
- **w16 gains only where nch >= 16** (64MiB chunked cells):
  mixed-64MiB sp16/sp8 = 1.26-1.30, pool-64MiB-e01 1.30,
  runs-64MiB 1.13-1.29. Elsewhere sp16 = sp8 (chunk-bound).
- **w32 never gains** (mean sp32/sp16 <= 1.02 in every group):
  oversubscription knee is the 18 physical cores; 32 workers on
  chunked = pool gates idx<32 over 18 pool threads, on stitch =
  32 spawned threads timesharing 18 cores. Shipped cap stays 8
  (public `lzmesh_encode_ex` clamp is API; raising it is an owner
  API decision — measured upside would be only the 64MiB-chunked
  1.3x above, and default-on-8 already saturates <=16MiB cells).
- **Flat cells are routing, not scaling failure:** 19/54 cells have
  sp8 in [0.9,1.1] because geometry routes them whole-ST (per64k
  cls2 all levels; pool e05/e09 cls4; words-64MiB cls3; inc>=16MiB
  cls3 **false positive**, fixed above; runs-8MiB e01 cls2).
  Whole-ST cells ignore workers by construction.
- **inc knee at w4** (inc-8MiB e05: 38.3 -> 20.9 -> 16.5 -> 16.5ms
  for w1/2/4/8): incompressible parse is hash-insert random access
  + RAW streaming; at the knee effective traffic is ~1GB/s, two
  orders below DRAM bandwidth — the ceiling is cache/TLB pressure
  on the finder tables plus the serial geometry/drain fraction,
  not memory bandwidth. Mixed-64MiB scaling to 10.6x at w16 shows
  the machine/core ceiling is not hit by compressible parse work.
- **Serial fractions cap stitch classes:** per64k whole-ST parse is
  1.4-26ms of mostly serial work (1-3 toks); runs stitch phases at
  16MiB e05: parse 6.7ms / split+meas 2.8ms / valid 0.3ms of 9.8ms
  (`LZMESH_R11_TIME`). Amdahl, not thread overhead, bounds these.

Post-fix inc scaling (shipped code): inc-16MiB e05 w1 54.1ms ->
w4 16.2ms -> w8 15.3ms -> w16 15.1ms (same w4 knee, now reachable);
inc-64MiB e09 w1 868ms -> w8 197ms.

## Geometry sweeps not shipped (measured)

- **Chunk floor 2MiB -> 1MiB** (`LZMESH_MT_CHUNK_MIN`): 1.3-2.7x
  faster at 8MiB (nch 4->8 load balance; words-8MiB e01 12.7 ->
  7.6ms), census2 viols still 0 — but 22 census cells **grow**
  vs tip (+231B mixed-8MiB e01 .. +28096B pool-16MiB e01; margins
  vs Apple shrink accordingly) and census `port_enc` total barely
  moves (6.19s G1 -> 6.11s). Rejected under the
  size-equal-or-smaller-vs-tip clause + the PERFMTGEO precedent
  (256KiB chunks lost +348% on texttile). Revisit only as an
  explicit size-margin trade.
- **Chunk 4MiB/8MiB/16MiB**: slower everywhere tested (nch < workers;
  16MiB chunk at 64MiB = 4 chunks, 3-6x slower than auto). Auto
  `clamp(n/32, 2MiB, 4MiB)` snap-256KiB stands.
- **Stitch chunk** (forced-stitch sweep 1/2/4/8MiB on runs/per64k/
  words): 1MiB and 2MiB within noise of auto; 4/8MiB slower. No change.
- **run-heavy gate 50% -> 30%**: runs30-16MiB un-routes to stitch
  but 3.7x *slower* (59.9 vs 15.9ms e01; stitch serial phases on
  token-rich input). Rejected; 50% stands.
- **pool_frag gate 85%**: violates pool90 (+21279B). Rejected (above).

## Thread lifecycle: persistent pool vs spawn

Structure today (`port/src/lzmesh_enc.c`): the **chunked driver
already uses a persistent pool** (`lzmesh_mt_pool`, pthread_once,
2MiB stacks, QoS USER_INITIATED, threads = perf-count fallback
`hw.ncpu` capped 8; jobs serialize on `job_mu`). The **stitch path
spawns per call** at 4 sites: parse workers (all `workers` threads,
8MiB stacks, main idles), validation (`workers-1`), C1 entropy
pmap (`nw-1` per phase per arm), split arms (1). Spawn microbench
(same 8MiB-stack attr, this machine): **17-20us per thread**
create+join serial wall; a 7-thread batch = ~118us; 31 threads =
519us. Per stitch call that is ~0.3-1.2ms against call times of
7-112ms at production sizes (>=8MiB, the only size where stitch
routes by default): parse-phase spawns are 0.14ms of 5.3-6.7ms
(runs-16MiB), validation spawns ~0.12ms of a 0.26ms phase (1.5% of
call), pmap spawns ~0.7-1.2ms of 30-43ms split+meas (words-16MiB
forced stitch). **Pool=nogo**: expected saving <=3% on
stitch-routed classes, ~0% elsewhere, against real deadlock risk
(chunk0's measure pmap-submits from inside the parse job — a
single shared pool needs per-generation ack accounting or a serial
chunk0 measure to avoid corrupting the outer job's done-count).

Small inputs: below the 8MiB MT threshold no threads exist at all
(whole-stream; w8 env is a no-op — verified identical times/hashes
at 256KiB-4MiB). Forced-chunked at 1MiB (threshold overridden) runs
1.3-2.2ms/call through the pool — submit/wake overhead is inside
noise there. Forced-stitch at 1MiB is slower than whole for
words/pool (6.1 vs 4.3ms) but that is serial stitch phases, not
spawn cost; production never stitch-routes below 8MiB.

Fork-safety note (existing, unchanged by this lane): the chunked
pool is created once per process; a fork during/after a chunked
encode leaves the child with pool state (`n>0`, mutexes possibly
locked by dead threads) but no worker threads — a subsequent
chunked encode in the child would wait forever. This hazard
pre-dates PERFMT2 and is not worsened (no new threads were added).
A future pool lane should add a pid-guard lazy reinit in
`lzmesh_mt_pool_submit` (reinit mutexes/cond + respawn when
`getpid()` differs from the init pid; safe because the child is
single-threaded at fork return) and a fork-mid-encode test;
document "do not fork while an encode is in flight" until then.

## Gates (final code, this session)

- census2 full (`batch_driver --full`, live Apple): **564 cells,
  viols 0, dualfail 0, fullfail 0**; vs tip same 559 / shrank 1 /
  grew 0.
- Determinism: words16-e05, runs16-e01, per64k64-e09, pool16-e01,
  inc16-e09, mixed8-e05 identical bytes at w1/w2/w4/w8/w16.
- Scaling grid: 54 cells x w{1,2,4,8,16,32} all decode-ok,
  hash-identical per cell, 0 size viols vs Apple.
- `make test` (BUILDDIR in scratch): ROOT-TEST-GREEN, rc=0.
- ASan+UBSan subset: 99 cells, viols 0, rc=0, clean.

## Files changed

- `port/src/lzmesh_enc.c` only (3 detector/geometry fixes above;
  comments updated at each site). No header/API change; workers cap
  8 unchanged; stitch/chunked thread structure unchanged.
- This `REPORT.md` (replaces readj12's at tip, per lane convention).
