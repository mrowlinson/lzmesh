# LANE-P4-MERGE — union p4-n3 (ship) + matchfinder/research (docs-only)

STYLE: caveman. base dd4517a1. branch lanes/p4-merge. worktree tmp/wt-p4-merge.

## 0. verdict

- PASS 7/7. union byte-exact: FULL 0 NEW, hold 0 NEW, fresh EXACT-5
  (rows+vectors byte-identical to verify-p3 base), unit green BOTH modes.
- uplift (n=35/cell median, merged vs dd4517a1 baseline binary,
  interleaved runs): enc text L1 +24.2 / L5 +21.7 / L9 +6.1,
  mixed L1 +16.7 / L5 +12.6 / L9 +2.8; controls ~0: L0 -0.1/+4.6,
  zeros-enc 0.0 all levels, dec +-2.6 noise (dec.c UNTOUCHED).
- HEADLINE (e05 enc median): text +21.7%, mixed +12.6%.
- lanes/lane-4 untouched (all work on lanes/p4-merge in tmp/wt-p4-merge).

## 1. shipped lanes (first-hand)

- lanes/p4-n3 @ d744c5e7: SHIP. scalar u19 fail-fast gate + owned
  scan restructure (no NEON). port: enc.c (gate+4 call sites, +62/-15)
  + test_p4n3_gate.c verbatim (md5 match on enc.c diff, cmp on files).
- lanes/p4-matchfinder @ b3ee34fc: BED-ONLY, self-reports NO SHIP
  (n=35 no uplift, honest negative). DOCS ONLY: LANE file merged,
  its 316-line enc.c prototype NOT merged. port/ delta from it = 0.
- lanes/p4-research @ 633ffc9c: DOCS ONLY (WINS-BACKLOG.md, no port
  delta at all). merged verbatim.
- lanes/p4-qmreact: NO P4 WORK. tip aebb6be5 predates base (dd4517a1
  not ancestor); zero commits on top. nothing to merge.

## 2. union (port/ = n3 exactly, +328/-15 vs base)

- port/src/lzmesh_enc.c: from n3 byte-identical (cmp vs wt-p4-n3).
- port/tests/unit/test_p4n3_gate.c: from n3 byte-identical.
- tmp/byteexact/LANE-P4-N3.md + tmp/p4-n3/ (bench TSVs, stats,
  summaries, unit logs): from n3 verbatim.
- tmp/byteexact/LANE-P4-MATCHFINDER.md: docs-only, code excluded.
- tmp/p4-research/WINS-BACKLOG.md: docs-only.
- verified: staged port/ file list = {enc.c, test_p4n3_gate.c} only;
  enc.c diff md5 == n3 enc.c diff md5 (fc19a5dd...).

## 3. gates (ALL GREEN, rerun first-hand on merged tree)

- unit default: exit 0, 0 warnings, 0 FAIL, gate 9/9, pm-diff mm=0.
- unit LZMESH_SCALAR=1: exit 0, 0 warnings, 0 FAIL, gate 9/9.
- full 17/0: 12784 cells 0 fail PASS (1238s). findings 0B = base.
- hold 4/17: 3008 cells 0 fail PASS (197s). findings 0B = base.
- fresh 4/21: 3008 cells 5 ENC_DIFF (383s). rows byte-identical
  (cmp) + vectors/ diff -r -q IDENTICAL vs verify-p3 base.
- bench out-bytes: base-vs-new (corpus,level,op,inb,outb) key sets
  equal: 24/24 keys x70 samples, 0 diffs.
- build: 0 warnings, merged + baseline binaries.

## 4. bench detail (n=35 = 5 runs x -n 7, interleaved base/opt)

- pinned: tmp/p4-merge/bench/{bbase,bnew}/run{1..5}.tsv (168 rows each).
- cmp: tmp/p4-merge/bench_cmp.txt (n3 cmp.py verbatim, median+p10-p90).
- baseline: git-archive dd4517a1 port/ + pinned corpus copy, ship flags.
- corpus md5: mixed 2d678b3f, text 348be8c7, zeros fcd6bcb5.
- uplift holds vs n3's own numbers (n3 box: text L1 +35/L5 +17/L9 +11,
  mixed L1 +43/L5 +19/L9 +23; this box quieter abs, same direction 6/6
  scan cells + ~0 controls = real).

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/p4-merge/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p4-merge/bench_cmp.txt, cmp.py, run_bench.sh
- tmp/p4-merge/{full,hold,fresh}/{summary.json,findings.jsonl}
- tmp/p4-merge/unit-{default,scalar}.log
- tmp/p4-n3/ + tmp/p4-research/WINS-BACKLOG.md (lane data verbatim)
- this file: tmp/byteexact/LANE-P4-MERGE.md
- NOT committed: basebuild/, fresh vectors/ (IDENTICAL to verify-p3
  base), bench run .log files (empty stderr), build artifacts.

## 6. provenance

- date: 2026-09-28. cleanroom: union-only, no new codec logic.
- parent return: branch lanes/p4-merge, uplift = enc-L1/L5/L9 scan
  cells, headline e05 enc text +21.7% / mixed +12.6%.
