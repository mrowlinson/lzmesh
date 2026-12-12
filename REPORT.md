# RAMCHAIN — hash/chain window RAM-vs-size-vs-speed curves; adaptive prev window shipped

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramCHAIN/wt/r`, branch
  `lanes/ramCHAIN` off `5a8dc4169`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramCHAIN/tmp-api-tmp/work/`
  (harness.c, gen_shapes.py, driver.py, sweep.py, eval_adaptive.py, abba.py,
  make_u24.py, make_prev24.py, batch census via evidence `batch_driver.c`).
- Machine: Apple M5 Max, 18 cpu; load 5-7 during measurement (sibling lanes).
  Sizes are exact (deterministic encode); times are medians, ABBA-interleaved
  where stated. ST = `LZMESH_MT_DISABLE=1`. RSS = process `ru_maxrss` from the
  harness (includes harness src+dst buffers; deltas between variants on the
  same harness are the signal; untouched malloc pages do not count in RSS).
- Shapes (census2 `gen()` semantics): words, pool, longrep, periodic1m,
  dense4, mixed, runs at 8/16/64MiB; beds at 32/64MiB: bedlag{6,12,20,28}m
  (64KiB random block duplicated at lag L in words sea), bedshortfar20m
  (24B needle at lag 20MiB), bedincfar20m (inc sea + 64KiB block at lag 20MiB),
  bedmiss6m (14B needle at pos≡8 mod 16, lag 6MiB — stride-evading by
  construction at stride 16/32; sampled grid here is 256+ at 64MiB).

## 1. Inventory — every live table (formula, lifetime, MT duplication)

All in `port/src/lzmesh_enc.c` (`lzmesh_u37_build` unless noted). Tok record
`lzmesh_u37_tok` = 16B (packed two u64).

| table | entries × bytes | cap formula | lifetime | per MT worker |
|---|---|---|---|---|
| toks (all levels) | `min(n, n/7+16384)` × 16B, grow ×2 on fill | presize divisor 7 (perfRAM5) | whole build | at chunk geometry (~2.35B/chunk-byte) |
| head[] (L1) | `2^hb` × 4B i32 | `hb=min(18, ⌊log2(n+1)⌋+5)` (`lzmesh_u2_hash_bits`) | whole build | chunk hb (≤1MiB at 4MiB chunk) |
| prev[] (L1) | span×4B stock; ring `2^23`×4B=32MiB when span > 2^24 pos (PREVDISP) | thresh `1<<24` positions; **adaptive ring now (below)** | whole build | span = chunk+prime ≤ 8MiB pos → ≤32MiB, never masked |
| big[] (L5/L9) | `2^hb` × 4B u32, pos in bits 0..30, established tag bit31 (perfFIND) | hb cap 18 (L5) / 21 (L9) | whole build | chunk hb |
| small[] (L5/L9) | 4096 × 4B = 16KiB const | `LZMESH_U2_H3SIZE` | whole build | same 16KiB |
| i5v+i5m+ysp (L9) | 3 × n × 1B | `lzmesh_i5_on` (level 9 only) | whole build | 3×(chunk+prime) |
| l5vis (L5) | `(n+7)/8` × 1B bit-packed | WA4-VISWIN5 | parse-local (L5 + p23 online) | (chunk+prime)/8 |
| i5v-span landing vis[] | 16384 × 4B = 64KiB const | `LZMESH_RAM7_LAND_CAP` | whole build | 64KiB |
| stored (L1) | 1B (calloc stub; RAM7) | — | whole build | 1B |
| b64blk (p23 L5 online) | `(n/64+2)` × 4B | RAM2 blocked prefix | parse (p23 ctx, realloc) | chunk-sized |
| p23 journal | presize `min(n/256+8192, 262144)` × 8B (≤2MiB), realloc-doubling | RAM2; TLS, freed at build end | p23 online parse | per worker thread TLS |
| emit lanes (eb) | grow-on-demand, ≤ output size | `lzmesh_emit_ensure` | whole build | per chunk emit (≤ cap0(cl)) |
| zedge runs | 2×u32 per zero-run (content-sized), lazy | `lzmesh_zedge_*` | build | per chunk |
| snap segments | detached 4096-tok chunks × 64KiB + slots ~16B/4096 toks | perfRAM8b aliasing (toks0/wa_best only) | fixpoint parses | per worker |
| geometry detectors (MT dispatch only, transient) | long_repeat `2^18`×4B=1MiB; win32 tables 65536×(8+4)B×2 ≈ 1.5MiB | HB=18 / tsize 65536 | freed before encode workers run | shared (dispatch thread) |
| chunk staging (MT) | slots `ceil(workers/2)` × cap0(cl)=cl+cl/64+4096, spill-budgeted | perfRAM6 ring | chunked encode | shared pool |

Actuals (ST, analytic live allocs at peak ≈ toks+tables+prev/i5; harness RSS
in inventory log). At 64MiB: toks 146.6MiB all levels; L1 prev ring 32MiB
stock (span>16MiB) + head 1MiB; L5 big 1MiB + l5vis 8MiB; L9 big 8MiB +
i5v/i5m/ysp 192MiB. At 16MiB: toks 36.8MiB; L1 prev stock span 64MiB (not yet
masked!); L9 i5 trio 48MiB. At 8MiB: toks 18.6MiB; L1 prev 32MiB span; L9 trio
24MiB. S4 shipped bound (`lzm_fit_ab`): A = 7.29 B/B (L1), 5.31 (L5), 4.29 (L9)
× n + B≈1.4MiB (L9 B≈8.4MiB), +5% margin — fitted to tracker maxima; the
adaptive ring (≤ stock) keeps that bound valid (still an over-estimate by up
to 24MiB on picked cells; the size-only query cannot profile content).

MT duplication: chunk = clamp(n/32, 2MiB, 4MiB) snapped 256KiB; prime ≤
`prime_cap` = min(4MiB abs, chunk×1000‰, floor 256KiB); workers =
min(8, perf-cores, env, `1024MiB / (37·chunk + 5·prime_worst)` transient
clamp). Per-worker live ≈ build bound at (chunk, prime): toks ~9.3MiB at
4MiB chunk + prev ≤32MiB (L1, span≤8MiB) or i5 trio ≤24MiB (L9). MT chunks
never dispatch masked prev (span ≤8MiB < 16MiB thresh) — adaptive profile
runs only on whole-stream builds, once.

Measured RSS spot (ST→MT, harness): words64 e01 265.2→265.0 (routed whole),
pool64 e01 198.9→280.5 (chunked MT higher RSS: 8 workers × chunk builds),
pool64 e05 183.4→149.2, mixed64 e05 579.3→198.3 (ST fixpoint reparses vs MT
chunked), periodic64 e09 273.9→274.0 (routed whole). Full 63-cell table in
scratch `results/inventory.json`.

## 2. Cap sweeps (ST; size delta vs tip and vs Apple; knees)

Prev ring sweep: variants `prev{L}` = CAP_LOG L (ring bytes 4·2^L: prev18=1MiB
… prev24=64MiB), THRESH_POS also = 2^L so the cap binds at 16MiB too. e01 only
(prev exists only at L1). Δtip at 64MiB (bytes; negative = smaller than tip):

| shape | prev18 (1MiB) | prev20 (4MiB) | prev21 (8MiB) | prev22 (16MiB) | prev24 (64MiB) |
|---|---|---|---|---|---|
| words | −12 | 0 | 0 | 0 | 0 |
| pool | +368,660 | +169,836 | +113,963 | +59,231 | −30,176 |
| longrep | +2,519,705 | +2,519,710 | +2,519,710 | +2,062,550 | −508,041 |
| periodic1m | 0 | 0 | 0 | 0 | 0 |
| dense4 | 0 | 0 | 0 | 0 | 0 |
| mixed | −29 | 0 | 0 | 0 | 0 |
| runs | 0 | 0 | 0 | 0 | 0 |

Knees: five shapes are flat at every cap ≥1MiB ring (Δ=0). Pool is gradual
(no knee; ≈ +59..369KB vs tip, but −2.5..−2.9MB vs Apple at every cap).
Longrep is the sharp one: useful distances live in (4MiB, 16MiB] positions —
prev22 (4MiB pos window) gives up +2.06MB vs tip, prev24 (16MiB pos) gains
−508KB vs the tip's 8MiB-pos window. At 16MiB the same shape ordering holds
(prev24 = stock there: Δ0 by construction). Beds (32/64MiB, e01): every cap
≥1MiB ring is within ±15B of tip on bedlag{6,12,20,28}m / bedshortfar20m and
exact on bedincfar20m (lags >8MiB pos are outside even the tip window; the
6MiB-lag block is taken via near anchors / rep paths at all caps). All bed
cells ≤ Apple at every cap (worst margin: bedlag6m64 −208,852 vs Apple).

Hash sizing sweep: `hash{d}` = hb cap ±d (L5/L1 cap 18±d; L9 cap 21 clamped).
Δtip worst cells at 64MiB: hash−2: dense4 e05 +721,687 (**+596,169 vs Apple —
violation**); hash−1: dense4 e05 +251,566 (**+126,048 vs Apple — violation**);
hash+1: worst +21B (dense4 e05 −123,404 vs tip, a gain); hash+2: Δ0 worst.
Time: ± variants slower under load (memset/cache), ratios 0.9–1.8× noisy —
no time win anywhere. **Hash-table shrink is NO-GO** (dense4 e05 breaks
size≤Apple at both −1 and −2; the SRAM saving would be only 0.5MiB (e05) /
2MiB (e09) anyway). Hash growth is anti-RAM; not shipped.

## 3. Adaptive prev window (shipped)

Design (`lzmesh_prev_adaptive_win`, `port/src/lzmesh_enc.c`): only on masked
L1 whole-stream builds (span > 16MiB positions). Sampled profile: stride 64
doubled until ≤65,536 samples (stride 1024 at 64MiB, 512 at 32MiB); 7B key
(`load_n|1`) in a direct-mapped 2^18-slot table (keys+poss overlay the toks
allocation — allocated first on this path — with lazy 512-slot page init via
bitmap, so untouched toks pages stay untouched; alloc-fail → stock ring).
Log2 histogram of last-occurrence distances over sampled hits. Window =
smallest 2^lg entries, lg∈[20,23], whose beyond-window hit count (bins ≥ lg)
≤ max(8, nhit/4096); else stock 2^23. Runtime mask reaches the EOF masked
bodies via one `_Thread_local` set per build (11 index sites + 3 age tests);
stock bodies untouched. `LZMESH_PREV_WIN_LOG=18..23` pins the window for
A/B (unset = adaptive). Content-only + f(n) stride ⇒ deterministic and
worker-invariant (verified below). A match of length ≥ stride+7 always
contains sampled anchors in both copies; shorter far matches can evade —
beds gate exactly that (bedmiss6m: profile identical to words, window stock
by tail count, size = tip, −211,127 vs Apple).

Iteration history (measured, rejected): max-distance×4 rule → stock window
on every shape (tail-dominated: dmax 50MiB even on words). Tail-count rule
nhit/2048 at stride 32 → longrep lg22: +2,062,550 vs tip, −682,265 vs Apple,
+24% ST time — shipped rule tightened to nhit/4096 @ ≤65,536 samples, which
puts longrep/words/mixed/runs/dense4/beds on stock and only pool+periodic on
a smaller ring:

| cell (64MiB e01) | pick | Δ vs tip | Δ vs Apple | RSS tip→adaptive |
|---|---|---|---|---|
| pool | lg21 (8MiB ring) | +113,963 | −2,762,966 | 198.9→~177MB |
| periodic1m | lg21 (8MiB ring) | 0 | 0 | 78.8→~84MB* |
| words/longrep/dense4/mixed/runs | lg23 stock | 0 | ≤0 (see eval) | ≈tip |
| bedlag6/12/20/28, bedshortfar, bedincfar, bedmiss (32+64MiB) | lg23 stock | 0 | ≤0 | ≈tip |

*periodic RSS rises ~5MB despite −24MiB ring allocation: ring pages are
mostly untouched by the sparse parse (untouched pages don't count in RSS),
while profile touches ~2-3MiB of toks-overlay pages. Allocation/footprint
cut is real (−24MiB); RSS cut is ~0 on this shape. Pool RSS cut −22MB
(−11% process, ≈−19% library-only est. 198.9−71MB harness buffers).

**Disclosure (brief-mandated):** size grows vs tip on exactly one measured
cell — pool64 e01 +113,963B (+1.6%) — while remaining −2,762,966B vs Apple.
Everywhere else adaptive is byte-identical to tip (all other shapes/beds at
16St/32/64MiB, and census2 below). Time (ABBA interleaved, ST, median of 5):
win23-vs-tip 0.99–1.04 (TLS threading ≈ free); adaptive-vs-tip: periodic64
e01 +8.5% (9.3→10.1ms; profile ≈0.8ms on a 9ms parse), pool −1.0%, words
−0.3%, dense4 +0.4%, longrep +1.1%, mixed +2.1% — all within load noise
except periodic, whose absolute cost is +0.8ms at 64MiB.

Gates:
- `LZMESH_PREV_WIN_LOG=23` ⇒ byte-identical to tip on words16/pool64/
  longrep64/periodic64/dense16 e01 (encdump cmp) — threading proof.
- Beds + shapes eval (`eval_adaptive.py`): all cells ≤ Apple (equality only
  periodic1m and bedincfar20m, where tip also equals Apple).
- Determinism: MT workers=1 vs 8 encdump identical (words/pool/periodic64
  e01); whole-routed shapes MT==ST identical.
- census2 (evidence `run_census2.py` + `batch_driver` rebuilt on lane
  sources, `--full` dual): **564 cells, viols=0, dualfail=0, fullfail=0** —
  in both default (MT) and `LZMESH_MT_DISABLE=1` modes.
- `make test` green (ROOT-TEST-GREEN).

Residual risk, stated plainly: the tail rule is empirical. An input whose
useful far matches are all < stride+7 long, numerous enough to matter, with
Apple slack thinner than their total value, could grow past Apple where tip
did not. Beds (lag6..28MiB blocks, 24B needles at 20MiB, stride-evading 14B
needles at 6MiB, inc-sea far block) plus census2 (564 cells incl. per1m64 /
per64k64 e01 legs on the masked path) found no such cell; pool's far tail is
the only measured growth and it sits 2.76MB under Apple. Profile cost is
bounded (~65K probes, ≤3MiB touched pages, ~1ms at 64MiB).

## 4. Entry-width shrink (measured, not shipped)

big[] u32 → packed 24-bit pos + tag (epoch-reconstruct decode; sim variant
keeps u32 storage, truncates stored pos to 24 bits, reconstructs epoch from
query pos — semantically = 3-byte storage + separate tag bitmap):
byte-identical to tip at 8MiB all levels (pos<2^24, exactness check);
at 64MiB size Δ: dense4/longrep/periodic/words +0B (e05+e09), pool64
+10,136B (e05) / +16,600B (e09), words64 e09 −1B. Time ≈ neutral in sim.
True 3-byte storage saves 25% of big[] = 0.25MiB (e05 hb18) / 2MiB (e09 hb21)
— ≤0.5% of e09 HWM — and the tag would move to a bitmap, re-incurring the
RMW cost perfFIND just removed (+6..10% measured there). **NO-GO.**

prev[] u32 → u24 delta (masked bodies only; sentinel = chain-end for
delta ≥2^24−1, exact for all in-window links): byte-identical on
words/longrep/dense4/periodic64 e01, pool64 −7B vs stock-window reference.
Time +6..9% sequential (words64 328.5→348.8ms med, dense4 304.1→332.9ms;
enc/dec arithmetic per link/walk step). Saving would be 25% of ring:
−8MiB at stock window, −2MiB at adaptive lg21. **NO-GO** (time cost ≫
value; also needs typed-array refactor across masked signatures).

## Verdict

Adaptive prev window **ships** (pool/periodic lg21 picks; stock elsewhere):
ring allocation −24MiB (−75%) on picked cells, pool64 e01 RSS −11%, zero
measured growth vs Apple anywhere, one disclosed +114KB-vs-tip cell still
2.76MB under Apple, time cost ≤+2% except periodic e01 +8.5% (+0.8ms abs).
Hash shrink, big-u24, prev-u24: measured NO-GO (above).

RAMCHAINDONE curves=<in report> adaptive=ship ramcut=11% gate_viols=0
