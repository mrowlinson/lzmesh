# RAMSCRATCHBOUND — recalibrate lzmesh_encode_scratch_size_ex bounds

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramScratchBound/wt/r`, branch
  `lanes/ramScratchBound` off `5a8dc4169`. Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ramScratchBound/tmp-api-tmp/`
  (harness in `work/`: `meas.c` tracker harness, `census_check.c`).
- Scope: bound functions only in `port/src/lzmesh_enc.c`
  (`lzm_build_bound`/`lzm_h6_bound`/`lzm_sat_mul` new, `lzm_chunked_bound`,
  `lzmesh_encode_scratch_size_ex`). No API signature changes. No other file touched.
- Machine: Apple silicon (M5 Max class per sibling lanes), macOS, stock cc -O2.

## Defect (pre-fix, measured this lane, seed0 ST grid 8 shapes x 9 sizes x lv1/5/9)

Tracker high-water (`lzmesh_internal_ws_last_peak` with oversized scratch,
fallback-count delta at query-size scratch) vs query at base `5a8dc4169`:

- ST: 71/216 cells undercovered (query/peak < 1), worst 0.278
  (mixed@256K e05: query 3.52 MB vs peak 12.64 MB).
- e09: 0.70-0.93x at >=1 MiB (all shapes; peak is capacity-driven:
  5.42 B/B at 64 MiB, +8.35 MiB intercept from the hb=21 big[] table).
- e05 runs/mixed: 0.28-0.86x (E05SCHED keep-best second build + first-build
  token-growth transients unmodeled; mixed peaks reach 48 B/B at 256 KiB,
  11-15 B/B at large sizes across seeds).
- e01 dense4: 0.71-0.72x at 4-16 MiB (prev[] 4 B/B uncapped there).
- MT-default: pool (cls=4, chunk n/2 cap 8 MiB + prime_all 16 MiB) peak
  exceeds the geo-chunk bound (pool@32M e09: peak 330 MB vs query 213 MB);
  retained-mode staging (sumcaps) exceeded the old 0.62*n staging term.
- Matches ramHWM R11 §8 classes (e09 under, e05 runs/mixed under, e01 dense
  under at 4-16 MiB); absolute ratios differ where this lane's shapes/seeds
  are more adversarial (mixed family). All undercovering cells still encoded
  byte-identically via malloc fallback (fb>0, ident=1 pre-fix too).

## Fix

`lzm_build_bound(cl, prime, lv)` rebuilt from the measured envelope
(max peak over shapes x seeds per (lv,size); see tables below):

- e01: `7.15*cl + prev_alloc(cl+prime) + 1 MiB + prime/8`, max with h6 term.
  `prev_alloc(span) = 4*span` for span <= 16 MiB else 32 MiB (masked ring,
  `LZMESH_PREV_CAP_ENTRIES`). Captures the 11.15 -> 7.15 slope drop.
  h6 term (unchanged formula, now inside build bound for all cl):
  `2^clamp(bits(cl)+2,10,22)*8 + 1 MiB` — matches measured incompressible
  peaks byte-exactly at 256K/512K/1M/2M (8/16/32/32 MiB).
- e05: `max(13.6*cl + 12 MiB, 17 MiB if cl >= 256 KiB) + prime/8`.
  13.6 B/B is the multi-seed first-build token-growth envelope
  (toks x2 growth with old vector live + lane growth + snapshots;
  runs' keep-best window peak = e09-baseline + tmp buffer = 6.42*cl+8.35MiB
  is subsumed). Seed variance at fixed (shape,size) reaches 5x (content-path
  dependent: p27-online/spendfix arms), hence the proportional term.
- e09: `7.10*cl + 8.8 MiB + 2.125*prime`.
- Chunked: staging `0.62*n` -> retained-mode sumcaps `n + n/64 + 4096*nch`
  (streaming slots+spill are budgeted to sumcaps in the driver);
  simultaneous builds `per_worker * min(workers, nch)`; saturating mul.
- Pool cls=4 term (e05/e09, MT on, n >= threshold, no forced chunk):
  geometry mirrored from `lzmesh_mt_geometry2` cls=4 arm
  (chunk = clamp(snap(n/2), cmin, 8 MiB), prime = min(n, 16 MiB)),
  own staging/fixed, margin +8% (prime_all extrapolates Aprime past
  prime<=chunk; measured pool@48M e09 peak sat 0.5% over the +1% bound,
  now 1.056x under query run-to-run incl. scheduling variance).
- Margins: geo-chunked +1%, pool +8%, global 5% -> 3%, small-shape fixed
  slack 448 KiB -> 256 KiB (<64 MiB), plus workspace header reserve as before.

## Validation (post-fix code, tracker harness meas.c)

Method per cell: peak = ws high-water with 3*query+64MiB fresh scratch
(fb_huge must be 0); fb_q = fallback-count delta encoding at exactly
query-size scratch via `lzmesh_encode_ex`; ident = bytes(query-scratch)
== bytes(NULL scratch) == bytes(huge scratch). Shapes: words, inc, runs,
dense4, sparse, mixed, pool, periodic (+ adversarial mixedNR, mixRD, dense2).
Sizes 256K..64MiB (9) + intermediate 3/6/12/24/48 MiB spot. Levels e00/e01/e05/e09.

| Grid | Cells | fb>0 | ident fail | min query/peak |
|---|---|---|---|---|
| ST seed0 (11 shapes x 9 x 4 lv) | 396 | 0 | 0 | 1.044 |
| MT-default seed0 | 396 | 0 | 0 | 1.045 |
| ST seeds 111/222/333 (lv159) | 891 | 0 | 0 | (env table) |
| ST intermediate sizes (3-48M) | 220 | 0 | 0 | 1.032* |
| MT intermediate sizes | 220 | 0 | 0 | 1.056 (pool@48M) |
| MT retained mode (dcap=4096, forces retained) seed0 | 396 | 0 | 0 | - |
| MT workers=1 / workers=8 (inc,dense4,pool,mixed) | 216+216 | 0 | 0 | - |

* pre-slope-bump value 1.032 (dense4@3M e01); post-bump recheck 1.041 fb=0.
Retained/intermediate/worker runs at pre-final-slope queries are covered by
monotonicity (final queries >= those) plus the post-bump full ST/MT seed0
grids (396+396, fb=0) rerun on final coefficients.

Envelope ratios query/max-peak (ST, multi-seed 4 seeds x 11 shapes; lv0 excluded):

| lv | 256K | 512K | 1M | 2M | 4M | 8M | 16M | 32M | 64M |
|---|---|---|---|---|---|---|---|---|---|
| e01 | 1.198 | 1.114 | 1.072 | 1.072 | 1.045 | 1.048 | 1.053 | 1.065 | 1.069 |
| e05 | 1.478 | 1.230 | 1.324 | 1.438 | 1.157 | 1.044 | 1.069 | 1.109 | 1.084 |
| e09 | 1.087 | 1.071 | 1.067 | 1.058 | 1.050 | 1.065 | 1.044 | 1.051 | 1.070 |

Envelope argmax shapes: e01 inc (<=2M, h6 term) / dense4 (>=4M); e05 mixed
(<=2M) / mixedNR (>=4M); e09 mixed/mixedNR throughout. e09 envelope sits
1.044-1.087x — within ~5% + fixed header/slack. e01 <=2M and e05 <=512K
ratios >1.1 are the h6/flat-floor terms matching the envelope shape at
those sizes (per-shape ratios for non-envelope shapes are inherently
larger: content-free query bound, same (n,lv) peaks differ up to ~4x
across shapes, e.g. e01@1M inc 32.0 MiB vs runs 7.65 MiB).

Per-cell query/peak extremes (peak >= 1 MiB cells only):
ST max 9.133 (sparse@256K e05, peak 1.95 MiB vs flat-floor query);
MT max 199.861 (runs@16M e05, stitch peak 1.74 MiB vs whole-covering query).
Template-degenerate cells excluded from headline: e00 whole peak = 256 B
(ratio ~5500x), MT periodic stitch peaks ~0.5 MiB at all sizes.

## Byte identity / census2

- Harness ident=1 on every grid cell above (query-scratch vs NULL vs huge).
- Census2 (parent-verify finalcensus2, 564 cells): plen with post-fix lib
  vs pre-fix (base `5a8dc4169`) lib under identical tool methodology:
  564/564 equal. 556/564 also equal the recorded driver plens; the 8
  differing cells (per64k@16M e01/e09 +3B, per1m@8M e01 +1B, longrep@12M
  e01/e05, pool@16M e01/e05/e09) differ identically under base code —
  driver dst-capacity/worker methodology difference, pre-existing.
  Recorded census2 result stands: viols=0, dualfail=0, fullfail=0 (564 cells).
- `make test`: ROOT-TEST-GREEN (full port unit suite + CLI smoke).

## ASan spot

`meas` built -fsanitize=address: shapes words/inc/mixed/dense4/pool,
sizes 256K-4M, levels e00/e01/e05/e09, ST and MT-default: no sanitizer
reports, fb=0, ident=1 on all cells.

## Residual risk

- Bound is content-free; worst-case content beyond the measured
  shape/seed envelope (e.g. ntok/n above the mixed-family envelope via a
  different code arm) can still exceed it — encode_ex then falls back
  per-allocation with identical bytes (header disclaimer unchanged in
  kind). Envelope now covers: 11 shapes x 4 seeds x 13 sizes x 4 levels
  ST, MT-default, retained-dst, worker caps 1/8, census2 inputs.
- MT peaks carry scheduling variance (observed ~1.5% run-to-run on pool);
  worst observed query/peak margin on MT grid is 1.045.
- e00 whole term unchanged (1 MiB; measured whole peak 256 B); e00 MT
  covered by staging term (MT lv0 env ratios 1.06-2.05).
- Queries grew where previously undercovered: e05@64M ST query
  376 MB -> 953 MB (envelope peak 879 MB); e09@64M 311 MB -> 500 MB
  (peak 458 MB incl. mixedNR seed envelope). Callers sizing exact
  scratch by query must budget the larger (correct) sizes.
