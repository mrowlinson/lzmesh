# LANE-P1-PROFILE (encode+decode release profile). SHIP: HOTSPOTS.md (docs only).

STYLE: caveman. terse fragments. numbers-first. no filler.

## 0. verdict

- ship: tmp/p1-profile/HOTSPOTS.md (this lane file = pointer + gates). 0 code edits anywhere (port/ untouched, read-only brief honored).
- base: 136a3b2b. branch lanes/p1-profile (own worktree tmp/wt-p1-profile).
- headline: enc e09/e01 84-94% in libc getenv (uncached per-byte env knobs). enc e05 = huffman emit 34 + pack1 22 + owned 15. enc e00 = pack1 47 + bit-emit 42. dec = sym-decode 33-88 + replay 6-46 (shape-dependent).
- p1-bench filed nothing at run time (no tmp/p1-bench/, no PARTIAL): chose corpus per brief fallback (battery vectors + synthetic, documented in HOTSPOTS.md sec2).

## 1. what ran

- build: ship flags -O2 (port/Makefile default), in-process harness (tmp-only scratch, uncommitted).
- tool: macOS sample(1), 14s @ 1ms, 12 configs (6 enc + 6 dec), 7-10.5k samples each.
- twin: -g -O2 rebuild for DWARF line attribution (same sources/flags/link; __text +64B; identical out-bytes; 2nd full run agrees with ship run on all headlines).
- corpus: 7 battery raw inputs (verify-aa base-fresh) + 5 synthetic (sparse/zeros/random/textlike, seed-pinned). all roundtrip OK every level before profiling.
- throughput: enc e09 0.2-0.9 MB/s, e05 12, e01 0.8-1.2, e00 17. dec 38-860 MB/s by shape. (noisy box, ranges over 2 runs.)

## 2. top10 (enc% / dec% self; details in HOTSPOTS.md)

1. libc getenv tree — enc 84-94 (e09/e01) / dec 0. sites enc:12414/:12426/:11647/:10464/:10473/:12104/:12389.
2. lz_u6h_decode_sym dec:1066 — enc 0 / dec 33-88. bit-peek dec:937-949.
3. lzmesh_pack1_solve enc:6690 — enc e00 47 / e05 22 / dec 0.
4. lz_u3_replay dec:1556 — enc 0 / dec 6-46.
5. lzmesh_u35_emit_inner enc:8509 — enc e00 42 / dec 0.
6. lzmesh_h3_huf_block enc:15774 — enc e05 34 / dec 0.
7. lz_u3_dist_resolve dec:1515 — enc 0 / dec 0-21.
8. lzmesh_u37_owned enc:12849 — enc e05 15 / dec 0.
9. lzmesh_u35_lengths enc:8246 — enc e00 9 (58 tot) / dec 0.
10. lzmesh_v2sm_deal enc:14074 — enc e05 6.3 / dec 0.

## 3. gates (FINAL)

| gate | need | got |
|---|---|---|
| release build | -O2 ship flags | -O2 Makefile default PASS |
| corpus | bench-coord or documented fallback | fallback documented (sec2) PASS |
| roundtrip | all corpus OK | 7/7 inputs × levels PASS |
| profiles | enc+dec, per level | 12/12 PASS |
| hotspot list | top10 + file:line + enc% + dec% + level split | HOTSPOTS.md sec4+6 PASS |
| vector notes | per hotspot | sec4-5 PASS |
| read-only | 0 port/ edits | port/ clean PASS |
| commit | local-only | this commit PASS |

## 4. APPLIED-HINTS

- none.
