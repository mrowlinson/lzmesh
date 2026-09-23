# GAPF4L9 wave-2 predictions (10 cells, pred-before-meas)
CK0-W2: this file BEFORE any wave-2 probe. Wave-1 clean 3/3 H0. Builder fixed (L<near_d asserted).

## Cells (all clean overlap-free; near8 sb0 for exact B34/B35 Deltas)
| id | L | far_d(sb) | near_d(sb) | Dsb | 4Dlen | H0: 4Dlen>Dsb+4? | P10: 4Dlen>Dsb+14? | predH0 | predP10 | lvl | role |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L9-11 | 5 | 1048576(16) | 8(0) | -16 | -8 | -8>-12 T | -8>-2 F | SKIP | STAY | 9 | B34 exact repl |
| L9-12 | 5 | 3000000(18) | 8(0) | -18 | -8 | -8>-14 T | -8>-4 F | SKIP | STAY | 9 | B35 exact repl |
| L9-13 | 5 | 1048576(16) | 8(0) | -16 | -8 | -8>-12 T | -8>-2 F | SKIP/STAY | STAY | 5 | L5 ctl (B02 analog, expect STAY) |
| L9-14 | 5 | 3000000(18) | 8(0) | -18 | -8 | -8>-14 T | -8>-4 F | SKIP/STAY | STAY | 5 | L5 ctl (B05 analog, expect STAY) |
| L9-15 | 6 | 1048576(16) | 8(0) | -16 | -4 | -4>-12 T | -4>-2 F | SKIP | STAY | 9 | len6 D-16 (B03 analog L9) |
| L9-16 | 6 | 3000000(18) | 8(0) | -18 | -4 | -4>-14 T | -4>-4 F(tie) | SKIP | STAY | 9 | len6 D-18 P10-tie |
| L9-17 | 6 | 1048576(16) | 10(1) | -15 | -4 | -4>-11 T | -4>-1 F | SKIP | STAY | 9 | len6 sb1 |
| L9-18 | 4 | 3000000(18) | 8(0) | -18 | -12 | -12>-14 T | -12>-4 F | SKIP | STAY | 9 | len4 D-18 (H0-SKIP, non-tie) |
| L9-19 | 7 | 3000000(18) | 8(0) | -18 | 0 | 0>-14 T | 0>-4 T | SKIP | SKIP | 9 | adequate ctl 3M (finder check) |
| L9-20 | 5 | 1048576(16) | 10(1) | -15 | -8 | -8>-11 T | -8>-1 F | SKIP/STAY | STAY | 5 | L5 sb1 ctl (expect STAY) |

## Rival predictions
- R-H0-L9 (no short penalty at L9): SKIP on 11,12,15,16,17,18,19. (13,14,20 E05 STAY per L5 rule.)
- R-P10-L9 (L5 rule at L9): STAY on 11,12,15,16,17,18; SKIP on 19.
- R-split (B34/B35 replicate): 11 SKIP + 12 STAY. Kills both single-P.
- R-sb0special: 11 vs L9-05 (W1 d10 SKIP): if 11 STAY + 05 SKIP, sb0 special (near sb0 blocked, sb1 not). If 11 SKIP, sb0 dead.
- R-thresh6-L9: 15/16/17 len6 vs 11/12 len5. If len6 STAY + len5 SKIP, L9 thresh5 (only <=5 short... inverted? think: len6 STAY means blocked=short, len5 SKIP means not-short — thresh would be weird; record pattern as-is).

## Kill conditions
- 11 SKIP + 12 SKIP => B35 lottery (R-H0-L9 lives, needs len6 + sb-ladder confirm).
- 11 STAY + 12 STAY => R-P10-L9 lives (L9=L5 rule; B34 lottery).
- 11 SKIP + 12 STAY => inversion replicates (both single-P dead; shape/finder battery W3).
- 11 STAY + 12 SKIP => reverse inversion (suspect far-finder falloff at 3M; check 19).
- 13/14/20 any SKIP => clean-builder L5 contradiction (STOP, compare GAPF4 builder; possible Q/plant geometry difference).
- 19 STAY => 3M finder miss or adequate broken (STOP, diagnose before scoring 12/16/18).
- Any NEITHER (intended missing) => inspect parse transcript (plant-geometry flaw?); drop cell, replace in W3.
