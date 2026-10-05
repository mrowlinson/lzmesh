# DROP-r26-flex1-cellweights1 (G1-stack cell weights + tL9d band anatomy from committed R25 TSVs; feeds tL5d margin hunt)

lane: r26-flex1 (helping r26-mL9; this half feeds r26-tL5d) | base 3acc740e6.
method: first-hand recompute from port/bench/air/r25tL5d/ab-gate/ committed TSVs
(n=35, 5 runs x 7 reps). uplifts re-derived via med-ns inverse; match cmp-stack.txt
EXACT (tL9d +5.2 / tL5d +3.3 / tL1d +2.9 / tL0d +1.6 SEP).

## cell weights (decode med-ns, zeros-floor excluded)

| cell | base med ns | opt med ns | saved ns | uplift | time-share |
| text tL9d | 283000 | 269000 | 14000 | +5.2 OV | 20.4% |
| text tL5d | 279000 | 270000 | 9000 | +3.3 OV | 20.1% |
| text tL1d | 287000 | 279000 | 8000 | +2.9 OV | 20.7% |
| mixed mL1d | 102000 | 99000 | 3000 | +3.0 OV | 7.3% |
| text tL0d | 190000 | 187000 | 3000 | +1.6 SEP | 13.7% |
| mixed mL9d | 78000 | 76000 | 2000 | +2.6 OV | 5.6% |
| mixed mL0d | 99000 | 98000 | 1000 | +1.0 OV | 7.1% |
| mixed mL5d | 70000 | 69000 | 1000 | +1.4 OV | 5.0% |

- time-weighted stack saving = 41000/1388000 = 3.0% of decode med-ns.
- text cells = 75.0% of decode time; mixed = 25.0%. margin MUST come
  from text-dec path (any mixed-only idea caps at 1/4 weight).
- stack-code delta (B1B2a-specific over code-motion arm): tL9d +3.2pts
  (5.2-2.0) / tL5d +1.3pts (3.3-2.0) / tL1d +0.2pts. the stack vehicle
  wins over code mostly on tL9d: cell-specific weights CONFIRMED.
- B2a tab-zero-delete (~16K stores fixed) canNOT explain level-varying
  savings (14/9/8us text L9/L5/L1): B1 component is level-dependent.
  hunt = what B1 does differently on the L9 path.

## tL9d band anatomy (why +5.2 stays OV)

- per-run medians base: 282/283/313/282/279us; opt: 269/270/268/272/269us.
- opt arm tight (4us spread). base run3 = +11% excursion (313 vs ~281).
- base run-to-run spread 34us (12%) DWARFS effect 14us (5%): separation
  fails on base-side noise, not opt-side. warmed-rig decode primary
  (sep1 untested lever) or bigger effect needed; more REPS won't fix
  run3-class excursions.
- tL5d same shape, smaller: base 275/276/279/281/279, opt 270/270/269/269/276.

## margin read for tL5d flagship

- needs >=5 SEP: +1.7pts + separation over B1B2a +3.3 OV.
- tL9d shows +5.2 median reachable on ONE cell; gap = level-generality
  (tL5d path saves 9us vs tL9d 14us) + base-noise separation.
- script: NVME waves/r26-flex1/cellweights.py (re-runnable).

## consumes

- port/bench/air/r25tL5d/ab-gate/ (TSVs + cmp-stack.txt + cmp-code.txt) +
  LANE-R25-TL5D sec6 (cell-weights hint) + DROP-r25-memo-sep1 (bands).
