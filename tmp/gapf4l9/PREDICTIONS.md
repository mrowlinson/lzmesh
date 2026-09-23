# GAPF4L9 wave-1 predictions (10 cells, pred-before-meas)
Lane clean-room. Terse fragments. E09=L9, E05=L5.
CK0 intent: this file BEFORE any wave-1 probe. No meas yet.

## Cost model (from GAPF4.md sibling OURS, allowed)
- H0 (adequate): SKIP iff 4*Dlen > Dsb+4, strict >. Dlen=Lnext-Lcur. Dsb=sb_next-sb_cur. sb via S3.11: v=d+7, sb=floor(log2(v))-3.
- H1b-L5 (short<=6): SKIP iff 4*Dlen > Dsb+4+P, P>=10 minimal 10, thresh6.
- L9 open: B34 len5 D-16 SKIP (P<4) vs B35 len5 D-18 TAKE (P>=6). No single P. Inversion (larger advantage TAKES).

## sb anchors (own calc, S3.11)
- d5: v12 f3 sb0. d10: v17 f4 sb1. d1048576: v1048583 f19 sb16. d3000000: v3000007 f21 sb18.
- Dsb = sb_near - sb_far. Dlen = Lnext-7 (cur always len7 far).

## Wave-1 cells (single-block zeros-sea, Ln7+short-trap builder, tail 0x58+4z)
| id | Lnext | far_d(sb) | near_d(sb) | Dsb | 4Dlen | H0: 4Dlen>Dsb+4? | P10: 4Dlen>Dsb+14? | predH0 | predP10 | prior |
|---|---|---|---|---|---|---|---|---|---|---|
| L9-01 | 5 | 1048576(16) | 5(0) | -16 | -8 | -8>-12 T | -8>-2 F | SKIP | STAY | B34 SKIP repl |
| L9-02 | 5 | 3000000(18) | 5(0) | -18 | -8 | -8>-14 T | -8>-4 F | SKIP | STAY | B35 TAKE repl |
| L9-03 | 6 | 1048576(16) | 5(0) | -16 | -4 | -4>-12 T | -4>-2 F | SKIP | STAY | new len6 |
| L9-04 | 6 | 3000000(18) | 5(0) | -18 | -4 | -4>-14 T | -4>-4 F(tie) | SKIP | STAY | new len6 tie-P10 |
| L9-05 | 5 | 1048576(16) | 10(1) | -15 | -8 | -8>-11 T | -8>-1 F | SKIP | STAY | sb1 vs sb0 |
| L9-06 | 5 | 3000000(18) | 10(1) | -17 | -8 | -8>-13 T | -8>-3 F | SKIP | STAY | sb1 vs sb0 |
| L9-07 | 5 | 1048576(16) | 5(0) | -16 | -8 | -8>-12 T | -8>-2 F | SKIP(H0)/STAY(P10) | STAY | E05 ctl, expect STAY |
| L9-08 | 5 | 3000000(18) | 5(0) | -18 | -8 | -8>-14 T | -8>-4 F | SKIP(H0)/STAY(P10) | STAY | E05 ctl, expect STAY |
| L9-09 | 7 | 1048576(16) | 5(0) | -16 | 0 | 0>-12 T | 0>-2 T | SKIP | SKIP | adequate ctl, both SKIP |
| L9-10 | 4 | 1048576(16) | 5(0) | -16 | -12 | -12>-12 F(tie) | -12>-2 F | STAY | STAY | tie ctl, both STAY |

Levels: L9-01..06,L9-09,L9-10 at E09. L9-07,08 at E05.
Seeds: own, fixed per cell (seed=100+idx). Builder: zeros-sea, Q@p=dFar, G@0, near Q1..L @p+1-dNear, far Q0..6 @0, tail 0x58+4z. No backext (p-1 0x59).

## Rival predictions (wave-1 discriminators)
- R-H0-L9 (P=0 at L9): SKIP on 01,02,03,04,05,06,09. STAY on 10. Predicts 02 flips B35 TAKE->SKIP (lottery/miss theory).
- R-P10-L9 (same as L5): STAY on 01,02,03,04,05,06. SKIP on 09. STAY on 10. Predicts 01 flips B34 SKIP->STAY.
- R-split (replicate): SKIP on 01, TAKE on 02 (inversion holds). Kills both single-P. Points to finder/sb0/level-shape.
- R-sb0special: 01 vs 05 split (same far, near sb0 vs sb1). If 01 SKIP + 05 STAY (or reverse), sb0 special. If 01==05 and 02==06, sb0 dead.
- R-thresh: 03/04 len6 vs 01/02 len5. If len6 SKIP + len5 mixed, thresh holds at L9. If len6 STAY everywhere, L9 blocks 6 too.
- R-tie: L9-10 tie STAY (strict >). If SKIP, L9 uses >= (non-strict). L9-04 doubles as P10-tie (-4>-4 F).
- E05 controls: 07,08 STAY (L5 P10). If SKIP, builder broken (not level effect).

## Kill conditions (wave-1)
- 01 SKIP + 02 SKIP => B35 lottery/finder-miss supported, R-P10-L9 dead, R-H0-L9 lives (pending len6).
- 01 STAY + 02 STAY => B34 lottery, R-H0-L9 dead, R-P10-L9 lives.
- 01 SKIP + 02 STAY => inversion replicates, both single-P dead, need shape/finder battery (waves 2-3).
- 01 STAY + 02 SKIP => reverse inversion, builder suspect (far-distance finder falloff? check controls).
- 07 or 08 SKIP => builder invalid, STOP, fix builder before scoring L9.
- 09 STAY => adequate broken at L9 (big surprise, STOP, re-derive).
- 10 SKIP => L9 tie non-strict (>=), record, adjust all tie preds.

## Meas plan (per cell)
- Encode via own dlopen (E09/E05, NULL scratch). Decode via own dlopen. MOK: declen==inlen AND memcmp==0.
- Walk: tag 00/01/FF, raw +5+u32, comp +u16@7+10, sum==n, term final. Single COMP expected (n>=22).
- Parse own: footer counts, byte_region RAW/REPEAT (HUFFMAN=>INVALID), tokens, dists (sym+sb suffix lanes i%8), exact-len finder for TAKE(dist_far,7) vs SKIP(dist_near,L).
- Log: meas TAKE/SKIP, predH0 hit/miss, enc size, mok, walk, transcript.

Waves 2-5 outline (10 each, predictions written before each wave):
- W2: L9 finder lottery (far 1M/2M/3M x seeds x3, adequate len7 controls at L9).
- W3: L9 sb ladder (len5, Dsb -12..-20 via far sb12..20, near sb0 fixed, L9).
- W4: L9 len ladder (len3..8, D-16 fixed, L9) + L9 ties (3 tie cells).
- W5: L9 cost-formula (direction swap B27-style at L9, +5/+4 penalty checks, E05 spot controls).
- Total 50. Verdict U6-CLOSED-L9 or narrowed.
