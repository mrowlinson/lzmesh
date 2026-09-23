# WAVE B verdicts (19 cells)

Q1-skip CLOSED: skip=1. 4/4 L32 takes (t=5) at every k∈{1,2,4,8,16,32}.
  k=8 bonus: query spacing 40 = head spacing 40 → all D=192 → rep-chain
  (d=1, t=5 still 4 takes). No skip-after-take either.
cap-model CLOSED: ds1=16826 const across n=30K/60K/120K (block1 bytes
  identical: bo16300 fo16365 fl0x80 t11/l60/L16270/d10); ds2=33764 const
  (60K/120K); progression 16826/33764/62748 ≈ doubling (02-S5.4).
  Periodic-64: single C block to 100KB (t=1, budget in encoded bytes —
  P-B2-split FALSIFIED correctly). Random: single R ×3.
guard-3 CLOSED: 5 sites (even) / 3 (odd), 60/60 samples each. Guard-3 =
  __text+0xb0b4 (3rd by first-appearance). Dominant __text+0xaea8 49-50/60
  (82%). +0xadb0 offset-0-only (1 hit, first-byte write?); +0x34f8 6-7/60
  (second loop, far region); +0xaf64 1/60. First-attempt lesson: output
  written once → must re-arm sequentially (b3 2-hit cells superseded).
Running total: 80+19 = 99 cells.
