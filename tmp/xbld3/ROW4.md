# XBLD3 ROW4 checkpoint — COPYB-U6 (CR-469)

Cells: 14 run_cell, ALL FULL 3×3 matrix. Every cell SAME_L0_L1 + SAME_L0_L2, MOK 9/9.

## Cells
- R4C1 runs 'A'×{64,1K,64K,1M}: SAME + 9/9. Overlap dist-1 expansion MOK everywhere (S4.4.a forward byte-copy holds on all legs incl cross-leg).
- R4C2 periods {1,2,3,4,8,16}×64K + p1/p16×1K: SAME + 9/9. Copy-boundary shapes identical incl Pal.
- R4C3-1Mrun: SAME + 9/9.
- R4C3-16Mrun: SAME + 9/9 AND all 3 legs emit the exact S3.13 canonical 27B (`01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff`). Pal 26.5 reproduces Apple's documented 27B vector byte-for-byte.

## Verdict CR-469
- holds-host/sim/Pal on all 14 replay cells. U6 caveat: no direct MshCopyFirst16 boundary probe (would need crafted short-match forges w/ tokdump — GAP-04 H1 residual); black-box overlap + period + run evidence is byte-identical across rename.

## Transcripts
logs/R4C1-*.log (4) logs/R4C2-*.log (8) logs/R4C3-*.log (2)
