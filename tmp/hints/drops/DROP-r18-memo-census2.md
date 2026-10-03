# DROP-r18-memo-census2 (outline-helper -S price: inline drain footprint -5382 asm in parse)

memo: r18-memo | bed: enc_nodrain.c (k2 166B + t4 489B bodies stubbed, -S ONLY,
never run). both drains always_inline void; k2 = loop over i4_flush, t4 = i5 stores.
cc -O2 -S warn0 both. stub placement verified at defs (C12701/C13596).

## delta u37_parse (tip -> nodrain)

asm 19288 -> 13906 (-5382, -28%). ld 2087 -> 1343 (-744). st 1790 -> 1126 (-664).
br 1352 -> 1020 (-332). bl 332 -> 261 (-71). file total 77070 -> 71684.
per-site ~670 asm lines x8 sites (bodies + inlined callees i4_flush/i5-stores).

## read

outline-helper (a) ceiling = remove up to ~5.4K asm from the 19K-line parse
(fetch/decode/spill shape; L1-dead per census1 => pure codegen win IF layout
holds). TRUE outline delta smaller (keeps guards + 8 bl; stub folds dead code).
NOT a timing claim: hunter A/B + PMU gates it, layout-perturb gate pre-ship.
guard-reform (b) + L1-specialize (c) unchanged (census1).

## consumes

DROP-r18-memo-census1 (site table) | DROP-r18-tL9-shape1 (drain 18.8% live L9).
