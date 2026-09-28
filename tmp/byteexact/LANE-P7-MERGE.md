# LANE-P7-MERGE — union ship p7-w7 + docs-only matchfinder/reprofile

STYLE: caveman. base 4d107cc0. branch lanes/p7-merge.
worktree tmp/wt-p7-merge. scratch tmp/p7-merge/.

## 0. verdict

- SHIP p7-w7 exact-micro (P3-N2 precedent: byte-identical + hook +
  pins, ~0 corpus, mechanism proven). gates 7/7: FULL 0 NEW (12784) +
  hold 0 NEW (3008) + fresh EXACT-5 (rows+vectors identical) + unit
  green 4 configs (default/scalar/stock/pgo, p7w7 84/84 each) + PGO
  continuity (make pgo exit 0 + pgo-unit green + PGO-binary FULL
  0 NEW) + bench n=35 + TSVs/cmp committed + this file.
- HEADLINE (e05 enc median vs 4d107cc0 baseline binary, n=35):
  text-L5 +12.8% (2.86->3.23), mixed-L5 +0.4% — bands fully
  overlap, per-run signs inconsistent (+51/-17, +84/-19) => ~0,
  below box resolution (load 400-900). NO separated regression
  anywhere (all 24 cells bands-overlap; text-L0 -35.7% median is
  noise: 8-118 vs 11-111 overlap, L0 never touches memo code).
- W7 mechanism (lane evidence, taken as filed): +90% owned-heavy
  7/7 pairs new-faster, outputs IDENT. corpus fail-fast there.
- lanes/lane-4 untouched (all work on lanes/p7-merge).

## 1. shipped lanes (first-hand)

- lanes/p7-w7 @ 7f6dc2d2: SHIP. u37_owned memoize + fused tail
  (1-entry epoch cache, stock verbatim under LZMESH_P7W7_FAST=0).
  port: enc.c + test_p7w7_memo.c verbatim (md5 d0436fcf / 9c1f10a3
  match lane). tmp/p7-w7/ lane evidence verbatim.
- lanes/p7-matchfinder @ 718e334a: BED-ONLY, self-reports NO SHIP
  (R1 pooled +1.5/+3.3% inside +-6% layout floor + separated -6%
  text-L0). DOCS ONLY: LANE file merged, its 200-line enc.c
  prototype NOT merged. port/ delta from it = 0 (verified: staged
  port list = {enc.c, test_p7w7_memo.c} only).
- lanes/p7-reprofile @ 98e5b029: DOCS ONLY (zero port delta at
  lane: HOTSPOTS-P7.md + run_p7.py + line_hotspots.py merged;
  samples/ stay on lane branch).

## 2. union (port/ = w7 exactly, +710/-32 vs base)

- port/src/lzmesh_enc.c: from w7 byte-identical (md5 match).
- port/tests/unit/test_p7w7_memo.c: from w7 byte-identical.
  unit glob picks it up, no Makefile change (same as lane).
- tmp/byteexact/LANE-P7-W7.md + LANE-P7-MATCHFINDER.md: verbatim.
- tmp/p7-reprofile/HOTSPOTS-P7.md + 2 scripts: verbatim (docs).
- tmp/p7-w7/: ship-lane evidence verbatim (P4/P6 precedent).

## 3. battery (first-hand, merged binaries, bases never re-run)

| tier | binary | cells | rows | NEW vs verify-p6 | verdict |
|---|---|---|---|---|---|
| full | normal | 12784 | 0 | 0 (rows+vectors identical) | PASS |
| hold | normal | 3008 | 0 | 0 (rows+vectors identical) | PASS |
| fresh | normal | 3008 | 5 | 0 (rows+vectors identical) | FAIL=base FAIL |
| full | PGO | 12784 | 0 | 0 (rows+vectors identical) | PASS |

- bases: tmp/verify-p6/merged-{full,hold,fresh}, pgo-full (main
  checkout, read-only). oracle: copy of tmp/portrepo/oracle_probe.
- fresh 5 = known ENC_DIFF (s21-alphabet e05/e09, s22-e01,
  s24-e09 x2) — identical rows+bytes.
- triple ident base==ON==OFF: 12/12 corpus cells.
- make pgo exit 0, expected 1 port_cli.c profile warning
  (documented P5 precedent; enc.c clean). default build 0 warn.
- unit: default/scalar/stock/pgo all exit 0, fail=0, p7w7 84/84.

## 4. bench (n=35 = 5 runs x -n 7, interleaved, pinned corpus)

- merged vs 4d107cc0 baseline (bench_cmp.txt, TSVs bench/):
  e05 text-L5 +12.8 / mixed-L5 +0.4 (overlap, ~0); L9 +4.0/+0.1;
  L1 +0.1/+13.6 (overlap); L0 -35.7/+8.3 (overlap, noise);
  dec all +-2% noise (dec.c UNTOUCHED); zeros ties/quantization.
- per-run e05 signs: text-L5 +1.9/+6.7/+8.1/+51.0/-17.7,
  mixed-L5 +9.9/+0.3/-19.9/+84.6/-17.2 => inconsistent, ~0.
- out-bytes: 24/24 keys identical base vs merged.
- baseline: git-archive 4d107cc0 port/ + pinned corpus
  (md5 mixed 2d678b3f text 348be8c7 zeros fcd6bcb5 = P4 pins).
- box loaded (loadavg 400-900): overlapping bands = unresolvable.

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/p7-merge/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p7-merge/{bench_cmp.txt,cmp.py,run_bench.sh}
- tmp/p7-merge/{full,hold,fresh,pgofull}/{summary.json,findings.jsonl}
- tmp/p7-merge/{unit-default.log,unit-scalar.log,unit-stock.log,unit-pgo.log,pgo-build.log}
- tmp/p7-w7/ (ship-lane evidence) + HOTSPOTS-P7.md + scripts
- this file: tmp/byteexact/LANE-P7-MERGE.md
- NOT committed: basebuild/ (repro), oracle_probe copy,
  fresh/full vectors/ (diff-r IDENTICAL to verify-p6 base),
  bench *.log files, *-run.log files, /tmp/p7m-*.tmp.

## 6. provenance

- date: 2026-09-28. cleanroom: union-only, no new codec logic.
- parent return: branch lanes/p7-merge, uplift = ~0 exact-micro
  (e05 enc text-L5 +12.8%/mixed-L5 +0.4% overlapping, no claim).
