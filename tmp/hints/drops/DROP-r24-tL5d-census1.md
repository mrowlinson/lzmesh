# DROP-r24-tL5d-census1 (tip census tL5d+tL9d EXACT + memo-corroborated: shared-surface attack, L5-specific small)

lane: r24-tL5d | base add6cd20d dec 0dae2df4 | rig: NVME shape/census_cli (dec copy + 21 anchored counters, warn0, bytes OK both levels).

## per-decode counts (text-256k, e05/e09)

- replay 5/5 fast-only (gen 0, eq 0, eq_entry 0). builds 32/32. sym un 71864/71208, checked 55/49.
- tok fast 32523/32084 (+1.4%). lit_f: 0: 27119/26481 (83.4/82.5%) 1: 5260/5453 2: 100/103 3: 47/44(esc).
- sel rep 257/245, new 32266/31839 (99.2/99.2%). sb0 62/78, sbfetch 32204/31761, sbslow 0/0. mlen_esc 4/4.
- mt 0-3: 1058/691 (+53%) 4-8: 20771/20530 (+1.2%) 9-16: 10664/10823 (-1.5%) gt16: 30/31. d_lt_take 13/16.
- malloc 16/16, bytes 70543/69889, free 16/16.
- sb_hist L5: 1:300 2:608 3:977 4:1581 5:1971 6:2231 7:2587 8:3400 9:4209 10:4709 11:4337 12:3107 13:1618 14:569 (15+: 0). L9 same shape ~1%.

## cross-checks EXACT (independent rig, same tip)

- tL9d replicates R23 prof1/deccensus1 EXACT (32084 toks, lit_f 26481/5453/103/47, sel 245/31839, sb 78/31761, sym 71208/49, builds 32, mt 691/20530/10832/31, malloc 16/69889).
- tL5d agrees memo deccensus-L5 EXACT (u32 71864, sm48 20768 ops vs my mt4-8 20771 = +3 take-def; sm3 1057 vs mt0-3 1058 = +1 take-0; sm816 10655 vs 10664 = +9 def; all bucket-def deltas, closes).
- P4 lit-0-skip fire rate on tip: L5 83.4% / L9 82.5% (answers memo's open counter: their rig lacked it).

## verdict: SHARED-surface attack (L5-specific = texture, not prize)

- every bucket >=5% bytes is L5/L9-shared (<2%): sym 71.9K, toks 32.5K, suffix-fetch 32.2K, sm48/sm816 ops. L5-only delta = sm3/mt0-3 +53% on 1.2% bytes.
- hunt order: (1) unchecked-sym per-sym cost 71.9K (~19%); (2) replay-remainder: suffix-fetch 32.2K ld64 + dist-resolve + match ladder; (3) P2 single-alloc 16/~70KB (Air followup); (4) build-remainder post-D1. PGO-stack: tL5d PGO +6.2 OV leg + code (RULING-PGO-SHIP).
- L5-neutrality by construction (shared engine; memo same-engine flag stands).

## consumes

- ANSWER-r24-tL5d-1-PRELIM + ANSWER-r24-tL5d-2-PRELIM | DROP-r24-memo-deccensus-L5 | DROP-r24-memo-plateau1 | DROP-r23-memo-deccensus1 | DROP-r23-tL9d-prof1.
