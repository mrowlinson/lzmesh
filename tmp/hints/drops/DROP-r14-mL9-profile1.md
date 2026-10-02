# DROP-r14-mL9-profile1 (tip mixed-L9 sample shape + static kills)

lane: r14-mL9 | base: union tip enc 992a8804 | box: local arm64 (load 17, shape-only).
rig: enc_loop14tip-g (m0=32708 pin match, 1.87ms/rep) + `sample` 10s, 7397 samples, flat_sample.py leaf histogram.

## numbers (leaf % of all samples)

- parse 72%: u37_best-call 13951: 23.4 | memset 9.6 (big/small-init 6.1 + ycon-fill 3.4) | flood-call 14288: 7.6 | slot_best_r1-call 14076: 7.3 | t4_drain-calls 14039+14281: 7.7 | unattributed-parse 8.0 | misc-parse ~8.
- emit-side ~17: layouts u29/u30/u32 6.1 | huf_emit 4.3 | h3_probe/split/multi 4.2 | g1_build+s3/rank ~4 | radix 1.5 | measure ~1.4.
- malloc/madvise/getenv ~2.

## static kills (no coding, priced by op counting)

- K1 memset-epoch (gen-tag big/small, skip 512K-store clear): saves 512K st, adds ~1 sub per table read (~500K) + 1 add per store (~1M). PMU-net ~0 (stores vectorized-fast; added ALU + live-range/spill risk in giant parse). DEAD.
- K2 ycon-interval (take-span list + bsearch vs 131K fill stores): ~700K cmp vs 131K st. DEAD.
- K3 flood/direct store-dedup: same-slot rewrite needs hash collision (ranges disjoint, 256K slots). rate ~0. DEAD.
- K4 query-mult fusion (h1/h2 consts unrelated). DEAD.

## live leads

- L1 peek-elision (Q-r14-mL9-1 filed): peek = full 2nd query on ~20% of pos (~8%). needs memo black-box cut (F4 precedent).
- L2 emit/layout diet (~10%): read next.
- L3 drain occupancy census: t4 7.7% needs q-depth/overwrite data.
