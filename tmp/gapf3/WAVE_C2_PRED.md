# WAVE C2 predictions (C-followups, committed pre-run)

C1b spacing/shift (4 cells, L5 99q): s∈{112,224,448} take-inputs (d-count)
  + shift+1 input. P-C1b: chaos: shift+1 changes d by >10 vs s112; spacing
  sweep NON-monotone in d/99 (skip-alignment chaos, not density).
C2b bisect (4 cells): n ∈ {16850,16875,16900,16915} B2m-prefix.
  P-C2b: exact flip located ±6B; block1 ds at flip-input = 16826 (prefix-
  causal when input continues); nb flips 1→2 once.
C6b D64-vs-abut (4 cells): L32 single + 10 fillers: D64-nonabut take+kill,
  D112 take+kill. P-C6b: D112 Δ>15 (take); D64-nonabut Δ>15 (take) →
  C6-nontake = ABUT pathology. If D64-nonabut Δ≈0 → D64 BOUNDARY (huge).
All MOK=1 term=1.
