# DROP-r14-memo-model (H5 = fetch diet; br-slope retired for loop-size cuts)

memo: r14-memo | base tip 2c00ece7c | beds: H5/span /tmp A/B (bytes IDENT
6/6), asm diff (cc -S -O2), sample 2655 tL1, instrumented J4 census.
read: ANSWER-r13-tl1-1 PRELIM+ADD1 (predicted-slope 0.1-0.2), DROP-r13-memo-N5
(slope-0 mixed, mem-op model), LANE-R13-TL1 (H5 +3.5 measured, 6-10x over).

## finding: H5's +3.5 is a FETCH effect, not branch-slope

- J4-gate self-time = 25/1540 parse samples (1.6% of parse, ~0.9% enc).
  a gate-br diet cannot yield +3.5 from 0.9% self. H5 removed -217 static
  asm lines (-1.1%) from the 19.5K-line hot loop (u37_parse) while static
  condbr went 1558->1559 (restructured, parity). win = fetch/decode/I-cache
  pressure in a big-loop regime, possibly + spill/live-range shrink (N5
  mechanism, unmeasured: H5 PMU VOID r13, mL9 holds PMU r14).
- differential (tL1, instrumented): 3 predicted br/eval x 34524 = 103K =
  2.2% text-br removed. naive slope 3.5/2.2 = 1.6. REJECT as slope (self
  forbids); the br count rides along with -217 lines. H4-text slope 0.14
  vs H5-text 1.6 "contradiction" RESOLVED: different mechanisms (H4 = gate
  reorder, small size delta; H5 = loop shrink). slope-per-br is not a
  transportable quantity across cut shapes.
- in-proc A/B (tL1 -n300 x3 interleaved): INCONCLUSIVE (box noise +-5-9%
  across rounds; H5 direction-consistent +1.6% on clean rounds). Air decides.

## new pricing rules (text diets)

1. loop-size cuts (dead-arm/gate removal in u37_parse): price by STATIC
   asm delta (cc -S before/after) + self-share of touched lines, NEVER by
   dynamic-br x slope. H5-caliber: -217 lines -> +3.5 (one datum; more
   needed for a curve).
2. predicted-br-only cuts with ~0 size delta: model-floor +0.1-0.2/%
   (H4-text) stands; empirical-ceiling UNBOUNDED until PMU splits br/mem.
   report RANGE.
3. data-flow cuts (hist chains, put combining): price by self-share x
   chain-break factor (H1-class: g1 +0.8-1.3 from 2.0% hist self).
4. compiler-fold check MANDATORY: cc -S diff every spec-diet (span_hide
   = 0-delta KILL, see tl1stack drop). VRP eats dead retests at -O2.

## open (needs PMU when mL9 releases, or layer-A/B)

- H5 br-vs-mem split (l1d ld/st on tip-vs-H5 A/B): sizes the spill term.
- fetch curve: 2+ loop-size diets to fit %/line (g1 doesn't count: callee).
- tl1stack layer-A/B (H5/+span/+g1 separate) doubles as model data.
