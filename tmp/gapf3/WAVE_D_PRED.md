# WAVE D predictions (committed pre-run)

D1 selection (4 cells): L64 query @5000 + NEAR head D500 + FAR head D4000
  (identical needles) + fillers: both/kill-near/kill-far/kill-both.
  P-D1: NEAR preferred: Δkill-near > Δkill-far ≥ 0; enc(both)≈enc(kill-far).
D2 FRSF grid (5 cells): chained-L64 @spacing s∈{128,256,512,1024,2048},
  n=40K, no kills (nb/kinds primary). P-D2: s128 all-C; s2048 all-R;
  transition (mixed) ∈ {256,512,1024}.
D3 DSYML (5 cells): uniform-A random 8K, A∈{55,63,71}@E05 + A63@E00 + A63@E09.
  P-D3: all C; enc ≈ n·log2(A)/8+~100B monotone in A; E00/E09 within ±20B
  of E05 (no matches anywhere; E00 still Huffmans).
D4 BNDPO (2 cells): B2m-carrier + needle straddling ds1=16826 + early needle;
  take+kill @E05. P-D4: straddle taken (Δ>40); ds1 SHIFTS take-vs-kill
  (budget-spend differs).
D5 H1@L8 (2 cells): k varied-L queries (k=8 vs 12): tok-mode from flags.
  P-D5: k8 → RAW (0); k12 → HUFFMAN (2). (S5.5 test 3: count≤10→RAW.)
D6 L3-needle (2 cells): L200-needle take+kill @E01. P-D6: L1 takes (Δ>150,
  single-hash path). (E05 Δ≈162 known; E09-needle in WE-E5.)
All MOK=1 term=1.
