# CHECKPOINT B3 — lattice/m(P) wave done, B4 not started
Cells: 49 (B3-001..048+048b). MOK 49/49. WALK 49/49. DET 49/49.
Transcript: waves/B3.log. Bytes: waves/B3.csv.

## Pred=meas (deck wrong on magnitude, right on shape)
- P-dense enc: pred 60..1580 → meas 27..65 (P1..32). Deck OVER by 2..24×. Cause: pure-periodic
  single-token path (tok=1, single match covers TOTAL-P); deck assumed multi-block budget splits.
- B1: pred decreasing 65536→22000 → meas 65536 ALL (nB=1 ALL). Lattice-origin B1(P) monotone:
  FAILS — flat. Origin = single-block always for pure-periodic at these TOTALs.
- m(P) meas (TOTAL64K): P1 0.00041, P8 0.00055, P32 0.00099, P64 0.00148, P256 0.00441,
  P1024 0.01624, P2048 0.03192, P2958 0.04579, P4096 0.06316, P5000 0.07687, P8192 0.12592.
  Fit: enc(P)=P+33 for P≤256 (exact +33: P64→97, P256→289); enc=P+40..60 for P≥1024
  (lit=P+3..22 + overhead). m(P)=(P+33)/65536 for P≤256. R²≈1.0 linear, NOT log.
- P2958 glitch: interp(P2048,P4096)=3001.5, meas 3001 → NO glitch (±0.5B). VERDICT: absent.
- Seed: B3-041/042 enc 36/36; B3-043/044 97/97 → seed-invariant len (sha differs). Pred holds.
- TOTAL: P64 TOTAL 32704/32768/32832/65536/65600/131072 → enc 97 ALL. No 32K/64K step.
  Δ=0B. Pred holds (smooth; stronger: exactly flat).
- Guards (048/048b): dst-1 ret=TOTAL-1 prefix_ok=1; dst+64 ret=TOTAL beyond_intact=1. Holds S4.5.

## Structure notes (own parser, S2.8)
- P1: flags 9 (1/1/0/0) tok1 lnc5 lit1 dist0 enc27 — matches S3.13 shape (27B) at TOTAL64K too.
- P≥2: flags 520 (0/1/0/1) tok1 lit=P (P≤256 exact; P≥1024 lit=P+3..22) dist1.
  P8: bo==fo (empty bitstream, suffix_bits=0 for d≤8). P9+: fo-bo=5 (suffix lane live,
  d=9→v=16→sb=1). Confirms S3.11 bias + S3.6.b separate suffix pass.
- lnc: 5 (P1..3), 6 (P4..1024-), 10 (P≥1024). Escape-ladder width steps with match len.

## Deck verdicts
- G1/G2/G3/G4: HOLD (49/49 MOK/WALK/DET; no bad tags; res bits 0 — check CSV flags>>12==0).
- Lattice B1(P) decreasing: REJECT (flat single-block).
- m(P) log-form: REJECT; linear enc=P+C ACCEPT.
- P2958 glitch: ABSENT. No expansion triggered (|resid|≪RMSE).
- 41/seed/TOTAL steps: none in B3 scope; B4 next.
