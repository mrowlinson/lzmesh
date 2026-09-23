# WAVE E2 predictions (E-followups, committed pre-run)

E1b (1 cell): E00-state on qrun-carrier (c3-qrun input). P-E1b: post-words
  DIFFER from near24's 0x2def1f983f5a8 (input-derived, not canary).
  If SAME → constant/canary.
E1c (1 lldb cell, b5b): regs + ret-break post-words for E01-near24.
  P-E1c: x5=0xe01, x4≠0; post30=postc0=0 (matches state-mode). Dispatch:
  OUT OF SCOPE (step-over runs callee — method lesson recorded).
E4b eviction-redo (2 cells): head@64 + noise G∈{100K,1M} + query+10 fillers
  CLUSTERED (same block → block C ⟹ d=11 take / d=10 miss).
  P-E4b: G100K d=25 (take, table 2^18 holds); G1M d=24 (miss, evicted).
All bb MOK=1 term=1.
