# LANE-P3-MERGE — union p3-harden + p3-n1 + p3-n2

STYLE: caveman. base 7500c15a. branch lanes/p3-merge. worktree tmp/wt-p3-merge.

## 0. verdict

- PASS 7/7. union byte-exact: FULL 0 NEW, hold 0 NEW, fresh EXACT-5
  (rows+vectors byte-identical to verify-p2 base), unit green BOTH modes.
- uplift (n=35/cell median, merged vs 7500c15a baseline binary, noisy box
  load ~260, interleaved runs): enc text-L5 +15.2%, text-L9 +8.1%,
  text-L1 +2.7% (N1 extend); dec all cells +-3% noise (N2 no-gain
  reconfirmed); harden ~0 by design (2-line boundary exactness).
- HEADLINE (bench-corpus text-256k dec): L0 +0.1%, L1 -0.3%, L5 -1.6%,
  L9 +2.9% — all inside noise. no dec flip.
- SECONDARY (g4 1M textlike, SAME n=35 method): dec L0 +1.8%, L1 -1.0%,
  L5 +0.7%, L9 -1.9% (noise); enc L5 +11.3%, L9 +8.0%, L1 +3.3% (N1 holds
  on match-rich 1M). g4 regen byte-identical (sha fa6dd141...).

## 1. shipped lanes (first-hand)

- lanes/p3-harden @ a639fa82: pack1 cap-257 (sub saturates 257, take-gate
  fails iff sub>256 = exact pre-P2 expand boundary) + test_pm_diff.c
  oracle differential. port: enc.c + PM_DIFF.md + test_pm_diff.c.
- lanes/p3-n1 @ f27714d4: NEON u37_extend (16B vceq/ctz) + dispatcher +
  LZMESH_SCALAR hook. port: enc.c + test_p3n1_extend.c.
- lanes/p3-n2 @ 82bdf644: NEON dec match_copy d>=16 bulk + dual scalar
  hooks. port: dec.c + Makefile. self-reports ~0 uplift (98% copies n<16).
- lanes/p3-filtercaps @ 8cacb809: ANCESTOR of 7500c15a (merge-base = self).
  already in base. nothing to merge.

## 2. union (6 files, +1216/-8 vs base)

- port/src/lzmesh_enc.c: harden hunk (pack1 ~L6796) + n1 hunk (extend
  ~L10380). disjoint regions, n1 diff applied clean onto harden version.
- port/src/lzmesh_dec.c + port/Makefile: from n2 verbatim.
- port/tests/unit/test_pm_diff.c + PM_DIFF.md: from harden verbatim.
- port/tests/unit/test_p3n1_extend.c: from n1 verbatim.
- lanes/lane-4 untouched (all work on lanes/p3-merge in tmp/wt-p3-merge).

## 3. gates (ALL GREEN, rerun first-hand on merged tree)

- unit default: exit 0, 0 warnings, 0 FAIL (6 XFAIL gate-clean).
  p3n1 pins PASS, pm-diff cases=100134 mm=0.
- unit LZMESH_SCALAR=1: exit 0, 0 warnings, 0 FAIL (same 6 XFAIL).
- full 17/0: 12784 cells 0 fail PASS (918s). findings 0 bytes = base.
- hold 4/17: 3008 cells 0 fail PASS (201s). findings 0 bytes = base.
- fresh 4/21: 3008 cells 5 ENC_DIFF (234s). rows byte-identical (cmp)
  + vectors/ diff -r -q IDENTICAL vs tmp/verify-p2/merged-fresh.
- bench out-bytes: base-vs-new (corpus,level,op,inb,outb) key sets equal:
  24/24 pinned + 8/8 g4, 0 diffs over 1120 samples.
- build: 0 warnings, merged + baseline binaries.

## 4. bench detail (n=35 = 5 runs x -n 7, interleaved base/opt)

- pinned: tmp/p3-merge/bench/{bbase,bnew}/run{1..5}.tsv (168 rows each).
- g4: tmp/p3-merge/bench-g4/{bbase,bnew}/run{1..5}.tsv (56 rows each).
- cmp: tmp/p3-merge/bench_cmp.txt (cmp.py, P2 script verbatim) +
  bench-g4_cmp.txt (same median/p10-p90 math, g4 key).
- baseline: git-archive 7500c15a port/ + pinned corpus copy, ship flags.
- noise note: box load ~260 during runs (parallel lanes). enc-L5/L9 gains
  replicate n1's quiet-box numbers (+13.8/+5.0 -> +15.2/+8.1 text,
  +11.3/+8.0 g4); dec wiggles +-3% both corpora = noise, matches n2's
  structural diagnosis (bulk path covers 5.5% copy-bytes).

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/p3-merge/bench + bench-g4 TSVs (20 files), bench_cmp.txt,
  bench-g4_cmp.txt, cmp.py, run_bench.sh, gencorpus.py
- tmp/p3-merge/{full,hold,fresh}/{summary.json,findings.jsonl}
- tmp/p3-merge/unit-{default,scalar}.log
- this file: tmp/byteexact/LANE-P3-MERGE.md
- NOT committed: basebuild/, g4corpus/ (regen via gencorpus.py, sha above),
  oracle_probe copy, vectors/ (fresh IDENTICAL to verify-p2 base), *.log
  run logs under bench dirs (empty stderr).

## 6. provenance

- date: 2026-09-28. cleanroom: union-only, no new codec logic.
- parent return: branch lanes/p3-merge, uplift = enc-L5/L9 only, dec ~0.
