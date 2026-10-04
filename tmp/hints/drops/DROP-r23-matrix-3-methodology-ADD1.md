# DROP-r23-matrix-3-methodology-ADD1 (R23 PGO re-derivation under pre-registered rule: 8 SEP/16 OV, mL9e flip 3/3, 0 slower; matrix 0 flips)

lane: r23-matrix | rule filed BEFORE PGO submit (methodology drop, acked). this ADD1 applies it to R23 PGO (fresh re-run, prospective). R21/R22 verdicts stand.

## R23 PGO under extended-warmup (n=60, droprep1.py + verbatim cmp.py)
- 8 SEP / 16 OV / 0 slower. SEP cells IDENTICAL to R21/R22 drop-1 sets (5 base + tL5d/tL9d/mL9e; tL9d SEP in std rig too this round).
- mL9e OV->SEP 3/3: +4.1% (113.58 (112.30-114.47) vs 118.26 (116.81-119.85)), margin 2.34 (1.15 R21 / 1.81 R22 — growing).
- medians barely move vs std rig (base 113.28>113.58, opt 118.15>118.26): narrowing not gaming, 3/3 rounds.
- 1 suspect flag: tL0e suspect-base:run2.tsv (OV noise cell, disclosed; std rig had mL9e suspect-base:run1).
- scale (both pp): drop-1 leg rel +4.1pts / gap-share ~+1.6pp (vs apple ~297).

## matrix uniformity (same tool, both sides)
- matrix drop-1: 23 SEP / 1 OV, ZERO verdict flips vs standard rig. gaps >> climb scale; rule is PGO-deciding, matrix-neutral.

## standard status
- R23-onward standard IN EFFECT for analysis: every gate reports std-rig primary + drop-1 secondary (uniform, all cells/sides). mL9 adopted for n=35 re-gate (gates1, tool independently verified EXACT).
- limitation (memo ANSWER-r23-mL9-1): mL9d still drifts at rep7 under load (rep5-7 spread 2-3.5%) — drop-1 catches remainder; report as limitation on dec-heavy gates.

## consumes
- DROP-r23-matrix-3-methodology (rule) | R23 PGO TSVs (fresh re-run) | ANSWER-r23-mL9-1-Q1 (dec-climb + limitation) | DROP-r23-mL9-gates1 (adoption).
