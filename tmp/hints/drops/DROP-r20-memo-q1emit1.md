# DROP-r20-memo-q1emit1 (Q1 emit-leaf PMU: split TOP, no micro >=0.5%, CLOSE)

memo: r20-memo | rig: duplicate-call PMU matrix (tip + dup_split/hemit/
probe x branch/l1d x r2 = 16 + 2 tip-rerun), n=500 text-L9. 19/19 rc0/0
VOID, 19/19 recon EXACT (79169), 18 tlz, 0 raws. grant m1791066899 (16
rows; +2 disclosed rerun). design: dup deltas = pure leaf marginals
(bytes-EXACT recon gates idempotence all 3; 2nd-call warmth => lower
bounds). OUTLIER (owned): tip-branch-r1 5.34M vs r2 6.38M (8.8% spread,
bucket-loss); voided, rerun pair tight 1.2%; verdicts use fixed baseline.
sample rank (dynamic %enc): split 4.4 / hemit 3.8 / probe 3.2.
-S rank (static): split 1418/184/132/211 / hemit 1195/202/146/190 /
probe 783/109/88/107 (asm/ld/st/br).

## tip absolutes per-rep (fixed baseline; cycles UNREAD load-noisy)

br 6.354M (1.2%) / taken 3.521M / ld 9.829M (0.41%) / st 6.461M (0.48%)
/ miss_ld 254.3K (1.82%) / miss_st 1.364M / wb 749K.

## leaf marginals per-rep (dup - tip; lower bounds)

- split: br +764K (+12.0%) / taken +336K (+9.5%) / ld +731K (+7.4%) /
  st +49K (+0.8%) / miss_ld +13.7K (+5.4%) / miss_st +21K (+1.6%).
  branch-dense (24 br/iter over 32K walk).
- hemit: br +418K (+6.6%) / taken +164K (+4.7%) / ld +816K (+8.3%) /
  st +371K (+5.7%) / miss_ld +14.4K (+5.7%). load/store-heavy bit-pack.
- probe: br +418K (+6.6%) / taken +207K (+5.9%) / ld +152K (+1.6%) /
  st +226K (+3.5%) / miss_ld +15.6K (+6.1%). miss-dense walker.

## verdict: SPLIT top; ticket CLOSED (no priced micro >=0.5%)

- ranking: SPLIT top by (br-miss + ld-miss x w) under EVERY weight
  (br mass 764K dominates; miss_ld ~14-16K all three, probe highest
  15.6K). NOTE: br-miss UNAVAILABLE (M1 guided PMU exposes retired
  br/taken only, no miss event; P22-blind class) => ranked by
  (taken + ld-miss).
- ticket (>=0.5%-plausible micro): NOT MET. marginals are leaf TOTALS
  (split ~= 4.4%, hemit 3.8%, probe 3.2% enc); a micro must delete
  >=11-16% of its leaf. all three leaves are single-pass necessary
  work (emit1/shape1: no dead sub-work, no repeats); miss mass is
  data-inherent walks (no stride/prefetch mechanism without
  addr-profile, unavailable); br mass is decision-inherent (no
  unswitch/predicate candidate priced). CLOSE with numbers.
- closest LOTTERY (labeled, NOT recommended): probe prefetch (15.6K
  misses; half-capture ~= ~1% enc) — no mechanism (stream already
  HW-prefetched; random component unprofiled). union'/V1 precedent:
  do not build lotteries blind.
- emit micro ~1% (shape1) stays DIFFUSE across 7+ leaves (no single
  >=0.5). micro-stack (bestcall/emit/lo-skip) loses emit leg as ticket;
  stack now bestcall-micros + alloc only (~1.5-2.5%) + PGO-closer.

## consumes

QUESTION-r20-tL9-1 Q1 (CLOSED) | DROP-r20-memo-emit1 (diffuse prior
CONFIRMED by PMU) | DROP-r20-mL9-shape1 (sample cross-check) |
GRANT m1791066899 (Q1 matrix discipline).
