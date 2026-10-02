# DROP-r15-matrix-2-pgo (PGO re-price on R14-land code; 6 SEP/18 OV, 0 slower, 6th round)

Tree: lanes/lane-4 @a131f7ce8 (enc 992a8804). --ab n=70, pgoab rc=0, PGO-IDENT 12/12,
EXACT-24/24 + UPLIFT EXACT-24/24, build warn 0/2 (profile text ident R14), rows 20/20x168.
Same 6 SEP cells as R14 (no flips):
- tL1e +12.0 (R14 +12.0) SEP: PGO-stack closer for tl1stack HOLDS (banked +12 bank).
- tL5e +4.5 (+4.5) / tL9e +5.8 (+5.8) SEP hold.
- mL1e +6.4 (+6.7) / mL5e +6.3 (+6.8) / mL9e +5.3 (+5.1) SEP hold.
- L0: tL0e -1.1 / mL0e -5.0 OV. no PGO gain left on L0 (static diet only, 3rd round).
- tL9d +4.9 OV: sliver persists (touch 739.64 exact, 3rd round). watch again R16.
- tL5d +6.5 OV (R14 +6.0 OV). zeros L0 dec n=65/65 (ns==0 floor, same cell).
For hunters: PGO-stack (+12.0 tL1e) still the +5+ closer if text-L1 stack lands short.
