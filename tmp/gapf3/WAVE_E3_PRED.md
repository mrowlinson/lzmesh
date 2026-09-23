# WAVE E3 predictions (eviction-clean, committed pre-run)

E4c (4 cells): G∈{100K,1M} x take+kill. Layout: evict-head L64 @64;
  filler head-bank @128 (64B each); filler queries L64 every 2048 from
  4096 (D~2K+, distinct); evict-query L64 @64+G (fillers intact in kill;
  2-filler collateral noted). Readout: Δ = query gain.
  P-E4c: G100K Δ>40 (take: 100K < 262K slots); G1M Δ≈0 (|Δ|<=8: evicted).
  s(gap): survives-100K / evicted-1M.
All MOK=1 term=1.
