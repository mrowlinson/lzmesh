# LANE-P5-WORDLOAD — W3 word-load head ops (SHIP)

STYLE: caveman. base f333e4ac. branch lanes/p5-wordload.
worktree tmp/wt-p5-wordload. scratch tmp/p5-wordload/.

## 0. verdict

- SHIP. gate 8/8: FULL 0 NEW (12784 cells), hold 0 NEW (3008),
  fresh EXACT-5 (rows cmp-identical + vectors diff-r-identical),
  unit green BOTH modes (exit 0, 0 warnings), bench uplift n=35,
  TSVs+cmp committed, this file.
- uplift (n=35 median, interleaved vs f333e4ac baseline binary):
  enc text L1 +2.4 / L5 +9.2 / L9 +6.2,
  mixed L1 +11.3 / L5 +5.8 / L9 +13.3; controls ~0 (L0 +-1.6,
  zeros-enc 0.0 all, dec +-3.5 noise, dec.c UNTOUCHED).
- HEADLINE (enc medians): mixed L9 +13.3%, text L5 +9.2%.
- text-L1 +2.4 bands overlap (9.71-12.69 vs 10.40-13.31, loaded
  box); other 5 scan cells separated-or-better. below W3's
  +10-20 L9 hope on text (+6.2), meets it on mixed (+13.3).

## 1. change (port/ +111/-23, owns ONLY head-op functions)

- port/src/lzmesh_enc.c: new lzmesh_wl_ld16/32/64 (memcpy =
  unaligned-safe ldr; BE bswap + no-__BYTE_ORDER__ byte legs)
  + lzmesh_wl_load_n (exact-width decomp 8/4/2/1, n>8 clamp
  defensive — old loop UB past 8, max call-site n is 8).
- lzmesh_u2_load_n enc:143, lzmesh_u12_load, lzmesh_u18_load ->
  wl_load_n. lzmesh_u2_head_eq enc:169 -> word XOR-cmps early-
  exit on mismatch. lzmesh_i5_heq: bounds checks VERBATIM, loop
  -> head_eq (hd in {3,5} all 16 call sites).
- n census (all call sites): load {3,5,7,8}, heq {2,3,4,5,6,7}.
- NO-OVERRUN by construction: widths derive from n (never fixed
  8); every word load inside [p,p+n) = subset of bytes the old
  loop read. proof: unit guard-page n=0..8 (sec2) + ASan + full
  battery (sizes 0..64 incl, all inputs).

## 2. unit (new test_p5_wordload.c, committed)

- 5/5 pins both modes: load-diff (~25k checks, n 0..8 x off 0..8
  x PRNG+patterns, all 4 load entry points), heq-diff (864k,
  equal + every mismatch site x unaligned pairs), exact-alloc
  (ASan tripwire), guard-page (mmap+PROT_NONE edge, n=0..8),
  i5heq-edges (size 0..10 x hd 3/5 x full cur/p grid + EMPTY).
- base byte loops embedded verbatim as ref_ oracle.
- negative control (scratch negctl, NOT committed): fixed-8
  memcpy at same edge -> SIGBUS 138. tripwire live.
- ASan build (scratch): 5/5 exit 0.
- suite totals: default exit 0 (1029 PASS lines, XFAILs only),
  scalar exit 0, 0 warnings both (logs committed).

## 3. battery (first-hand, this lane binary, ship flags)

- full 17/0: 12784 cells 0 fail PASS (469s). findings 0B,
  cmp-identical to tmp/verify-p4/merged-full.
- hold 4/17: 3008 cells 0 fail PASS (125s). identical.
- fresh 4/21: 3008 cells 5 ENC_DIFF (136s). rows cmp-identical
  + vectors/ diff-r -q IDENTICAL vs merged-fresh base.
- bases never re-run (setdiff vs verify-p4 only).

## 4. bench (n=35 = 5 runs x -n 7, interleaved base/opt)

- pinned: tmp/p5-wordload/bench/{bbase,bnew}/run{1..5}.tsv
  (168 rows each). cmp: bench_cmp.txt (p4 cmp.py verbatim).
- baseline: git-archive f333e4ac port/ + pinned corpus copy,
  ship flags. corpus md5: mixed 2d678b3f, text 348be8c7,
  zeros fcd6bcb5 (= P4 pins).
- out-bytes: base-vs-new (corpus,level,op,inb,outb) keys
  24/24, 0 diffs.
- box loaded (loadavg ~33): bands wide, medians all scan-6
  positive, controls ~0 = real.

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/p5-wordload/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p5-wordload/bench_cmp.txt, cmp.py, run_bench.sh
- tmp/p5-wordload/{full,hold,fresh}/{summary.json,findings.jsonl}
- tmp/p5-wordload/unit-{default,scalar}.log
- this file: tmp/byteexact/LANE-P5-WORDLOAD.md
- NOT committed: basebuild/, fresh vectors/ (IDENTICAL to
  verify-p4 base), sniff TSVs, w3t/w3t_asan/negctl binaries.

## 6. merge notes

- touches ONLY enc.c head-op functions + 1 new unit test.
  disjoint from predicate-hoist (W1) call sites. no conflicts
  expected with sibling P5 lanes outside enc.c.
- lanes/lane-4 untouched (all work on lanes/p5-wordload).
