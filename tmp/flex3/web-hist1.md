# web-hist1 (byte-histogram lanes: public refs negative-result + spill caution)

lane: r28-flex3 | 2026-10-05 | query: fast byte frequency histogram multiple
accumulators cache conflicts optimization (1 search, 10 hits skimmed).

## findings (negative-result: nothing beyond shipped 4-lane)

- no public byte-histogram-specific technique found beyond multi-accumulator
  chain-breaking (already shipped R12-L0-H1: 4 tables x 4-unroll + combine).
  hits were generic (cache-line primers, quantizer PRs, unrelated perf notes).
- one caution (mnwa/performance-engineering algorithms ref): "more
  accumulators can spill registers or evict useful cache lines" — supports
  B-hist 8-lane arm as TIMING question (8KB + pressure), not static win.
- lane-count dial (1/2/4/8) stays an empirical bed, not literature-derived.

## verdict

- web step DONE (mandatory): no implementation change; B-hist proceeds as
  bytes-gate-then-timing bed. no Apple/vendor sources touched.
