# GAPF4L9 wave-3 predictions (10 cells, pred-before-meas)
CK0-W3: this file BEFORE any wave-3 probe. Standing: P_L9=2 (integer, same form, thresh TBD).

## sb pre-check (hand; verify in run log via python -c)
- far5000: v5007 f12 sb9. far10000: v10007 f13 sb10. far100000: v100007 f16 sb13.
- far200000: v200007 f17 sb14. far300000: v300007 f18 sb15. far1500000: v1500007 f20 sb17.

## Cells
| id | L | far_d(sb) | near_d(sb) | Dsb | 4Dlen | H0? | P2: 4Dlen>Dsb+6? | pred | lvl | role |
|---|---|---|---|---|---|---|---|---|---|---|
| L9-21 | 6 | 5000(9) | 8(0) | -9 | -4 | -4>-5 T SKIP | -4>-3 F | STAY | 9 | len6 thresh6 test |
| L9-22 | 6 | 10000(10) | 8(0) | -10 | -4 | -4>-6 T SKIP | -4>-4 F tie | STAY | 9 | len6 P2-tie |
| L9-23 | 5 | 100000(13) | 8(0) | -13 | -8 | -8>-9 T SKIP | -8>-7 F | STAY | 9 | len5 short test |
| L9-24 | 5 | 200000(14) | 8(0) | -14 | -8 | -8>-10 T SKIP | -8>-8 F tie | STAY | 9 | len5 P2-tie |
| L9-25 | 4 | 1500000(17) | 8(0) | -17 | -12 | -12>-13 T SKIP | -12>-11 F | STAY | 9 | len4 short test |
| L9-26 | 4 | 1048576(16) | 8(0) | -16 | -12 | -12>-12 F tie | -12>-10 F | STAY | 9 | len4 H0-tie ctl |
| L9-27 | 3 | single d10 | — | — | — | surfaced? | — | TAKE(surf) | 9 | len3 alone (B30-style); verdict SKIP-arg=(10,3) means surfaced+taken |
| L9-28 | 3 | 3000000(18) | 8(0) | -18 | -16 | -16>-14 F | -16>-12 F | STAY | 9 | len3 both-STAY geometry |
| L9-29 | 5 | 300000(15) | 8(0) | -15 | -8 | -8>-11 T SKIP | -8>-9 T SKIP | SKIP | 9 | margin3 P2-SKIP/P3-tie (P3 kill, sb0-near) |
| L9-30 | 6 | 5000(9) | 8(0) | -9 | -4 | -4>-5 T SKIP | L5-P10: -4>5 F | STAY | 5 | E05 spot (L5 blocks; L9-21 geometry) |

## Rival predictions
- R-P2-thresh6 (short<=6, P=2): STAY on 21,22,23,24,25,26,28; SKIP on 29; 27 surfaced; 30 STAY.
- R-thresh5 (len6 not short): SKIP on 21,22; STAY on 23,24,25.
- R-thresh4 (len5 not short): SKIP on 21,22,23,24; STAY on 25 (then W4 bounds len4-P).
- R-P3: STAY on 29 (tie). R-P0(H0): SKIP on 21,22,23,24,25.
- R-L5thresh5: SKIP on 30 (out-of-scope if fires; note only).

## Kill conditions
- 21 SKIP => len6 not short at L9 (thresh<=5). 21 STAY + 23 SKIP => thresh5+P2.
- 23 SKIP => len5 not short (thresh<=4). 23 STAY + 25 STAY + 21 STAY => thresh6+P2 (CLOSED pending W4 ties/direction).
- 29 STAY => P3 alive, P2 dead (contradicts L9-05; STOP, recheck sb15 arithmetic + L9-05 transcript).
- 27 NOT-surfaced (no (10,3) token) => L9 min-surfacing >3 (record; does not affect cost rule).
- 30 SKIP => L5 len6-D9 takes (L5 thresh/P question; note, out of scope).
- Any NEITHER (trap cells) => inspect; drop/replace W4.
