# Q4-FLUSH3 — Q4a CLOSED + Q4b round1 (320 decodes total, 0 nondet)

## Q4a emission map CLOSED (e00, uniform-cycle; litc==n L0; all sharp 1-steps)
u=1: RAW@21/REPEAT@22 | u=2: RAW@41/HUF@42 | u=3: RAW@49/HUF@50 |
u=4: RAW@49/HUF@50 | u=5: RAW@57/HUF@58 | u=6: RAW@57/HUF@58 |
u=7: RAW@58/HUF@59 | u=8: RAW@65/HUF@66 | u=10: RAW@72/HUF@73 |
u=11: RAW@73/HUF@74 | u=14: RAW@81/HUF@82 | u=26: RAW@106/HUF@107.
MINIMAL HUF: u=2/litc=42, 43B blob (bo=11 fo=32 modes 0x4a).
Single-symbol: all-eq NEVER HUF (n=8..51: RAW<=21, REPEAT>=22, 23B
fixed, litc=n) — emission side confirms u31 Cand-A spec-illegal;
decode side = S3.8 degenerate rule (spec-PROVEN, no probe owed).
All 235 emissions ACCEPT + RT-OK.

## Q4b round1 (e05, 85 cells): small-n veto neighborhood = oracle RAW
- B1 core(k)+trail R=0..12 (n<=26, k=3/11..14): 65/65 RAW. Oracle
  agrees RAW across u28/u29/u30-veto-adjacent small shapes. TOO SMALL
  to straddle (vetoes at n29+ litc11+) -> round2 scales up.
- B2/B4-lead (lead12/20+body30+R): oracle COMP modes 0x200 (m=0001,
  all-RAW substreams, dc=1, bo==fo, litc 9..17) — winning-COMP but
  NON-HUF. Trailing R1/R2 absorbed, no HUF flip.
- B3 run22+R: R0 REPEAT-COMP (litc=1!); R1..R9 ALL RAW (confirms R17
  both-RAW, oracle side).
- B4-gap36+R1/R2: RAW.

NEXT: Q4b2 veto-scale (core29 k=3/11..14 x R; k8 x n40/60/80 x R;
HUF+trail u=2/4 x n60/100 x R=0..8; lead12+body30 x R=3..9).
