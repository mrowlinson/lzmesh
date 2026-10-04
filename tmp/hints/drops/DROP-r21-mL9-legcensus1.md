# DROP-r21-mL9-legcensus1 (bestcall leg-trip census: mixed-L9 FRESH + text corroboration; MICRO-1 lead: dead post-extend floors)

lane: r21-mL9 | tip 3fec8aa3 | bed: NVME enc-legcensus.c (mk_legcensus.py, 40 counters, warn0).
bytes EXACT 9/9 cells (mL9e 32708 etc.) + IDENT-x2. NOTE: bench -n 1 = 2 encodes (all counts /2 per-rep; ratios exact).
corroboration: text /2 == memo bestcall1 EXACT (rep0 32613/134, rep1 58537/771, ext 64703).

## mixed-L9 per-rep (/2; FRESH — memo bedded text only)

- cur: best 22112, rep-win 40. slot h1 pr 22072 > qok 3429 (15.5%) > he 3137 (91.5%!) > ext 3137 > lt 0, ff 0, win 3137.
- h2 pr 18935 > qok 1938 (10.2%) > he 1677 (86.5%) > win 1677. h3 pr 17258 > qok 13741 (79.6%) > he 1091 (7.9%) > ext 1091 > lt 0, ff 122 (11.2%), win 969. d3 901/d4 190/d5 0/d6 0. yf 0.
- peek: slot 5590, rep-calls 10245 (2 sites). P-h1 qok 53.3% > he 98.2% > win 2925. P-h2 win 1639. P-h3 win 694, ff 78. yf 0.
- rep (r8 agg): rf 100% pass (0 fails both cells!), hepass 157, floor 0, win 157. STOCK_rep 1/encode mixed-only (parse peek fallback), else 0.

## text-L9 per-rep (/2; corroborates + extends)

- all lt 0 (h1/h2/h3 cur+peek), h1/h2 ff 0, floor 0, yf 0. h3 ff 122/93. STOCK all 0. L5/L1: lt/floor/yf 0 everywhere (h3_ff ~135-140/encode).

## MICRO-1 lead (dead post-extend floors; R7-D2 precedent class, L5/L9 extension)

- PROOF: u37_extend scalar+NEON return len>=need always (len inits need, only grows; early-return len too). every `ln<K,K<=need` check dead.
- sites: r8 floor (need 2/4, MINREP 2) + rep-loop floor + 10 slot `ln<K||filt` (stock3+r0_3+r1_3+h1only1, K==need) + MX `ln<6` (need MXHEAD 6). K5 `ln>=7` live, kept.
- variant (mk_micro1.py): builds warn0, pins EXACT 9/9, file 76994>76675 (-319), parse 19230>18911 (-319), ld/st/b./bl 2745/1186/1020/332 > 2783/1205/996/332, frame 928>912. cmp -22, cbz same, filt_maxd refs 12>16.
- FLAG: +38ld/+19st (remat/spill?) vs -24br. dynamic unknown: needs PMU ld/st/br A/B (counts, load-proof) or Air. est ~0.2-0.5%.
- L5-shared fns touched (r0/rep/MX/h1only): L5-neutrality gate REQUIRED. L5 census lt/floor 0 corroborates soundness.

## doors closed with numbers (no build)

- range-die path: he|qok 86-98% (in-range ~= certain match) => no skip exists past q<pos (safety-ordered). load-bound class stood.
- h3 small-table: qok 79.6% x he 7.9% => 12.5K doomed head_eq loads/encode mixed; tag-array dodge arithmetically dead (1.67M tag writes vs 12.5K loads).
- h3 filter LIVE (ff ~11% both cells, dist-gated ln3/4): no delete. h1/h2 filter ff 0 on flagship (size-gated delete needs parse-level gate; dust, parked).
- r-fuse 100% pass (0 fails, both cells, 465K probes): pos-0-only arm, keep (unprovable universally), predictable.
- YF decline 0/0 both cells: gate evals ~1-2K/encode all-pass; hoist needs loop-versioning (bloat risk), parked dust.

route: memo Q1 (MICRO-1 class confirm + dead-compare sweep ask + T2-interpose ticket) + hunter stack hunt (emit/g1/radix/split reads next).
