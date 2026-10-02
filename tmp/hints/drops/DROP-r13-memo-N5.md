# DROP-r13-memo-N5 (S29-N5 mixed-slope miss: PRICED + model fix)

memo: r13-memo | base-vs-h123-vs-h4 loopers (41ec58b7/859286b6/2385588d) |
beds: 18 quiet-window xctrace runs (cells13b.csv) + disasm + nm. verdict:
slope-0 model SUPERSEDED for mixed: H4 = LOAD/STORE diet (br along for
ride). future mixed diets must price MEM-OPs, not just branches.

## numbers (H4 vs H123, mL1/mL5, 3000 reps; agreement-gated, tl1 rule)

mL1: br -5.6% (agree 0.07%, absolute-anchored 1.741M) / taken -8.9% /
calls +0-2% FLAT (noise) / ld -4.3% (agree x-windows) / st -7.8%
(agree) / miss noise (sign flips) / cyc -4.9% (within-window) vs Air
+5.2 SEP. CONCORDANT.
mL5: br -1.5% (agree) / taken -4.0% (agree) / calls -4.8% (single,
tiny-abs 180->171/rep) / ld -13% (agree r1b/r2b) / st -17% (agree) /
miss noise / cyc -3.4..-5.6% vs Air +5.8 SEP. CONCORDANT.
H123-reframe (R12 memo): br -7.5% + MEM-NEUTRAL (l1d +-1.6%) -> -0.2%.
extended model (br + taken + mem) fits BOTH: mem-neutral cuts convert
~0 (slope-0); mem-heavy cuts convert ~1:1 (H4).

## mechanism

- removed mem-ops, not branches, drive H4-mixed: mL1 4.3%/7.8%,
  mL5 13%/17% fewer ld/st uops. calls FLAT (m1/u3/i5/wpins/lazy/backext
  ALL inlined on hot path: 0 bl in _lzmesh_u37_parse disasm; no nm
  symbols) => the diet removes inlined BODIES + SPILLS, not calls.
- suspected per-site story (OPEN, needs per-site rig): giant-leaf
  inlining (whole query loop = 1 function) amplifies live-range
  effects; H4's dead-arm removal shrinks live ranges => fewer
  spills/fills across the loop. mL5's outsized -13/-17% (L5 keeps
  stock legs +2 dispatch!) implies compiler spill/inline decisions
  moved, not just source-level deletion.
- misses: ld/st miss DELTAS are noise (same-binary scatter 8%,
  sign flips) => H4 is NOT a locality fix; uop-count fix.

## implications (stacking guidance, R13)

1. price mixed diets in (br, taken, ld, st), never br-alone. slope-0
   holds ONLY for mem-neutral cuts.
2. predicted-br-only cuts (H5-j4, span-spec, T2-fusion: all ~2-4%)
   price +0.15-0.6% via predicted-slope 0.1-0.2 (H4-text-calibrated).
   MARGINAL class. to clear +5 needs a MEM component (spill/load/
   store removal) or a taken-heavy cut.
3. L5-lazy lesson: hoisting per-query pure bodies + gate reorder can
   move the COMPILER (spills), not just the source. verify mem-ops
   on every diet (l1d ld/st uops, 2-run agreement).

## bed notes (method)

- first-run-of-window CORRUPT (call-base-r1b 2x undercount, rc=0):
  discard run-1 or warm kperf first. rc=0 != valid CONFIRMED again.
- concurrent xctrace corrupts COUNTS (first matrix: identical-input
  r1/r2 +3.8%, partial 5x exports) => local-PMU mutex MANDATORY.
  this matrix: quiet window, all rc=0, sizes healthy, agreement shown.
- loopers byte-IDENT 9/9 (ck bf3f/a38a/dd24 = ANSWER-2 recon).
- files: tmp/r13memo/n5/{run_pmu13{b}.sh, opts/, agg_enc.py, cells13b.csv
  (lane copy), runs13b.log}; bins/src NVME excluded-regen.
