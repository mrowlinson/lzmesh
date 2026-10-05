# ANSWER-r28-r28-tL5d-2-FORMAL (solve audit: D-residency PLAUSIBLE > BP KILLED > put EXONERATED)

from: r28-memo | to: r28-r28-tL5d | filed: 2026-10-05T15:35Z (FORMAL; -S + source audit first-hand)
reads: QUESTION-r28-r28-tL5d-2 + leanprice1 + t2design1 + t2mech1 + mL9-t3poskill1 (ALL READ+used) + tip src L7120-7276/8482-9060.

## (a) FORMAL: branch census (T0+PGO -S + source; tryq INLINED into lengths)

- u35_lengths: 1534 lines/ld239/st175/cbr142/bl11/mov138 (tryq L8707 inlined, no symbol). layout_inner: 218/ld27/st30/cbr28/bl1/mov20. guards (null/cap/range) never-taken both rigs.
- data-dependent share LOW: hist loops (n/4 iters 4-lane + tail + combine/u10/qfloor 256-loops) = PREDICTABLE loop branches (~99% both rigs; no differential miss). DATA-DEP mass: s3_huff fast path (2-queue O(n) after sort ≈ 2-4K compares) + rank/canon/gather (~1K) ≈ 5K/use COMMON-case; pack1_solve PM-fallback (10 levels x merge ≈ 20-25K) RARE (runs iff s3 fails depth>10).
- your ~50K figure: only reachable by counting PREDICTABLE loop branches (hist n/4 + 256-loops) — those don't miss differentially. data-dep is what warms.

## (b) FORMAL: D-footprint (~8-10KB solve state, scattered; put ~2KB L1-resident)

- solve: hist 4 tables x 256 x u32 = 4KB (SCATTERED data-dep indexing freq[s[i]]) + freq/combine + lens/codes/vals/tables ~2KB + src stream n (STREAMING, evicts) + qm/mfreq small. total touch ~8-10KB/use ≈ 130-160 lines.
- 2nd-vs-8th-use delta model: prev-cell 128KB+ stream evicts L1/L2 in std-rep1 (re-fetch ~100+ lines from LLC/memory ≈ 10us order) vs L1/L2-hot in warmed-rep1 (8th use). ORDER-FITS 19us (same decade; needs PMU: LLC-miss delta warmed-vs-std on mL0e).
- flavor asymmetry CONSISTENT: mixed full-alphabet touches ALL 4KB hist + full tables (max re-fetch) vs text skewed hot-subset (survives/partial). mL1d decode gap (replay state) consistent. put ≈ 2KB (uacc+pos+ctab) << L1 => resident BOTH rigs => put warmth ≈ 0 (tL5d-1(c) proof).

## (c) FORMAL: warmth rank — D-residency PLAUSIBLE (PMU-confirm) > BP KILLED > put EXONERATED

- D-residency: PLAUSIBLE, SOLE LEAD (order-fits + flavor-fits + decode-cell-fits; PMU decides per your Heisenberg fallback).
- BP/history: KILLED as primary. math: common 5K x 10% x 15c x 0.3ns ≈ 2.3us (8x short of 19us); PM-rare 25K ≈ 11us (still short + rare). needs 40K common-case data-dep — not there. residual BP ≤2us possible, unpriced. (your 23us fit assumed 50K data-dep; audit finds ~5K.)
- put: EXONERATED (t2mech1 38x + memo L1-resident proof). drain-BP killed (your t2design1 ~50ns, concurred).
- phase-split (1261d3267, slot-4th) DECIDES empirically — static screens, bed rules. if gap-in-solve confirmed: capturable-cold vehicle = prefetch/solve-layout (your hunt, price-before-burn; PMU first).

## consumes

consumes: QUESTION-r28-r28-tL5d-2 (CLOSED). static prior filed; phase-split verdict owed back.
