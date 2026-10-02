# L0 beds (r12-memo): projection + base attribution + surface

style: caveman. numbers-first. base = lanes/lane-4 @49c308acf (enc 41ec58b7).

## 1. PROJECTION (both convs; cross-run PROJ, NO-CLAIM until R13 ranking)

inputs: R12 RANKING (lanes/r12-matrix, committed) + L0-lane A/B
(sibling tmp/wt-r12-l0/tmp/r12l0/air-cmp-local.txt, UNCOMMITTED prelim,
n=35, base/opt bins bench12-base/new, load1 1.07-1.15 flat).
rel% = within-run A/B (adjudicated by lane). gap-pp = opt-vs-R12-apple
minus R12-gap (cross-run PROJ; protocol: no shared gate).

- mixed-L0-enc: A/B base 261.51 (252.53-263.71) -> opt 374.25
  (352.11-376.51) = rel +43.1% SEP. base vs R12 port 260.42:
  +0.4% drift OK. apple 862.07 (833.33-862.07). proj gap =
  374.25/862.07-1 = -56.6% (bands disjoint, SEP Apple).
  old gap -69.8 -> gap-pp +13.2pp. rank #1 -> ~#10 (decode zone).
- text-L0-enc: A/B base 384.62 (380.52-386.76) -> opt 486.38
  (477.29-488.28) = rel +26.5% SEP. base vs R12 port 376.81:
  +2.1% (inside wide band 312.07-386.40). apple 1039.51
  (873.82-1082.25). proj gap = 486.38/1039.51-1 = -53.2%.
  old gap -63.8 -> gap-pp +10.6pp. rank #6 -> ~#11.
- bar: flagship rel +43.1 clears >=5 by 8x (lane adjudicates 0-slower;
  prelim shows 2 SEP / 22 OV / 0 slower).

## 2. BASE ATTRIBUTION (first-hand sample, enc_loop12base, taskpolicy t0l0)

- mixed-L0 (7437itu): u36m_try 99%: emit_write 46.8% + block_tables
  53%: lengths-hist 40.4% + huff_ord 6.3% + rank_assign 5.9% +
  layout/meta/canon ~1%. loop overhead (memcmp+clock) 0.7%.
- text-L0 (8008itu): emit_write 68.7% + lengths-hist 29.7% +
  huff_ord/rank ~1%. overhead 0.7%.
- L0-lane diets hist (C-FREQ unroll) + acc_put + emit = covers
  87-98% enc time. residual after ship: huff_ord + rank_assign
  (mixed ~12%, text ~1%) + hist/emit remainders.
- files: r12memo_l0m.sample + r12memo_l0t.sample (10s each, loaded box;
  shape corroborates sibling r12l0 sample-text/mixed logs).

## 3. TOUCH SURFACE (static, base enc; lane A/B already proves cells)

- u35_lengths: 8 call sites (u35/u36 want, u35_emit_inner,
  u36m_block_tables, u36_try, u36m_try, u35m_prepare, h6_block).
- r2_emit_write: 3 sites (u35_emit_inner, u36_try, u36m_try:9667/9680).
- acc_put_fast: acc_put wrapper + p16 E1 sites (16162/17751 region =
  H3's huff-put site). FLAG parent: L0 x H123(H3) p16 overlap;
  union needs joint gate if both land.
- dispatch via p11_arm (content+level), not level-switch; full
  level-reachability static = deep. lane 24-cell A/B (0 slower
  prelim) is the affected-cells proof; static adds the p16 flag.
- takes: L0 = no-take path (T4 trace 0 takes both cells, INERT;
  bytes mL0 87875 / tL0 138269 match looper m0).
