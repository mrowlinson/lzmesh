# DROP-r13-l0res-pricing (mixed/text-L0 probe pricing, R12 union enc 0db0b219)

lane: r13-l0res | base: 66d7320b6 | date: 2026-10-02
beds: tmp/wt-r13-l0res/tmp/r13l0res/ (sample-*.txt, cells13.csv, bench_regions.c, dump blocks)

## method
- sample 10s/cell (-g loop, real binary): mixed 7375 / text 7284 codec stacks.
- PMU xctrace branch mode (6 runs + 1 rerun, kperf-contested, all landed):
  full-mL0 x2 (cyc 1.0867M/1.094M per rep, noise +0.7%), micros hist/bitc/huff/rank.
- count variant: 4 tryq/rep mixed (0 declines), 6/rep text; rank/huff 1 per tryq; qq loop 1 iter; g1=0.
- KILL: full-cell ablation (bytes change -> downstream wobble dominates, 3x).
  micro hot-context UNDERCOUNTS branch-heavy sorts 2.5x (predictor); trust sample in-situ for sorts.

## numbers (mixed-L0 % rep cyc 1.090M)
- emit H2 put loop (lines 9342-9356): 53% sample
- hist H1 4-lane: 16.5% PMU
- huff insertion sort: 7.2% (sample 9.4% region x micro 76% sort-frac)
- rank msort: 8.1% (sample 9.6% region x micro 84% sort-frac)
- bitc V2d: 8.3% PMU (hot; real ~9%)
- rest (build/depths/reassign/V2c/meta/canon/layout): ~8%
- sorts total 15.3% (S29 said ~12%; post-H1H2H3 share grew). bitc 8.3% (S29 ~9-10% ok).

## numbers (text-L0)
- sample: emit 70.4%, lengths 27.1%, sorts ~1% (nsym=25 tiny alpha).
- wall micro (2-rep iters, halve): bitc ~66us/rep, hist ~89us/rep (~10%/14% rough).
- sorts negligible on text (n1=25: insertion ~156 iters beats any radix -> GATE).

## design out
- D1 RADIX-SORTS: stable LSD byte radix (skip zero high passes via OR; typ 2 passes),
  huff (freq ASC, sym/ord ASC init) + rank (~freq ASC, sym DESC init). n-gated (text/small alpha
  keep insertion/msort). exact by unique-total-order. prize ~12% mixed cyc.
- D2 NEON-BITC: 16B/iter scalar loads + vaddl lane accumulate + vpaddl dbits; scalar-verbatim
  tail/fallback. exact by commutation. prize ~3% both cells.
- SKIP: hist-NEON (u16 overflow risk, own project), emit (R12 just did), huff build 2.2%.

## verdict
PROCEED D1 then D2, stack if both green. dose projects ~15% mixed rel.
