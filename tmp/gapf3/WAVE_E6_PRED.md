# WAVE E6 predictions (L5-shutoff probes, committed pre-run)

E4f quota-vs-rate (2 cells): 140 L5-queries @2048+i*112 (block1-sized
  ~18KB input) take+fullkill. P-E4f: ~70 takes (50% rate, NO quota).
  If ~45 → quota model.
E4f2 state-vs-bytes (2 cells): A9-L5's block-2 slice (pos 16307..33000)
  re-encoded FRESH + its query-killed control. P-E4f2: fresh-slice takes
  ~50% (STATE-dependent: warmup/load) vs 0% in-situ. If 0% → bytes.
All MOK=1 term=1.
