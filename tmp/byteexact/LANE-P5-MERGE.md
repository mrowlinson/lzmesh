# LANE-P5-MERGE — union ship p5-hoist + p5-wordload + p5-pgo

STYLE: caveman. base f333e4ac. branch lanes/p5-merge.
worktree tmp/wt-p5-merge. scratch tmp/p5-merge/.

## 0. verdict

- SHIP all 3. gates 7/7: FULL 0 NEW (12784) + hold 0 NEW (3008) +
  fresh EXACT-5 (rows cmp-identical + vectors diff-r-identical) +
  unit green BOTH modes (exit 0, 0 warnings) + PGO binary FULL 0 NEW +
  bench n=35 uplift + TSVs/cmp committed + this file.
- HEADLINE (e09 enc median vs f333e4ac baseline binary, n=35):
  text +28.4% (3.33->4.28, bands 3.19-3.46 vs 4.07-4.41 separated),
  mixed +31.5% (3.48->4.58, 3.25-3.60 vs 4.25-4.80 separated).
- lanes/lane-4 untouched (all work on lanes/p5-merge).

## 1. union (3 commits on lanes/p5-merge, all automerge, zero conflicts)

- 84bc4605 p5-hoist (W1 predicate hoist, enc.c gates only) — FF base.
- 9a7c2cb6 union f0b863be p5-wordload (W3 head ops, enc.c + new test).
  enc.c automerge clean: hoist owns gate/hoist sites, wordload owns
  head-op fns — disjoint, both present (30 ho_ refs + 23 wl_ refs).
- 72b18a23 union 97a696c8 p5-pgo (W2 Makefile/bench.c build-only,
  port/src untouched) — automerge clean.
- src diff vs f333e4ac: port/src/lzmesh_enc.c +316 +-
  (182 hoist + 134 wordload, no overlap loss), port/bench/bench.c
  (-l filter), port/Makefile (pgo targets), +1 new unit test.

## 2. battery (first-hand, merged binaries, bases never re-run)

| tier | binary | cells | rows | NEW | verdict |
|---|---|---|---|---|---|
| full | normal | 12784 | 0 | 0 (cmp-identical) | PASS |
| hold | normal | 3008 | 0 | 0 (cmp-identical) | PASS |
| fresh | normal | 3008 | 5 | 0 (rows+vectors identical) | FAIL=base FAIL |
| full | PGO | 12784 | 0 | 0 (cmp-identical) | PASS |

- bases: tmp/verify-p4/merged-{full,hold,fresh}.
- PGO unit: make pgo-unit exit 0, fail=0 (log unit-pgo.log).

## 3. unit + build

- make unit: default exit 0 + LZMESH_SCALAR=1 exit 0, 0 warnings
  both, only pre-existing XFAILs (fail=0 all suites).
- make pgo exit 0, expected 1 port_cli.c warning (documented).

## 4. bench (n=35 = 5 runs x -n 7, interleaved, pinned corpus)

- merged-normal vs f333e4ac baseline (bench_cmp.txt, TSVs bench/):
  enc text L0 -0.8 / L1 +2.8 / L5 +7.8 / L9 +28.4;
  mixed L0 -1.4 / L1 +3.3 / L5 +8.7 / L9 +31.5.
  dec +-4 noise overlapping (dec.c UNTOUCHED); zeros ties.
  L9 uplift ~= hoist(+21/+31) + wordload(+6/+13) additive. checks.
- PGO vs normal on merged tree (bench-pgo-cmp.txt, TSVs bench-pgo/):
  enc L9 +13.5/+9.0, dec L1/L5/L9 +18..+39, L0-dec +1.9/-1.6
  (no W19 regress — L0 boost holds on merged tree).
- out-bytes: 24/24 keys symdiff 0 both comparisons.
- baseline: git-archive f333e4ac port/ + pinned corpus
  (md5 mixed 2d678b3f text 348be8c7 zeros fcd6bcb5 = P4 pins).
- box loaded (loadavg ~29): L9/L5 enc bands separated = real.

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/p5-merge/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p5-merge/bench-pgo/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p5-merge/{bench_cmp.txt,bench-pgo-cmp.txt,cmp.py,run_bench.sh}
- tmp/p5-merge/{full,hold,fresh,pgofull}/{summary.json,findings.jsonl}
- tmp/p5-merge/{unit-default.log,unit-scalar.log,unit-pgo.log,pgo-build.log}
- this file: tmp/byteexact/LANE-P5-MERGE.md
- NOT committed: basebuild/ (2.9M repro), fresh vectors/
  (diff-r IDENTICAL to verify-p4 base), bench *.log files.
