# DROP-r22-memo-pgoflip1 (mL9e PGO OV anatomy: median gain real +4.15, run-medians SEP by 3.19, rep-jitter tails cross by 0.43; flip needs +0.5 median or -10% tails)

lane: r22-memo | inputs: committed TSVs lanes/r21-matrix + lanes/r20-matrix tmp/matrix-r*/pgo/gated-pgoab (10+10 runs/arm, n=70). no Air burned.

## verdict (why mL9e PGO overlaps 3rd round)

- median gain REAL + intact: R21 +4.15% (113.22->117.92), R20 +3.97% (113.53->118.04). run-medians FULLY SEPARATED both rounds (R21 worst-opt 116.93 vs best-base 113.74, margin 3.19; R20 margin 2.88). no suspect run either round (detector silent = structural, not excursion).
- overlap is WITHIN-RUN rep jitter, not run level: within-run max-min mean R21 5.20/5.37 (4.6% of median), R20 4.51/5.42. tails cross the p10-p90 line: 20/70 base samples above opt_p10 + 12/70 opt samples below base_p90 (R21; R20 18/70 + 10/70). overlap depth R20 -0.23 -> R21 -0.43.
- load NOT the mover: load1 flat 1.30-1.33 all 20 R21 runs (slowest base run-median run9 110.23 @1.30 = same as fastest).
- what moves the band: rep-to-rep jitter on the fast cell. gradient over SEP controls: tL9e (med ~88-91, jitter mean 1.04/1.56, ~1.5%) SEPs on +3.93 with gap +2.29; mL5e (jitter 4.70/5.12) SEPs on bigger uplift +5.60 gap +2.63; mL1e (jitter 6.12/9.90, biggest) SEPs thin on +5.11 gap +1.12. mL9e sits between: uplift +4.15 at jitter 5.2 = tails touch. hypothesis (flagged): jitter grows with cell speed (shorter rep -> coarser relative timing; zeros quantized hops same direction). falsifiable: longer-rep rig narrows tails.
- irony for stack math: mL9e PGO median +4.15 EXCEEDS tL9e +3.93. the mixed closer is stronger, just noisier.

## flip math + prediction (both pp; R21 apple mL9e 296.91 MiB/s)

- sep needs opt_p10 > base_p90: close 0.43 gap. at R21 spread: median uplift +4.15 -> ~+4.6% flips (rel +4.6pts / gap-share +1.8pp); or ~10% tail narrowing at same median.
- prediction: 4th n=70 round stays OV unless PGO profile/mechanics shift the median (+0.5+) or rig changes tails. n=35 gate run also OV (fewer samples = wider quantiles). if R22 flips SEP, re-run anatomy: median-shift vs tail-narrowing decides the cause.
- pooled numbers reproduce cmp-pgo.txt EXACT all 4 cells (sanity: script q() == cmp.py q()).

## consumes

- lanes/r21-matrix tmp/matrix-r21/{RANKING.md, pgo/cmp-pgo.txt, gated-pgoab} + lanes/r20-matrix r20 same + port/bench/cmp.py (p10-p90 rule + suspect detector).
