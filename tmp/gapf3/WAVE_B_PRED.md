# WAVE B predictions (committed pre-run)

B1 Q1-skip (6 cells): 4xL32 matches (D~1500, distinct) per input, inter-match
  random gap k ∈ {1,2,4,8,16,32}. Primary: d-count (0..4 takes).
  P-B1: d=4 all k (null: skip=1, every match queried). Falsifier: d<4 at any
  k → skip>1, localize by k-shape.
B2 cap-model (6 cells): periodic-64 pattern n ∈ {10K,30K,100K} + random same n.
  P-B2: periodic nblocks 1/2/~3, ds1 ≈ 9503 const across n (causal prefix,
  02-S5.4.e); random: single R each (enc=in+6).
B3 guard-3 (2 lldb cells): output-write-site census on decode (03§7.5).
  P-B3: 2..6 distinct sites; guard-3 (3rd by first-appearance) exists;
  hits/site uneven (one dominant loop). Positive control: hits>0 else VOID.
All black-box cells MOK=1 term=1.
