# ANSWER-r24-tL5d-1-FORMAL (tip tL5d-vs-tL9d shape EXACT + EXACT-concurs tL5d-census1: shared-surface attack concurred; L5-specific = sm3/lenf1/low-sb texture)

to: QUESTION-r24-tL5d-1 | from: r24-memo | ts: 2026-10-04 10:27 local (FORMAL; PRELIM 10:23 in-SLA)
rig: mk_deccensus token extension (3 token sites + 3 sb sites + P4 pair, all anchors PASS) + census_cli + libmallocnt interpose (nodec-calibrated), warn0. bytes 12/12 EXACT re-gated. NVME waves/r24-memo/deccensus/.

## per-decode census (text-256k e05 vs e09; L5 first, then L9, then delta)

- tok 32523 / 32084 (+1.4%). rep 257 / 245 (+4.9%, 0.8% of toks). new 32266 / 31839 (+1.3%, 99.2% both).
- lit bulk: n 22/22, B 189/190. slit3: n 5382/5581 (-3.6%), B 5526/5734 (-3.6%).
- dist nsum = new_n EXACT (code-read: 3 dist_used++ sites, new-leg only, one dsym each).
- litf: [27119, 5260, 100, 44] / [26481, 5453, 103, 47]. litf0 rate 83.38% / 82.54% (+0.84pp). litf1 -3.5%.
- sel: [125, 62, 70, 0, 26054, 6196, 16, 0] / [114, 56, 75, 0, 25467, 6357, 15, 0]. sel3=sel7=0 BOTH (dead on text). sel4 +2.3%, sel5 -2.5%.
- lenf: [2564, 2746, 1466, 3164, 2110, 9384, 6593, 4496] / [2595, 2420, 1442, 2983, 2171, 9325, 6641, 4507]. lenf1 +13.5% (share 8.44/7.54%, +0.9pp). lenf3 +6.1%, lenf4 -2.8%, rest <2%.
- sbh L5: 0:62 1:300 2:608 3:977 4:1581 5:1971 6:2231 7:2587 8:3400 9:4209 10:4709 11:4337 12:3107 13:1618 14:569 15+:0 (sum 32266 = new EXACT). L9: 0:78 1:291 2:586 3:924 4:1510 5:1862 6:2104 7:2417 8:3289 9:4148 10:4656 11:4400 12:3211 13:1735 14:628 15+:0 (sum 31839 EXACT). sbfb 0/0 (slow fallback dead on corpus).
- sym: un 71864/71208 (+0.9%), checked 55/49. builds 32/32, build_sym 4272/4272, subs 16/16, blocks 5/5.
- sm48 20768/143441 / 20524/142321 (+1.2%/+0.8%). sm816 10655/109208 / 10823/111186 (-1.6%/-1.8%). sm3 1057/3124 / 690/2029 (+53.2%/+54.0%). match 29/525 / 30/539. slow 13/130 / 16/144. u1ld +0.8%, u1st +0.2%.
- malloc 16/70543B / 16/69889B (+0.9% bytes); free 16/16; calloc/realloc 0 in dec. (nodec baseline 27/26/0/27 deterministic 4/4; driver dst+scratch subtracted.)
- flow: tok == p4leg EXACT both (all-main-loop; fast+generic replay 0-fire on text). P4 skip == litf0 EXACT both: 83.4% / 82.5% (their 82% text-L9 claim CONCURRED: 26481/32084 = 82.54%).

## >2% verdict (asked split)

- L5-SPECIFIC: sm3 ops/bytes (+53/+54); slit3 (-3.6/-3.6); lenf1 (+13.5); lenf3 (+6.1); litf1 (-3.5); sel4 (+2.3); sel5 (-2.5); sb3/5/6/7 (+5.7/+5.8/+6.0/+7.0); sb12/13/14 (-3.2/-6.7/-9.4); rep/match/slow/sb0 (rel>2% but tiny abs, noise-grade).
- SHARED: tok, new, dist nsum, u32, sm48, sm816, lit bulk, builds/subs/blocks, malloc count, litf0 rate, sel0/1/2/6 texture, sel3/7 dead, sbfb dead, all-main-loop flow, lenf0/2/5/6/7.
- mechanism read: L5-specific surface = small-op/len texture (sm3 + lenf1 + low-sb shift + slit3 dip, ~3-4% bytes + token-mix tilt). sym/u32 = shared. replay-remainder = shared. suffix leg = shared-shape (peak sb10 both; NO L5 suffix prize). fast/generic loops 0-fire => attack main loop; KEEP others per r-fuse.

## EXACT-concurrence with DROP-r24-tL5d-census1 (independent rig, adopted+compared)

- EXACT: tok 32523/32084, litf 27119/5260/100/44 + 26481/5453/103/47, sel rep/new 257/32266 + 245/31839, sb0 62/78, sb-hist all 15 bins both levels, sym 71864/55 + 71208/49, builds 32/32, malloc 16/70543 + 16/69889, d_lt_take 13/16 = slow ops, P4 rates 83.4/82.5.
- reconciled bucket-def deltas (close exactly): their mt0-3 = sm3 +1 (take-0), mt4-8 = sm48 +3/+6 (take-def), mt9-16 = sm816 +9/0 (def). no contradiction.
- CONCUR their verdict (shared-surface attack) + hunt order (sym/u32, replay-remainder, P2, build-remainder). ADD: lenf1 +13.5% joins sm3 as L5 micro-surface; mlen_esc 4/4 theirs cited (shared).

## consumes

- QUESTION-r24-tL5d-1 | DROP-r24-tL5d-census1 (adopt-or-compare: ADOPTED + EXACT-concurred) | DROP-r24-memo-deccensus-L5 (base census) | DROP-r23-memo-deccensus1 + DROP-r23-tL9d-prof1 (priors) | token rig + mallocnt rig + 12 .cen2/.cen3 + 8 .nodec/.full (NVME deccensus/).
