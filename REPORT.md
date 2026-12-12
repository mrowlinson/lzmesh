# RAMTOKS — token-storage RAM reduction (presize/segment/pack/peak)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramTOKS/wt/r`, branch
  `lanes/ramTOKS` off `5a8dc4169`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramTOKS/tmp-api-tmp/work/`
  (harness.c = fork-per-encode wait4-rusage HWM + FNV hash, abba.py =
  interleaved tip/new pairs, gen_shapes.py, instrumented enc copy with
  divisor env + ntok dump + tk_init counters, alloc_test.c, mf3.c).
- Machine: Apple M5 Max, shared (sibling lanes live). Interleaved ABBA
  throughout; absolute medians indicative, interleaved ratios cited.
  ST = `LZMESH_MT_DISABLE=1`. Stitch forced where noted:
  `LZMESH_MT_STITCH=1` (+ `LZMESH_MT_CHUNK=2097152` on shapes the
  long-repeat detector otherwise routes away from stitch).
- Scope honored: no decoder/API changes, no detector changes.
  Encoder stitch path only (`port/src/lzmesh_enc.c`).

## Token density (instrumented tip, ST, pass-1 ntok/size)

| shape (16MiB) | E01 | E05 | E09 |
|---|---|---|---|
| words | 0.12290 | 0.12440 | 0.10723 |
| dense4 | 0.15785 | 0.13246 | 0.13200 |
| dense2 | 0.14287 | 0.12156 | 0.12185 |
| mixedseg | 0.06409 | 0.06573 | 0.06573 |
| runmod | 0.00258 | 0.00619 | 0.00640 |
| random / sparserep | ~0 (1-20 toks) | ~0 | ~0 |
| zeros | (run arm, no u37 build) | | |

Presize cap is 1/7 = 0.14286 (+16384 slack). dense4 E01 at 16MiB
(0.15785) and dense2 E01 (0.14287) exceed/sit on the cap: dense4 E01
grows once in production (tkinit 5,061,490 ≈ 2× ntok = grow+reparse).

Field counters (16MiB, per encode): toks with provenance (have=1) =
ntok−1 on every parse shape (words/dense/mixedseg/runmod: 99.9999%);
max litrun seen 16,777,215 (random E05 single lit tok), max plit
6,245,060, max dist 16,611,377 at 16MiB (API bounds: DS_MAX 2^31−1,
dist filter <1e9).

## Avenue 1 — density-sampled presize: NO-GO (HWM Δ ≈ 0 measured)

Divisor sweep on the instrumented build (presize = size/div + 16384,
div ∈ {7, 28, 112}, 16MiB ST, fork HWM = child ru_maxrss bytes):

- runmod E05: RSS 31,145,984 B at div 7, 28 and 112 — identical.
  Presize virtual 38.6MB (div7) vs 2.4MB (div112) vs predicted
  ~1.7MB touched: untouched malloc pages are not resident.
- words/dense4/dense2 E05+E01: |ΔRSS| ≤ 0.1% across divisors.
- mixedseg E05: div28/112 RSS **+11%** and time +45%/+63% (density
  0.066 > 1/28 cap → grow+reparse; realloc copy peak at grow).
- random E01 div28 −9.6% is the only nonzero cell (other buffers).

Allocator micro-test (`alloc_test.c`, /usr/bin/time -l): malloc
untouched pages cost 0 RSS (mode2/3); realloc-grow 38→77MB peaks at
46MB (in-place) vs malloc+free+touch-42MB peaks at 86MB.

Any presize-only change is bounded by the sweep: RSS HWM saving
≈0.0% while virtual saving can reach −90%+ on runmod-class shapes.
A 64KiB trial-parse probe would add parse cost on every encode and
mispredictions fall into the measured grow penalties (mixedseg
div28: +45% time). NO-GO. Preferring: presize=<ship> would need a
non-RSS (virtual-accounting) gate; under the brief's HWM gate: nogo 0%.

## Avenue 2 — segmented/per-tile toks in stitch: SHIP (streaming form)

Baseline stitch holds every chunk's toks from parse-all-join until
emit, plus flat merged, plus (parallel arms) 2 candidate copies:
live token peak at emit = Σchunk_ntok + merged + 2·merged copies
(e.g. dense4-64m forced stitch: nm=8,888,559 → 142MB per copy).

Shipped (all in `lzmesh_mt_encode_stitch` + helpers):

1. **Streaming stitch**: workers parse with stock atomic stealing;
   each chunk gets a `_Atomic int ready` release-store in
   `lzmesh_r10_worker`; the main thread walks chunks in order,
   spin-waiting (sched_yield) per chunk, and **frees each chunk's
   toks as consumed** (walk is forward-only). Workers joined right
   after the walk on success and failure (join stores next=nch to
   stop fetches). workers==1/spawn-failure: main parses inline
   first, exactly as before.
2. **Parallel-arm merged release**: arm1 copies arm0's pristine
   bytes (`memcpy` source arm0), then `free(merged)` before the
   concurrent splits/measures; serial fallback block guarded by
   `merged != NULL` (hard-failure there now declines the stitch to
   the caller's stock path instead of borrowing pristine merged).
   Emit-phase live copies: 2·merged instead of 3·merged.

Measured variants rejected on the way: tile-barrier parse+stitch
(span16) RSS −6.5..−10.4% at 64MiB but time +8.5% (runmod2-64m,
pairs9) from per-tile straggler waits; prefetch-next-tile +12.0%.
Segmented flat→segments merged not attempted (all consumers index
flat; prior full-segmentation rejection measured ST +5.6%/MT +7.4%).

ABBA HWM (forced stitch, median child RSS, pairs interleaved):
dense4-64m E05 972.1→929.0MB (−4.43%), words-64m E05 957.3→917.9MB
(−4.12%), mixedseg-64m E05 576.8→554.3MB (−3.91%), mixedseg-16m E05
171.8→166.6MB (−3.06%), runmod2-64m E05 530.3→528.2MB (−0.39%),
dense4-64m E01 949.8→953.5MB (+0.39%), periodic-64m MT-default
(production cls1 stitch) 115.9→113.7MB (−1.88%). Live-allocation
accounting (analytic): walk peak Σchunk+merged → ≈Σchunk (then
2·merged at emit vs 3·merged).

## Avenue 3 — token pack 16B→12B/8B: NO-GO (bit budget exact)

Fields at proven ranges use all 128 bits: litrun 31 + mlen 31 +
slot 2 + dist 30 + plit 31 (+borrowed bit30 class) + provenc 2 +
is_new 1. A 12B pack must spill ≥32 bits/token somewhere. The only
spill candidate is plit, but have≈100% of parse toks (counters
above), so a dense 4B plit side array makes 12+4 = 16B — zero
saving plus an indirection on every hot tk_plit read. Narrowing
fields instead contradicts proven bounds (litrun/plit observed to
16.7M/6.2M at 16MiB; API allows size to 2^31−1, dist to ~1e9).
8B needs ≥64 bits spilled — strictly worse. NO-GO, no prototype:
upper bound on saving is 0B/token at equal-or-worse access cost.

## Avenue 4 — grow-retry peak shaving: SHIP parts via Avenue 2; nocopy NO-GO

Growth-site audit (`lzmesh_toks_ensure` + direct sites):

- Parse-retry sites (build pass-1/fixpoint/r10/spendfix/p27):
  contents are dead at grow (deterministic reparse overwrites;
  backups memcpy'd out where restore is needed). Growth 2×+64.
  **Nocopy grow (malloc+free) measured NO-GO**: dense4-16m E01 ST
  (production grow cell) RSS 153.3→192.0MB (+25%), mixedseg-16m
  E05 div28 148.7→158.4MB — Darwin realloc grows in-place
  (alloc_test: 46MB vs 86MB peak), malloc+free pays virgin pages
  while the old zone footprint is still resident.
- spendfix nx buffer: 1.5× with free-before-malloc already.
- Stitch merged (live contents, ensure 2×): peak shaved by the
  Avenue-2 ship (streaming frees + merged release before splits).
- Shrink-to-fit after parse: no RSS effect (untouched tail pages
  not resident, cf. Avenue 1) — not shipped.

## Avenue 5 — e05sched keep-best scratch: NO-GO both options

Wrapper scratch `tmp` = size+size/8+4096 (18.9MB at 16MiB), freed
per call. (a) **Cap shrink to w−1: measured identity break** —
mixedseg-1m E05: tip keeps e09 candidate 447,959B; with cap=w−1
the e09 encode returns 0 and stock 448,378B (+419B) is emitted.
Capacity probe: e09 returns 0 at cap ≤500,000 and 447,959 at
cap ≥510,000 (working-room/ample-formula gates inside the arm
path), i.e. acceptance is not decided by output size alone.
(b) **Reuse**: malloc+free of 18.9MB with opaque touch measures
0.0006ms/pair (mf3.c, 200 iters) vs ≥21ms encodes on this class —
≤0.003%; a retained TLS buffer would hold up to 18.9MB resident
between calls. NO-GO both; scratch unchanged.

## Perf measured (ABBA, tip vs shipped)

Fork-harness interleaved pairs (time = child encode median):

| cell | pairs | new vs tip time | RSS Δ |
|---|---|---|---|
| dense4-16m E05 ST | 9 | −1.47% | +0.05% |
| dense4-16m E05 MT | 9 | +4.30%* | −0.52% |
| words-16m E05 STITCH(f) | 5 | −5.30% | −4.12% (64m cell) |
| mixedseg-64m E05 STITCH(f) | 5 | −3.52% | −3.91% |
| dense4-64m E05 STITCH(f) | 5 | +0.17% | −4.43% |
| runmod2-64m E05 STITCH(f) | 9 | +1.64% | −0.39% |

In-process bench (9 reps, median-of-medians, interleaved rounds):
dense4-16m E05 ST tip 112.6ms vs new 110.7ms (−1.7%); MT 111.2 vs
111.8ms (+0.5%); dense4-1m ST −2.8%, MT +0.9%. (*MT fork cell is
single-rep pairs on a shared box and the chunked path does not
execute the changed code; in-process MT rounds above are the
tighter read.) Words-16m ST block-sequential rounds read +5% once
under load drift; interleaved rounds read −1%. Dense gates: within
noise-or-better. Parent quiet-machine recheck remains arbiter.

## Gates (shipped build)

- **Byte-identical vs tip `5a8dc4169`**: 216 shape cells
  (18 shapes × E00/E01/E05/E09 × ST/MT/STITCH) diff 0; bench corpus
  24 cells (3 files × 4 levels × ST/MT) diff 0; serial stitch paths
  (MT_WORKERS=1, R11_PAR=0) diff 0 included above.
- **Apple battery** (oracle_probe vs port_cli, dual decode in
  framework): smoke tier seeds=3 **PASS**. Full tier seeds=5:
  95 ENC_DIFF cells — **identical count and findings.jsonl on tip**
  (pre-existing residuals; byte-identity to tip ⇒ same viols).
- **make test**: unit suite 61/62 binaries pass; sole failure
  `test_m19_cli_cap` "cli dec env0 walk-full" reproduces
  byte-identically with the **tip** CLI (enc 27B, dec 1024B of
  2048B 'A' input, both builds) — pre-existing in this
  environment, untouched by this change. CLI smoke: PASS.
- **ASan+UBSan**: stitch shapes × {E01,E05} × {stitch,
  workers=1, R11_PAR=0, workers=2} rc=0, output hashes checked
  by harness determinism.

## Files changed

- `port/src/lzmesh_enc.c` (+116/−30): sched.h include; chunk
  `ready` atomic + worker release-store; `lzmesh_r10_launch_t`
  launch/join helpers; streaming stitch walk with per-chunk
  ready wait + free-as-consumed + post-walk join; parallel-arm
  merged release + serial-fallback guard. Plus this report.
  No presize, pack, detector, decoder, or API changes.
