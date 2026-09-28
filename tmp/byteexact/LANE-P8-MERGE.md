# LANE-P8-MERGE — union ship p8-t2 + benchharden tooling + docs-only memo/w7remeasure

STYLE: caveman. base 26339400. branch lanes/p8-merge.
worktree tmp/wt-p8-merge. scratch tmp/p8-merge/.

## 0. verdict

- SHIP p8-t2 memset-class exact-micro + p8-benchharden gated-bench
  tooling. gates: FULL 0 NEW (12784) + hold 0 NEW (3008) + fresh
  EXACT-5 (rows+vectors identical) + PGO-binary FULL 0 NEW +
  unit x3 green + gated-selftest 7/7 + bench LOAD-RULE refusal
  (box too loud, no merge timing claimed) + TSVs/logs/cmp +
  this file.
- HEADLINE uplift: NO merge-level absolute timing (load1 46-68
  at attempts, gate needs <20; run_gated.sh exit 3 x2). uplift
  carried from lane-level load-robust proof (p8-t2, taken as
  filed + diff re-verified first-hand): e01-s22 init self 9.1%
  (5-run med, 8.6-9.7) -> _platform_memset 1.5% (1.4-1.5);
  freed 7.6pts ~= +8.2% implied on enc-e01 cell. merge adds
  zero new codec bytes beyond t2 (md5 match).
- lanes/lane-4 untouched (all work on lanes/p8-merge).

## 1. shipped lanes (first-hand)

- lanes/p8-t2 @ 46d6fdd6: SHIP (measured-gain). 5 fill loops ->
  memset 0xFF, EXACT bytes/bounds. port/src/lzmesh_enc.c +15/-17
  merged verbatim (md5 6ef649e74c350133c5b2356a0d8195ba match).
  tmp/p8-t2/ + LANE-P8-T2.md verbatim.
- lanes/p8-benchharden @ a2daf839: SHIP tooling (no codec delta).
  run_gated.sh + cmp.py + GATED-PROTOCOL.md + selftest + demo +
  Makefile (new targets only, no flag change) + README/PERF
  pointers. merged verbatim (7/7 files diff-clean). selftest
  re-run on merged tree: 7/7 green.
- lanes/p8-memo @ b0f40cf5: BED-ONLY (T1 re-profile + Huffman
  survey, self-reports docs-only code HELD). DOCS ONLY:
  tmp/p8-memo/ merged. port/ delta from it = 0 (verified at
  lane: diff stat empty).
- lanes/p8-w7remeasure @ 869ec8bb: HOLD-UNMEASURED (W7 code
  reverted, port/ == base at lane). DOCS ONLY: tmp/p8-w7remeasure/
  + LANE-P8-W7REMEASURE.md merged. port/ delta from it = 0.
- p7-w7 code NOT merged (parent HELD + w7remeasure HOLD verdict).
  p7 docs already in base (5a05b321).
- merged port/ delta total: enc.c (+15/-17, t2) + bench tooling
  + Makefile/PERF/README (benchharden). port/src otherwise 0.

## 2. battery (first-hand, merged binaries, bases never re-run)

| tier | binary | cells | rows | NEW vs verify-p7 | verdict |
|---|---|---|---|---|---|
| full | normal | 12784 | 0 | 0 (summary+findings MATCH) | PASS |
| hold | normal | 3008 | 0 | 0 (summary+findings MATCH) | PASS |
| fresh | normal | 3008 | 5 | 0 (rows+vectors identical) | FAIL=base FAIL |
| full | PGO | 12784 | 0 | 0 (summary+findings MATCH) | PASS |

- bases: tmp/verify-p7/merged-{full,hold,fresh} (main checkout,
  read-only). oracle: tmp/portrepo/oracle_probe (same).
- invocations: battery.py --tier full --selectors e00,e01,e05,e09
  --seeds 17/4/4 --seed-offset 0/17/21.
- fresh 5 = known ENC_DIFF (s21-alphabet e05/e09, s22-e01,
  s24-e09 x2) — identical rows+bytes (diff -r vectors clean).
- unit: default exit 0 (1058 PASS, fail=0, 0 warnings, 1204
  lines); scalar exit 0 (1058/0); pgo-unit exit 0, fail=0,
  warnings = profile-kind only (0 in enc.c/dec.c).
- make pgo exit 0; 1 -Wprofile-instr-out-of-date on port_cli.c
  (documented P5 precedent; enc.c clean).

## 3. bench (LOAD RULE: 1-min loadavg < 2x ncpu = 20)

- attempt1 19:10: run_gated.sh --ab REFUSED exit 3, load1 68.21.
- attempt2 19:13 (after 3-min wait): REFUSED exit 3, load1 45.97.
- session load1 range 38-113, never <20 (LOADLOG.md). NO quiet
  window => NO merge-level timing runs, NO TSVs, NO absolute
  claim. refusal logs committed as evidence.
- uplift basis = lane-level proof only (t2 attribution, sec 0).
  no forced/override runs (schema-smoke only per protocol,
  never quoted).

## 4. evidence on branch (force-added, tmp/ ignored)

- tmp/p8-merge/{full,hold,fresh,pgofull}/{summary.json,findings.jsonl}
- tmp/p8-merge/{unit-default.log,unit-scalar.log,unit-pgo.log,pgo-build.log}
- tmp/p8-merge/{LOADLOG.md,bench-attempt1.log,bench-attempt2.log}
- tmp/p8-t2/ + tmp/p8-memo/ + tmp/p8-w7remeasure/ (lane evidence)
- tmp/byteexact/LANE-P8-T2.md + LANE-P8-W7REMEASURE.md + this file
- NOT committed: basebuild/ (repro), vectors/ (fresh IDENT to
  base; others empty), bench-ab/ partials, *-run.log files.

## 5. provenance

- date: 2026-09-28. cleanroom: union-only, no new codec logic.
- parent return: branch lanes/p8-merge, uplift = lane-carried
  ~+8% implied enc-e01 cell (attribution), merge timing NONE.
