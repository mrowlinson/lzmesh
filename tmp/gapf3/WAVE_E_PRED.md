# WAVE E predictions (committed pre-run)

E1 parse-body (4 cells): E01-near24 bb (d_E01 < d_E05=16: single-hash finds
  fewer); lldb encode-side (x0..x5 regs + dispatch-pc + own-scratch words
  +0x30/+0xC0 pre/post); state-mode E01-near24 + E00-near24 (post-words
  nonzero + level-distinct). P-E1: d_E01 ∈ [8,15]; regs sane (x5=0xe01);
  dispatch lands __text; post30/postc0 nonzero, E00≠E01.
E2 take/decoy (4 cells): 3gap-L20x4 take+kill; 1gap-L20x2 take+kill (D2K).
  P-E2: both take (3gap: t+4/d+1 Δ≈60; 1gap: t+2/d+1 Δ≈30; rep-chains).
E3 mod-pattern (2 cells): period-8 + period-64 (x200 reps) @E05.
  P-E3: tiny enc both (<150B); t≤3, d=1 (first period literals + Dp chain).
E4 eviction (2 cells): single L32 + noise-gap G∈{100K,1M} + fillers (d-count:
  d=11 take / d=10 miss). P-E4: G100K takes (d=11); G1M misses (d=10,
  table 2^18=262K overloaded → evicted). s(gap) 2-point fit.
E5 HUF-matrix (2 cells): ACGT-4K @E01 + @E09 (E05 fl=0x412 known).
  P-E5: modes level-independent (fl=0x412 both); enc ±30B of E05 (1437).
E6 tie-full (2 cells): exact-cost-tie (D300+D400 sb5, L64) both+killboth.
  P-E6: Δ≈90B (query + head-head takes). Tie-BREAK: OPEN by construction
  (identical needles ⟹ head-head confound; proof sketch in log).
All bb MOK=1 term=1.
