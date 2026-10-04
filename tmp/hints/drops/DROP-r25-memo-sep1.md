# DROP-r25-memo-sep1 (separation physics: band width = intra-run rep-ramp, opt-lo ALL rep1; paired 35/35)

lane: r25-memo | base 7b4e78291. rig: committed R24 TSVs (lanes/r24-tL5d port/bench/air/r24tL5d), local recompute (NVME waves/r25-memo/sep/sep1.py). cells: stack tL1d/tL5d/tL9d + pgoonly same 3.

## width driver (numbers)

- stack tL5d std: base 825.08 (801.28-833.33) opt 877.19 (814.33-896.06) +6.3 OV (recompute EXACT vs cmp-pgo.txt).
- opt-lo tail source 4/4 = rep1 in ALL 6 cells (stack tL5d: (5,1) 811.7 + (1,2,3;1) 814.3). base-hi source = reps 5-7 (stack tL5d: (2,7)(4,6)(4,7) 836.1).
- run drift ~nil: stack tL5d runmed base 825.1-830.6 (+/-0.3%), opt 865.1-880.3 (+/-0.9%). width is intra-run ramp, NOT run/outlier.
- ramp (stack tL5d repmed): base 798.7 814.3 825.1 827.8 833.3 833.3 833.3 (flat x3 at top); opt 814.3 833.3 859.1 877.2 886.5 892.9 896.1 (still climbing +3.2 last step). opt climbs 2.4x steeper (+81.8 vs +34.6). PGO-steeper-ramp (plateau1) confirmed decode-side.
- drop-rep1 (cmp.py convention, interpolated q): stack tL1d +5.6 SEP / tL5d +6.0 SEP (829.19 [814.33-833.61] vs 878.74 [835.84-896.38]) / tL9d +7.1 SEP. rep1 removal lifts opt-lo +21.5 (814.33->835.84); base-hi moves +0.3.
- CONVENTION FLAG: tL5d drop-1 flip is THIN (margin ~2.2 = 0.3%). floor-quantile (int(p*n)) reads TIE at 836.12, not SEP. tL1d/tL9d flips comfortable under both. do NOT over-claim tL5d drop-1.
- paired (run,rep) diffs: pos 35/35 in ALL 6 cells (stack tL5d med +5.3 p10 +1.7 p90 +7.7). effect uniform; OV is a pooling artifact of the ramp.

## what narrows (pre-registered rig levers, NOT post-hoc)

1. warmed k=7 primary for DECODE (untested; encode-validated R24): warms through the rep1-2 cold zone at collection. predicts opt-lo +~20 on the primary itself. tL5d hunter: pre-register warmed vs std per RULING (warmed verdicts bind, incl mL0e-style veto risk on decode L0? decode L0 cells read OV/neutral — check).
2. more REPS: rep1 = 1/7 = 14% mass > 10% pins opt-p10 in the cold zone. REPS-up lifts opt p10 mechanically (base p90 pinned at flat 833.3 ceiling). costs bench time; must be pre-registered + REPS-matched prescreen->gate (mL9-gate1 lesson).
3. drop-rep1 secondary already flips tL1d/tL9d SEP; tL5d boundary (see flag). secondary-only per ruling — mechanism support, never ship math.
4. code margin still needed: rig narrowing moves OV->SEP only with margin intact. S41 stands (needs +1-2% surviving PGO: R1m + sym + build-2 + stacking hunt).

## verdict

- separation is winnable by rig: the +6.3 OV is ~19 units of opt-lo cold tail, removable at collection (warmed) or by REPS shape. no outlier/run pathology to fix.
- paired 35/35 x6 = the B1P2+PGO effect is REAL and uniform; ship math stays pooled cmp.py (bar unchanged).

## consumes

- lanes/r24-tL5d TSVs (ab-gate/ab-pgo + ab-pgoonly/ab-pgoonly, 60 files) + cmp-pgo.txt + cmp-pgo-drop1.txt + cmp.py q() (interp convention) + DROP-r24-memo-plateau1 (ramp) + LANE-R24-TL5D (banked HOLD).
