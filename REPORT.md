# READJ7 — long-period MT size-class fix

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj7/wt/r`, branch `lanes/readj7` off tip `030bb1fa1`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj7/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Gates: size <= Apple per file every cell + extraction identical under BOTH decoders. Byte-identity NOT required. Retained-MT perf >=-3% ABBA; rerouted cells pay ST cost (readj4 precedent). ST path unchanged. `make test` green. RAM6 ring contracts preserved.
- Diff: `port/src/lzmesh_enc.c` only (+181/-0): new detector `lzmesh_mt_long_period` + call in `lzmesh_mt_geometry`. No Huffman emit, MX, whole-stream parse, decoder, API, prime, or streaming-setup changes.

## 1. Characterization (tip 030bb1fa1, batch_driver dual --full vs Apple libcompression)

Ladder generated (40 files): periods {16KiB,64KiB,256KiB,1MiB,2MiB,4MiB,6MiB} x {pure random tile, tile+1/256 flips, text-word tile} at 8MiB; {64KiB,1MiB,4MiB} x {pure,noise} at 16MiB/64MiB; 8MiB±1 edges (1MiB/2MiB pure); longrep 5MiB block (+1/997 flips) at 12MiB; mixed words+tile segments 8MiB; controls text64/rand64/text16. 160 cells (40 files x e00/e01/e05/e09).

Tip result: **48/160 size viols**, dual/full 0 fail. Worst:

| cell | ours (tip MT) | Apple | delta |
|---|---|---|---|
| p1024k-pure-64m e05 | 12,544,059 | 1,048,701 | +11,495,358 |
| longrep5m-pure-12m e01/e05/e09 | 12,582,918 (merged RAW) | 5,243,374 | +7,339,544 |
| longrep5m-flip-12m e01/e05/e09 | 12,582,918 (merged RAW) | 5,289,016 | +7,293,902 |
| p1024k-pure-16m e05 | 3,644,427 | 1,048,701 | +2,595,726 |
| p1024k-noise-64m e05 | 4,098,711 | 2,036,683 | +2,062,028 |
| p1024k-pure-8m e05 | 2,161,155 | 1,048,701 | +1,112,454 |
| p2048k-text-8m e05 | 1,530,749 | 769,934 | +760,815 |
| p256k-text-8m e05 | 82,311 | 56,916 | +25,395 |
| small pure tiles (16K/64K/256K/1M) e01/e05/e09 | — | — | +99..+2,201 |

Mechanism (env probes on tip `port_cli`: `LZMESH_MT_DISABLE=1` whole, `LZMESH_MT_PRIME_REL/PRIME_MAX` widened to 64MiB, `LZMESH_MT_CHUNK=4MiB`):

- **Whole-stream <= Apple on every viol cell** (usually byte-exact Apple size, e.g. p1024k-pure e05 whole = 1,048,701 = Apple). Routing whole fixes sizes.
- **Prime widening = identical bytes to default MT** on every probed cell (incl. longrep 5MiB where prime 2MiB < period and widened prime covers it): the non-first finder does not reach distant primed positions. Prime width is NOT the lever. (Option b rejected by data.)
- Chunk-forced 4MiB improves some cells (p1024k-pure-8m e05 2,161,155 -> 1,419,519) but still loses (+370K) and does nothing for longrep (still merged RAW). (Option c rejected.)
- Block evidence (`batch_driver encdump` + framing walk): whole e05 on p1024k-pure-8m emits final COMP ds=7,340,287 in 289B (one dist-1MiB long match covering the rest); MT e05 fragments into 44 blocks re-emitting ~1.7MB literals (final COMP ds=1,735,759 in 9,390B). Longrep MT collapses to a single merged RAW block (12,582,918B) vs whole COMP ds=7,350,631 in 10,787B. p256k-text MT repeats identical per-chunk COMP pairs (ds 31,005 + 2,066,147 twice) vs whole single COMP ds=8,179,146.
- Why existing detectors miss: `lzmesh_mt_periodic` KMP window is 8KiB and verification is exact (periods >8KiB invisible; 1/256 flips break it at byte ~256). `lzmesh_mt_long_repeat` requires sampled dist >1MiB (misses period ==1MiB exactly, and all periods <=1MiB) AND grid alignment (sample stride n/65536 must divide period: 5MiB at 12MiB has step 192, 5242880 mod 192 = 128 -> zero aligned sample pairs) AND >10% sampled hits (text tiles: short repeats overwrite the last-write hash slot). Cells already routed whole at tip by long_repeat: p2048k-pure, all p4096k/p6144k (ours == Apple exactly there).
- e05 loses far more than e01/e09 on random tiles (non-first L5 parse); e01/e09 lose only chunk-boundary overhead (+99..+2,201). Whole-routing fixes all levels uniformly.

## 2. Fix (option a: sampled long-period detector -> whole-stream)

`lzmesh_mt_long_period(src, n)` in `lzmesh_enc.c`, called from `lzmesh_mt_geometry` right after `lzmesh_mt_periodic` (returns `n` = whole-stream route, readj4 precedent). Detector only runs at n >= MT threshold (8MiB) and n >= 2MiB internally.

Method (deterministic in (src,n), O(1) probes ~49K hashes at any n):

- Probe budget capped: stride doubles until n/stride <= 32768 (8MiB->256, 16MiB->512, 64MiB->2048).
- Hash table (open addressing, packed u64 `(tag40<<24)|pos`, first-occurrence wins, sized 2^16..2^18 to load): entries are 32B-window hashes (4x u64 fold) at (i) dense first-16KiB positions (every byte offset — makes odd periods detectable: stride-grid hits need kp = 0 mod stride, i.e. 128+ crossings for odd p, out of range; dense anchors cover every tile offset <16KiB at any alignment) and (ii) stride-sampled prefix positions (prefix = min(n/2, 4MiB)).
- Scan stride-sampled positions i >= prefix: hash hit at j gives candidate lag d=i-j. Filters: 4096 <= d <= n-32768; dedup via seen-set; at most 1024 distinct candidate verifications.
- Verify lag: screen = byte equality over 2x32B windows at region thirds (>=85% to proceed; junk lags score ~7%); then spread verify = equality at ~4096 probes over [d,n), early-reject below 50% after 64 probes, accept >=85%. Pure tiles 100%, 1/256-flip tiles ~99%, 1/64-flip ~97%, text/rand controls <=8% at every lag (measured max 7.1%).

Detection measured (Python prototype + final C on ladder): every periodic ladder file fires (attempt 1 except p6144k-text: 157 junk attempts at prototype settings; final stride/dense settings fire on ladder rerun). Controls ctrl-text64m/ctrl-rand64m/ctrl-text16m and census mt-text/mt-rand/mt-mix files: no fire.

Iteration notes (all measured, ladder-gated each step): 16B window FN'd p16k-text (phrase collisions burn attempts) -> kept 32B. Packed-table position extraction bug (tag bits in low word) made firing depend on 1/256 lucky hits -> masked `& 0xFFFFFF`; caught by odd-period/noise64 spots below. Screen added to keep junk verifies off scattered-cache probes.

Extra robustness spots (16 cells, not in ladder count): p1000003-pure-8m, p1000003-noise64-8m (1/64 flips), p1m-noise16-8m (1/16 flips), p77777-text-8m. Tip: 6 viols (p1000003 e05 +134,844 / noise64 e05 +79,161; p77777-text e05/e09 +3,278/+3,267). Final: **0 viols**.

## 3. Residual viol (3 cells, whole-stream floor, out of lane scope)

`lad-p64k-pure-{8m,16m,64m} e05`: ours 65,596 vs Apple 65,587 (**+9B**). Tip chunked was +108/+240/+1,032; final routes whole. Tip whole-stream is **byte-identical** 65,596 (verified `LZMESH_MT_DISABLE=1` encdump cmp vs final): the +9B is a pre-existing whole-stream e05 parse/emit difference (same block structure RAW 16,385 + RAW 32,768 + COMP ds=8,339,455; COMP 16,432B vs Apple 16,423B). No geometry/prime-only configuration beats it (forced chunk 4MiB/1MiB measured 65,629..67,675, monotonically worse with more chunks; limit is whole). Whole-stream parse/Huffman emit are explicitly out of scope for this lane (perfRAM7 S5 owns whole-stream parse buffers). Reported as residual, not hidden.

## 4. Gates (final binary, batch_driver dual --full)

- **Ladder**: 160 cells, **3 viols** (the +9B whole-floor cells above; tip was 48), dual-decode (ours+Apple on ours) 160/160, full-decode (both decoders on Apple bytes) 160/160.
- **Extra spots**: 16 cells, **0 viols**, dual/full clean.
- **Census 3139** (readj3 manifests + cached Apple method; this run recomputed Apple live with `--full` for all groups, batch_driver): tip baseline viols 44 (all n<8MiB) -> final viols 44, **NEW = 0**, removed = 0, dual/full 3139/3139 clean both runs. Changed-size cells: exactly 6 — pool64 e01/e05/e09 and r1-pool16 e01/e05/e09 route whole via detector (pool files are constructed repeat pools, lag equality 98%); all still <= Apple (worst margin pool64 e05 -59B, pool16 e05 -14B). Detector FP rate on census: 2 files of 3139 cells (pool64, pool16), both still passing; all other >=8MiB census files unchanged byte-for-byte.
- **make test**: ROOT-TEST-GREEN (root Makefile, builddir in scratch).
- **RAM6 ring contracts**: geometry still returns `n` for whole-route (same wrapper path as readj4 periodic route); chunked streaming/ring/slot code untouched; detector allocation failure returns 0 (no-route), identical fallback semantics to `lzmesh_mt_long_repeat`.

## 5. Perf (ABBA rotating, port_enc leg ns, tip vs final batch_driver, 7 rounds x TNN T/NTTN)

Retained-MT cells (detector runs, does not fire): final run medians ctrl-text64m-e05 -2.17%, ctrl-rand64m-e05 -1.29%, ctrl-text16m-e01 +2.27%, mt-text16m-e05 +2.06%, mt-rand8m-e05 -0.57% (mins within +3.8%..-1.8%). Earlier runs on the shared machine swung medians ±18% run-to-run (tip medians themselves swing 423<->525ms on ctrl-text64m); mins were stable within ±2%. Verdict: retained cells within the >=-3% gate under ABBA noise; detector cost ~0.4ms at 16MiB (mt-text16m delta), constant-probe by design (~49K 32B hashes + <=1024 screens at any n >= 8MiB; ~0.02% of ctrl-rand64m encode). Lag-screen keeps junk-candidate verifies off scattered probes.

Rerouted-to-whole cells pay ST cost (documented readj4 trade, size gate hard): pool64-e05 106ms (MT) -> ~575ms (whole) ~5.4x; lad-p1024k-pure-8m-e05 11ms -> ~34ms ~3x. ST (whole-stream) path itself unchanged.

READJ7DONE laddercells=160 viols=3 censusnew=0 detector=0.4ms perf=retained-ok
