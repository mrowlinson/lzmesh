# PRED_W3X (overflow bisect; locked before run)
Basis: W3N2=112 RAW, W3N3=180 COMP (E00 text-s1). Predict single monotone flip F in (112,180].
- Q1: cells at 120,136,144,152,160,176 (E00 text-s1) show RAW...RAW,COMP...COMP with exactly one transition.
- Q2: F in (136,160] (mid guess; H-header amortization ~73b + footers vs 8b/B savings at ~5b/B → breakeven ≈ overhead/(8−5) ≈ 130-160B).
- Q3: all MOK; COMP side modes [2,1,1,0] like N3/N4; RAW side elen=n+6.
