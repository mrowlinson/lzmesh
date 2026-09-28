# LANE-P5-HOIST — W1 default-off predicate hoist

STYLE: caveman. numbers-first. base f333e4ac. branch lanes/p5-hoist.

## 0. verdict

- GATE PASS. full 0 rows NEW 0 (12784 cells) + hold 0 rows NEW 0 (3008 cells) + fresh EXACT same 5 rows (setdiff empty) + unit green both modes + 0 warnings + bench uplift.
- uplift (pinned corpus, n=35 interleaved, medians): e09 enc text +21.5% (3.22->3.92, bands 3.14-3.28 vs 3.80-4.04 separated), mixed +30.8% (3.18->4.16, 3.04-3.31 vs 3.92-4.37 separated). L0/L1/L5 enc + dec all neutral (bands overlap; untouched paths). Expectation was L9 +15-30%: HIT both corpora.
- env matrix 27/27 PASS (base==new bytes+exit+stderr, incl armed + empty-string edges).

## 1. change (port/src/lzmesh_enc.c only, +120/-62, gates only, no algorithm touch)

- problem (WINS-BACKLOG W1): per-pos/per-store calls to lzmesh_veb_nostore, lzmesh_veb_tc_skip (+tc), lzmesh_f2_keyed_on, lzmesh_f3_storeg_on, lzmesh_i5_tr x18 sites in direct/span/flood/skipback/catchup-win2. P2 cached the getenv inside each fn, but the CALL tax remains: 5.3M no-op calls/encode text-L9 (27/pos) + i5_tr per store.
- fix: snapshot read-once gate values once per parse into lzmesh_i5_mode (ho_f2/ho_f3/ho_tc/ho_ns/ho_trh, taken in lzmesh_i5_mode_init, the single init point, 1 caller). Hot legs branch on md fields:
  - f2/f3/tc: local int, zero calls (span tc leg `(md->ho_tc & 1)`).
  - nostore/tc_skip: `md->ho_ns ? real() : 0` / `md->ho_tc ? real() : 0`, zero calls when off.
  - i5_tr x18: `if (md->ho_trh)` guard, zero calls when unset. tctr already guarded by tcskip==0, untouched.
  - skipback takes md param (1 caller) for its 2 guards.
- refactor (semantics verbatim): i5_tr + nostore fn-static caches -> file scope + armed accessors (parse logic identical, incl I5_SLOT empty-string arms slot 0, NOSTORE empty -> off). All other gates call the SAME cached fns for the snapshot, so read-once-at-first-call + empty-string edges preserved by construction. Snapshot-vs-later-call values identical (no setenv inside codec; per-gate env vars independent).
- owns ONLY gate/hoist sites. No store verdict, hash, parse, or bit-IO touch.

## 2. battery (oracle tmp/portrepo/oracle_probe, port wt port_cli, tier full e00,e01,e05,e09)

| tier | seeds | cells | rows | base rows | NEW | verdict |
|---|---|---|---|---|---|---|
| full | 17 off 0 | 12784 | 0 | 0 | 0 | PASS |
| hold | 4 off 17 | 3008 | 0 | 0 | 0 | PASS |
| fresh | 4 off 21 | 3008 | 5 | 5 | 0 (setdiff empty) | FAIL (base FAIL too, same 5) |

- setdiff by full finding-row string (sort+diff). Bases never re-run.

## 3. unit + build

- make clean && make unit: exit 0 both modes, all suites fail=0 (FAIL-string hits are fail=0 summary lines + pre-existing xfail), 0 warnings (grep -ci warning = 0 both logs).
- default: tmp/p5-hoist/unit-default.log. LZMESH_SCALAR=1: tmp/p5-hoist/unit-scalar.log.

## 4. env matrix (base vs new, bytes+exit+stderr identical; tmp/p5-hoist/envmatrix.sh + .log)

- 27/27 PASS: clean e09/e01/e05/e00; F2=1, F3=1, TC=1/2/4/6/7, TC empty, NOSTORE list, NOSTORE empty, SLOT=5/0/empty, TCTRACE+TC6, 2 combos.
- armed legs proven live (not vacuous): TC=6 + F2=1 change bytes vs clean; SLOT empty -> 66KB identical I5SLOT traces; SLOT=0 -> 4.1MB identical; TCTRACE fires identically.

## 5. bench (pinned corpus, drift-check OK x3, 5x-n7 interleaved = n35/cell)

- e09 enc: text +21.5% (3.22->3.92), mixed +30.8% (3.18->4.16), separated bands.
- rest neutral: L0/L1/L5 enc -1.9..+1.7% overlapping; dec -3.7..+1.6% overlapping (untouched); zeros timer-noise (ties).
- TSVs: tmp/p5-hoist/bench/{bbase,bnew}/run{1..5}.tsv (168 rows each). cmp: tmp/p5-hoist/bench_cmp.txt (cmp.py verbatim from p4-merge).

## 6. files

- port/src/lzmesh_enc.c (only src change).
- tmp/p5-hoist/{bench_cmp.txt,cmp.py,run_bench.sh,envmatrix.sh,envmatrix.log,unit-default.log,unit-scalar.log,bench/bbase/run{1..5}.tsv,bench/bnew/run{1..5}.tsv,full/{findings.jsonl,summary.json},hold/...,fresh/...}.
- scratch (uncommitted): port/tmp/p5-hoist/{basebuild,in-*.bin}.
