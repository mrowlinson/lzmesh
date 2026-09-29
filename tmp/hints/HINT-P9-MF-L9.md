# HINT-P9-MF-L9 (p9-memo, literature + own-source — encode matchfinder gap)

PROBLEM: port-vs-Apple encode gap is widest at the matchfinder-heavy levels.
Committed numbers (APPLE_BASELINE.md oracle MB/s vs HOTSPOTS-P7.md sec3 port MB/s):

| level/input | Apple MB/s | port MB/s | gap |
|---|---|---|---|
| E09 256K-1M text | 170-207 | 5.2-8.2 | ~25-40x |
| E01 100K alphabet | 330 | 6.9 | ~48x |
| E05 256K alphabet | 207 | 23.7 | ~9x |
| E00 64K | 914 | 15.9 | ~57x (huffman-solve, not matchfinder) |

Port-side cost (HOTSPOTS-P7 H2/H6/H7): u37_parse 43-75% (e09) / 52% (e01),
i5_catchup 30-34% (e09 match-rich), s2_mx_best 29% (e01). P7 showed micro
gains inside this structure ceiling at ~+3% (D2+D7, LANE-P7-MATCHFINDER);
P4's next-bet list stands: store-timing rework (6 stores/byte) or scan fusion.

OWN SHAPE (port/src/lzmesh_enc.c, base 9661aafe):
- 3-tier hash probe per pos: 7B h1 + 5B h2 -> big[2^hb], 3B h3 -> small[4096]
  (u37_slot_best :10921; strict winner-fail=miss, NO fallthrough).
- L9 extras: W9 writer-chain walk via sprev, UNCAPPED (`steps < size`, :10996);
  YF source-gates; flood/span catchup scans with per-pos verdict chains
  (i5_span :11810, serial).
- Every matchfinder change alters TAKES => full/hold/fresh battery gates each
  try. No free restructures; every bet below is correctness-gated.

LITERATURE (mechanisms, all BEHAVIOR-visible — bed takes-IDENT first):
1. ROW-GROUPED hash entries (zstd row matchfinder, facebook/zstd#2494, BSD):
   pack each bucket's recent writers + tag bytes into ONE cache row; probe =
   1 cache-line load + tag SIMD compare instead of pointer chase. Measured
   +24%..+111% on zstd lazy levels 5-12 at SAME ratio (PR table: L9
   35.5->56.2 MB/s, L12 17.2->36.3). Port analog: W9 sprev chain + big/small
   scattered probes -> row-group recent writers per bucket. Biggest single
   literature-backed bet for the L9 gap.
2. CHAIN CAP + NICE-LENGTH (zlib deflate configuration_table, zlib license):
   max_chain_length caps walk depth per level; nice_length stops extension
   early; good_length/max_lazy tune lazy depth. Port analog: W9 walk is
   uncapped; u37_extend has no early-stop. Bed chain-depth histogram first
   (if p99 depth <= 8, a cap is free-ish; correctness-gated regardless).
3. SKIP-AHEAD after matches (LZ4 acceleration/skip-trigger, BSD): skip
   (skipped_bytes>>k) positions without hashing after each match; quadratic
   growth bounds worst case. Port analog: i5_catchup/flood per-pos scans —
   skipback windows already exist (T3); bed skip-coverage vs takes-IDENT.
4. DUAL short+long tables (zstd double-fast, BSD): separate 4B + 8B tables so
   short-match probes skip long hashing. Port analog: cascade fires 7B-load +
   h1 hash on EVERY pos even when the 3B tier wins. Bed tier-win census: if
   h3 wins >80%, a 3B-first reorder (STRICT-semantics-preserving: prove
   winner-fail=miss still holds) skips most 7B/5B hashing.

BEDS (lane runs; bed-only first, no takes change):
B1. tier-win census: h1/h2/h3 win-rate per level x input (decides bet 4).
B2. W9 chain-depth histogram + extend-length distribution (decides bet 2 caps).
B3. catchup/flood pos-visit coverage: % positions fully scanned vs skipped
    (decides bet 3 headroom).
B4. probe cache-miss rate (big[] 2^hb vs LLC): sizes hb by input (beds bet 1
    locality claim; big[] up to 2^21 x 4B = 8MB, LLC-spilling).

VERDICT: gap is structural (3-tier + chains + serial verdicts vs Apple single
pass); no literature 35x exists. Order bets B1/B2 (bed-only) -> cap/skip
studies -> row-group prototype. Expect 10-50% steps, each battery-gated.
Do NOT start from row-group code: census first, else blind.
