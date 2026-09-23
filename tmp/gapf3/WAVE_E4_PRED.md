# WAVE E4 predictions (eviction N=40, committed pre-run)

E4d (4 cells): G∈{100K,1M} x take+fullkill. 40 eviction pairs (L64 heads
  @64+i*3072, queries @+G); distributed L64 fillers every 2KB w/
  programmatic ±128 clearance around eviction sites (fillers intact in
  kill). Readout: takes = Δ/55.
  P-E4d: rate100K > rate1M: takes100K ≥ 20/40; takes1M ≤ 10/40.
  s(gap) 2-point lottery-averaged fit. Kills ONLY eviction-queries.
All MOK=1 term=1.
