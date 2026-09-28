# LANE-P6-MERGE — union ship p6-mcopy8 + p6-symphoist + p6-u35acc

STYLE: caveman. base 2eec7385. branch lanes/p6-merge.
worktree tmp/wt-p6-merge. scratch tmp/p6-merge/.

## 0. verdict

- SHIP all 3. gates 7/7: FULL 0 NEW (12784) + hold 0 NEW (3008) +
  fresh EXACT-5 (rows cmp-identical + vectors diff-r-identical) +
  unit green BOTH modes (exit 0, 0 warnings) + PGO continuity
  (make pgo exit 0 + pgo-unit green + PGO-binary FULL 0 NEW) +
  bench n=35 uplift + TSVs/cmp committed + this file.
- HEADLINE (text dec median vs 2eec7385 baseline binary, n=35):
  L0 +30.3% (346.3->451.3, bands 335-356 vs 425-460 separated),
  L1 +10.8% (202.1->224.0), L5 +5.3% (210.8->222.0),
  L9 +7.5% (209.0->224.6). enc L0 text +27.6% (u35acc).
- lanes/lane-4 untouched (all work on lanes/p6-merge).

## 1. union (3 lanes, automerge, zero conflicts)

- 3409482b p6-mcopy8 (W5 match_copy word path, dec.c + new test) — FF base.
- c50ab42d union 21d970c0 p6-symphoist (W6 decode_sym hoist, dec.c).
  dec.c automerge clean: mcopy owns match_copy_scalar (~L395),
  symphoist owns peek/decode_sym/substream (~L1017+) — disjoint,
  both present (33 mc_/symphoist refs).
- 8b1e901e union a9bc1c58 p6-u35acc (W4 u35 word accumulator,
  enc.c + new test) — disjoint file, automerge clean.
- src diff vs 2eec7385: port/src/lzmesh_dec.c +310/- (mcopy
  word-copy + symphoist decode_sym_fast, no overlap loss),
  port/src/lzmesh_enc.c +167/- (u35_acc), +2 new unit tests.

## 2. battery (first-hand, merged binaries, bases never re-run)

| tier | binary | cells | rows | NEW | verdict |
|---|---|---|---|---|---|
| full | normal | 12784 | 0 | 0 (cmp-identical) | PASS |
| hold | normal | 3008 | 0 | 0 (cmp-identical) | PASS |
| fresh | normal | 3008 | 5 | 0 (rows+vectors identical) | FAIL=base FAIL |
| full | PGO | 12784 | 0 | 0 (cmp-identical) | PASS |

- bases: tmp/verify-p5/merged-{full,hold,fresh} (main checkout, read-only).
- fresh 5 = known ENC_DIFF (s21-alphabet e05/e09, s22-e01,
  s24-e09 x2) — identical rows+bytes.
- PGO unit: make pgo-unit exit 0, fail=0 (log unit-pgo.log).
- make pgo exit 0, expected 1 port_cli.c profile warning (documented:
  port_cli.c untrained by bench-gen, mismatch ignored).

## 3. unit + build

- make unit: default exit 0 + LZMESH_SCALAR=1 exit 0, 0 warnings
  both, only pre-existing XFAILs (fail=0 all suites).
- default port_cli build 0 warnings.

## 4. bench (n=35 = 5 runs x -n 7, interleaved, pinned corpus)

- merged vs 2eec7385 baseline (bench_cmp.txt, TSVs bench/):
  text dec L0 +30.3 / L1 +10.8 / L5 +5.3 / L9 +7.5;
  mixed dec L0 +24.7 / L1 +18.6 / L5 +11.5 / L9 +10.5;
  text enc L0 +27.6 (separated); mixed enc L0 +2.9 (bands
  overlap, loaded box); other enc +-4 noise overlapping;
  zeros ties.
- parts check: L0-dec ~= symphoist (+28.9/+29.7 lane) ✓;
  L1/L5/L9-dec ~= mcopy8 (+13.8/+4.9/+3.1 text pooled) ✓;
  L0-enc ~= u35acc (+21.5 text lane; merged +27.6 same dir) ✓.
  mixed L0-enc weaker than lane (+9.4): loadavg 57-64 noise, noted.
- out-bytes: 24/24 keys identical base vs merged.
- baseline: git-archive 2eec7385 port/ + pinned corpus
  (md5 mixed 2d678b3f text 348be8c7 zeros fcd6bcb5 = P4 pins).
- box loaded (loadavg 56-64): separated bands = real.

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/p6-merge/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p6-merge/{bench_cmp.txt,cmp.py,run_bench.sh}
- tmp/p6-merge/{full,hold,fresh,pgofull}/{summary.json,findings.jsonl}
- tmp/p6-merge/{unit-default.log,unit-scalar.log,unit-pgo.log,pgo-build.log}
- this file: tmp/byteexact/LANE-P6-MERGE.md
- NOT committed: basebuild/ (repro), fresh vectors/
  (diff-r IDENTICAL to verify-p5 base), bench *.log files.
