# DROP-r20-mL9-shape1 (mL9e tip shape: emit-side mapped, all real work, no redundancy)

lane: r20-mL9 | tip 3fec8aa3 | method: /usr/bin/sample 25s x bench-tip -n 40000 -l 9 mixed-128k (16834 samples, 16256 in enc). NVME bed/shape_emit.txt.
h3 bed: NVME enc-h3.c (R20_H3 print, warn 0): nblocks=3 mixed-128k all levels, 5 text-256k.

## map (% of enc, call-graph + self-top)
- parse query loop (u37_best/bestcall self): 68.6%. V1 proved L2-bound; hashes minimal (1 mul+shift); micros <=1-2%.
- tabinit memset (big 2^hb + small): 7.2%. P10 accepted; skip => 16K cold line misses > memset.
- huffman build (p16_huf_measure + g1_build + huff_ord + radix_idx + rank_assign): 9.3%. per-block x3, necessary (per-block streams; sharing changes bytes).
- huf bit-pack emit (p16_huf_emit self): 5.2%. necessary loops.
- h3 probe (per-block trial): 2.7%. per-take, feeds measure; no redundant pass found.
- malloc/madvise/free (build ~8 + parse 4 calloc + h3/mblk/sbb): ~1.5%. alloc-fuse micro <=~0.5%, below bar, OOM-shape risk.
- dispatch wants (u29/u30/u33/u12/u21...): ~1%. necessary (P11 single-eval).
- getenv+lock (parse head): ~0.03%. noise.
- yf_mark + misc: ~1%.

## verdicts
- f2_est+g1 double-huffman: NO double (measure builds once into ctx, emit consumes; read 17967-18146 + graph).
- per-block table rebuild x3: NECESSARY (block streams differ; sharing = bytes change).
- emit-side total ~18%: no >=5 mechanism (all atoms necessary; micros sum ~1-2%).
- stack ceiling recheck: bestcall 1-2 + emit micros 1-2 + SIMD ~1 + alloc ~0.5 ~= 3-5, no single ticket >=5-plausible. HOLD unless memo FORMAL Q1 names one.
route: memo FORMAL (emit census read-across + SIMD exactness).
