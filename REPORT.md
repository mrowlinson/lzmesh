# POOLSTITCH — MT path for fragment-pool class (cls=4), kill whole-route trade

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/poolstitch/wt/r`, branch
  `lanes/poolstitch` off `7afc21cf3`. Scratch: lane scratch only
  (TMPDIR=`.../poolstitch/tmp-api-tmp`; builds under WT `build/`).
- Foreground only. Detector thresholds, decoder, API: untouched.
  READJ12 whole-route kept as fallback (chunked decline -> whole, and
  `LZMESH_MT_DISABLE=1`).

## Verdict: SHIP (a) — chunked MT + full-prefix prime for cls=4

Pool 16MiB census cell, production path (default env):

| level | Apple | whole (tip) | shipped MT | shipped vs Apple | shipped vs whole |
|---|---|---|---|---|---|
| e05 | 1886000 | 1880533 (-5467) | 1880795 | **-5205** | +262 |
| e09 | 1884603 | 1875661 (-8942) | 1875888 | **-8715** | +227 |

Wall (in-process ABBA, 9 reps alternating, median): e05 MT 40.6ms vs
whole-ST 68.6ms (0.59x); e09 MT 45.1ms vs 68.7ms (0.66x). Both gates
pass: <= Apple AND MT < whole. Residual vs whole (+262/+227) is
per-chunk emit restart at the single 8MiB boundary; all fragment
matches are reachable via prime.

## Approach evaluation (data first, losers dropped)

Baseline reproduced exactly (tip): chunk2M stock-prime e05 1903977
(+17977 vs Apple), e09 1899747 (+15144); stitch +16791/+13888;
chunk4M stock +4992/+2051; whole -5467/-8942.

- **(a) Enlarged prime (WINNER).** Env probes on tip binary
  (`LZMESH_MT_CHUNK` + `LZMESH_MT_PRIME_MAX/REL`), sizes e05/e09:
  chunk2M+fullprime 1881775/1876845 (35.0/33.8ms in-process);
  chunk4M+fullprime 1881079/1876176 (**27.6/29.8ms**, fastest);
  chunk6M+fullprime 1880920/1876016 (30.3/34.8ms);
  chunk8M+fullprime 1880795/1875888 (40.4/44.5ms, smallest residual).
  Prime-cap sweep at chunk4M: prime<=4M +10459/+10993 vs whole,
  <=6M +4350/+4911, <=8M +1761/+2418, <=12M +546/+515 (= full).
  Shipped geometry: chunk = clamp(n/2, cmin, 8MiB) snapped 256KiB
  (16MiB -> 2 chunks), prime cap = min(n, 16MiB). 8MiB cap bounds
  boundary-restart residual on large inputs while keeping wall
  margin >=1.5x: pool-32MiB variant prodMT 83.4ms vs whole 170.3ms.
- **Stitch + full prime (REJECTED, slower-but-smaller).** Size best
  (+77/+79 vs whole at chunk4M) but wall 96.7/72.9ms vs whole
  74.5/64.8ms (same ABBA run) — fails time gate. Not shipped.
- **(b) Global fragment index / gathered prime (NOT BUILT).**
  Prescan-indexed non-contiguous prime needs per-position dist
  remap inside u37 parse/emit (token dists are virtual-buffer
  relative). (a) already passes both hard gates with 5-9KB Apple
  margin; surgery risk not justified. Revisit only if a >16MiB
  pool cell ever threatens the Apple margin.
- **(c) Per-chunk preferred-lag tables (NOT BUILT).** Parsers have
  no lag-hint API; feeding lags = prime by another name. Subsumed
  by (a).

Robustness (non-census pool variants, shipped path): 8MiB seed777
e05/e09 deltaWhole +101/+158, deltaApple -2218/-5281; 16MiB seed4242
+55/+198, -4031/-14428; 32MiB seed777 +1723/+2031 vs whole but
-8024/-20954 vs Apple (margin grows with n).

## Prototype (only src change: port/src/lzmesh_enc.c, +50/-9)

1. `lzmesh_mt_geometry2` cls=4: returns chunked geometry
   clamp(n/2, cmin, 8MiB) instead of `n` (was whole-route).
   `lzmesh_mt_pool_frag` detector + thresholds unchanged.
2. `lzmesh_mt_job.prime_all` (0 = stock): non-first prime =
   min(off, prime_all) in `lzmesh_mt_encode_one`.
3. Dispatch: cls==4 sets prime_all = min(src_size, 16MiB), threads
   it through `lzmesh_mt_encode_chunked` (new param); chunked
   decline (0) for cls=4 retries `lzmesh_encode_whole` (READJ12
   bytes). Stock transient guard unchanged: e05/e09 finder tables
   are chunk-sized (hb from cl), prime span adds no sized alloc.

## Gates

- Census-v2: batch_driver binary absent on this host; replica
  (same generators/manifest as `run_census2.py`, port_cli +
  oracle_probe subprocesses, dual = cross-decode both ways,
  full = self-decode both sides): **564 cells, viols=0,
  dualfail=0, fullfail=0**. Pool e05 -5205, e09 -8715 vs Apple.
- Determinism: workers 1 vs 8 byte-identical 15/15 cells
  (pool/words/mixed/runs/per64k-16MiB x e01/e05/e09). Roundtrip
  pool e05/e09 OK.
- `make test`: ROOT-TEST-GREEN.
- Byte-identity vs tip (`7afc21cf3` build, stash-compare): 34/36
  neighbor cells identical (words/mixed/longrep/per64k/runs/
  sparse/inc/dense4-16MiB x e00-e09); diffs are exactly pool
  e05/e09 (the intended route change).
- ABBA wall: see table above (prodMT vs wholeST, 9 reps).

No decoder/API changes. Only intended byte changes: pool-class
e05/e09 outputs (1880533->1880795, 1875661->1875888), still
<= Apple with >=5.2KB margin, at 0.59x/0.66x whole-ST wall.
