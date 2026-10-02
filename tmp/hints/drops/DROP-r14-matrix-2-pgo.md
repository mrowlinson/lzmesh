# DROP-r14-matrix-2-pgo (PGO re-price on l0res code; 6 SEP/18 OV, 0 slower, 5th round)

Tree: lanes/lane-4 @2c00ece7c (enc 992a8804). --ab n=70, pgoab rc=0, PGO-IDENT 12/12,
EXACT-24/24 + UPLIFT EXACT-24/24, build warn 0/2 (profile text ident R13), rows 20/20x168.
Same 6 SEP cells as R13 (no flips):
- tL1e +12.0 (R13 +12.2) SEP: PGO-stack closer for tl1stack HOLDS (banked +12 bank).
- tL5e +4.5 (+4.7) / tL9e +5.8 (+6.1) SEP hold.
- mL1e +6.7 (+7.3) / mL5e +6.8 (+6.3) / mL9e +5.1 (+5.1) SEP hold (l0res-code re-price).
- L0: tL0e -0.8 / mL0e -5.0 OV. no PGO gain left on L0 (static diet only, 2nd round).
- tL9d +5.9 OV: sliver persists (touch 739.64 exact; R13 touch 737-739). watch again R15.
- tL5d +6.0 OV (R13 +5.2 OV). zeros L0 dec n=65/67 (ns==0 floor, same cell).
For hunters: PGO-stack (+12.0 tL1e) still the +5+ closer if text-L1 stack lands short.
