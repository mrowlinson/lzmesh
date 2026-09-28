# LANE-P6-MCOPY8 — W5 match_copy word path + d<8 overlap tuning

STYLE: caveman. numbers-first. base 2eec7385. branch lanes/p6-mcopy8.
worktree tmp/wt-p6-mcopy8. scratch+evidence tmp/p6-mcopy8/ (force-added).
owns ONLY lz_u3_match_copy_scalar (+helpers) + 1 unit test.

## 0. verdict

- gates: FULL 0 NEW (12784) + hold 0 NEW (3008) + fresh EXACT-5
  (rows diff-empty + vectors diff-r identical, bases never re-run) +
  unit green BOTH modes (rc 0, 0 warnings, fail=0 all suites,
  mcopy 29/29 incl 8 guard probes) + bench n=35 uplift (BELOW) +
  TSVs+cmp+hist committed + this file.
- HEADLINE (dec medians vs 2eec7385 baseline, pooled n=70 =
  2 validity-gated n=35 sets): text L1 +13.8 / L5 +4.9 / L9 +3.1,
  mixed L1 +10.4 / L5 +9.0 / L9 +4.3; enc + L0-dec ~0 (+-5 noise).
  W5 +10-20% met on L1s + mixed-L5, partial (+3-5) on text-L5/L9.

## 1. distribution (measured BEFORE vectorizing, P3 lesson)

- method: temp LZ_U3_MCOPY_STATS hook (reverted; NOT in final diff) +
  bench-stats -n 1 per cell, 12 dist files + hist.py -> hist.txt.
- text L1/L5/L9: d>=8&n8-15 = 33.8/52.9/54.3% calls,
  42.6/63.0/63.9% match bytes. NEON-already (d16+n16+) = 0.2-0.4%B
  (P3 verdict confirmed: NEON path ~dead on text; word path = prize).
- mixed L1/L5/L9: target = 30.4/33.5/34.6% calls, 13.1/16.3/16.6%B;
  d1-fill = 44%B (L5/L9); d6-n64+ single run = 98KB = 46%B (L1).
- d2-7 elsewhere: <=0.4% calls, tiny n. L0/zeros: no matches (d1 only).
- sizes the win: u64 bulk+word tails hit 13-64% of match bytes;
  d1 splat hits zeros + mixed d1; d6 period-loop hits mixed-L1 run.

## 2. change (port/src/lzmesh_dec.c, scalar fn only, dispatcher untouched)

- d>=8: u64 bulk (n&~7; n8-15 in 1-2 ops) + lz_u3_mc_tail greedy
  4/2/1 (n<8 fully worded too). safety: op@s reads [s-d,s-d+k),
  written iff k<=d; 8<=d bulk, 4/2/1 tail, forward order.
- d==1: u64 splat fill + byte tail<=7 (chain-collapse semantics kept).
- d2-7: period-chunk word loops (chunk=d bytes, widths<=d: d2=u16,
  d3=u16+u8, d4=u32, d5=u32+u8, d6=u32+u16, d7=u32+u16+u8; first
  chunk reads pure history) + same capped tail (u32 gated d>=4).
- all paths exact-n, zero overrun reads/writes (tail widths exact;
  no wildcopy); overlap == single forward loop by the k<=d rule.
- memcpy-based ld/st16/32/64 (P5-W3 idiom), endianness-neutral
  (same-width pairs), local extern decl (file convention) + #undef
  guard vs <string.h> fortify macro for test inclusion.

## 3. unit (port/tests/unit/test_p6_mcopy.c, #includes dec.c)

- 27,720 vectors: d=1..8 + 9/15/16/17/31/64 x n=0..24 +
  25/31/32/33/63/64/65/100 x w={d,d+1,64..71} x 3 patterns
  (counter/prng/alternating) x scalar+dispatcher; ref = forward
  byte loop; canaries below w-d + above w+n + history-intact per
  vector; 8 mmap guard-page edge probes (bulk+tail @ page edge).
- default: PASS 1052 total, mcopy 29/29, fail=0 all suites, 0 warn.
- LZMESH_SCALAR=1: same 1052/29/29, 0 warn (rebuild covers scalar
  legs incl dispatcher-without-NEON).

## 4. battery (first-hand, new port_cli, bases never re-run)

- full 17/0: 12784 cells, 0 rows, cmp-identical -> PASS.
- hold 4/17: 3008 cells, 0 rows, cmp-identical -> PASS.
- fresh 4/21: 3008 cells, 5 rows, diff-empty + vectors diff-r
  identical -> FAIL=base FAIL (known ENC_DIFF x5, enc-side, untouched
  by this lane).

## 5. bench (n=35 = 5 runs x -n 7, interleaved, pinned corpus)

- base binary: 2eec7385 pre-change build (md5 ddcf0a69...), new:
  post-change (md5 ac057876...). corpus pins match P4
  (mixed 2d678b3f text 348be8c7 zeros fcd6bcb5).
- run A under loadavg 32 (sibling battery): noise-dominated
  (enc cells +-50% with enc.c untouched) -> DISCARDED (kept locally
  as bench-loadpoisoned/, NOT committed).
- validity gate (pre-registered): run-set counts iff untouched enc
  cells read ~0. sets bench/ + bench2/ both pass (enc +-6, centered
  0); pooled bench-pool/ n=70 primary (halves median SE).
- pooled (bench_cmp_pooled.txt): text dec L1 +13.8 (179.7->204.5,
  142-199 vs 183-212 lower-separated) / L5 +4.9 / L9 +3.1;
  mixed dec L1 +10.4 / L5 +9.0 / L9 +4.3; enc -2.4..+4.8, L0
  -3..-4 (no-match cells = noise floor); zeros ties (timer res).
- level pattern replicates across corpora (L1 > L5 > L9) though
  L9 has the largest word-coverable byte share (63.9%) ->
  copy-share-of-decode must shrink with level (g4 31% profile
  does not transfer to text). follow-up: per-level mcopy share
  profile; no further tuning this lane (gate met, honest partial).
- out-bytes: 24/24 keys symdiff 0 in all 3 sets.

## 6. evidence on branch (force-added, tmp/ ignored)

- tmp/p6-mcopy8/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p6-mcopy8/bench2/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p6-mcopy8/bench-pool/{bbase,bnew}/run{1..10}.tsv (20 files)
- tmp/p6-mcopy8/{bench_cmp.txt,bench_cmp2.txt,bench_cmp_pooled.txt,
  cmp.py,run_bench.sh}
- tmp/p6-mcopy8/{hist.txt,hist.py,dist-*.txt (12 files)}
- tmp/p6-mcopy8/{full,hold,fresh}/{summary.json,findings.jsonl}
- tmp/p6-mcopy8/{unit-default.log,unit-scalar.log}
- this file: tmp/byteexact/LANE-P6-MCOPY8.md
- NOT committed: bbin/ + bench{-base,-new,-stats} (repro binaries),
  bench-loadpoisoned/ (discarded set), smoke/, *.log run logs,
  fresh vectors/ (diff-r IDENTICAL to base).
