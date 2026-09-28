# LANE-P6-U35ACC — W4 u35_put word accumulator

STYLE: caveman. base 2eec7385. branch lanes/p6-u35acc.
worktree tmp/wt-p6-u35acc. scratch tmp/p6-u35acc/.

## 0. verdict

- SHIP. gates 7/7: FULL 0 NEW (12784) + hold 0 NEW (3008) +
  fresh EXACT-5 (rows+vectors identical) + unit green BOTH modes
  (exit 0, 0 warnings) + bench n=35 e00 uplift + TSVs/cmp committed
  + this file.
- HEADLINE (e00 enc median vs 2eec7385 baseline, n=35, interleaved):
  text +21.5% (89.45->108.70, bands 81.1-94.1 vs 94.5-114.2
  separated), mixed +9.4% (37.08->40.57, bands overlap, loaded
  box loadavg ~33). Expectation was +10-15%: text beats, mixed
  just under (fewer puts/enc: 132K vs 262K, pm-dominated).
- lanes/lane-4 untouched (all work on lanes/p6-u35acc).

## 1. change (port/src/lzmesh_enc.c, u35_put sites only)

- NEW: lzmesh_u35_acc {u64 acc, nbits, out*} + acc_put + acc_flush
  (after u35_put). Per-lane 64b buffer, 4B word flush at nbits>=32
  pre-put, LSB-first tail drain. pos+=n per put keeps skew guards
  exact. n==0 no-op (sb=0), n==32 bitmap path, n>32 fail-safe
  two-put recursion (unreachable, measured max 32).
- 5 Huffman emit sections converted (emit_inner, u35m_emit, litbuf
  block, 2x g1 4-stream): same loop order/vals, puts swapped,
  flush-all-8 before guard (sites 1-3) or suffix section (4-5).
- UNTOUCHED: u35_put def (kept for site-5 suffix loop, post-flush),
  site-4 inline suffix bit loop (runs on flushed lanes, same pos),
  dec.c, all other enc code.
- +1 unit test: port/tests/unit/test_p6_u35acc.c (6/6 both modes).

## 2. measure-first (probe tmp/p6-u35acc/probe/, not committed)

- puts/enc: e00 text 262552 (n 1-7: 4/5 dominant 93K/92K, +6x32b),
  mixed 132144; e01/e05/e09 26K-115K, n 0..14 + 32 (sb<=14,
  ~100 n=0 no-ops); zeros 0 (RAW path). Confirms 2-3 RMW
  iters/put on e00 + bounds n<=32 behind the 63-bit acc proof.

## 3. battery (first-hand, new binary, bases never re-run)

| tier | cells | rows | NEW vs verify-p5 | verdict |
|---|---|---|---|---|
| full | 12784 | 0 | 0 (cmp-identical) | PASS |
| hold | 3008 | 0 | 0 (cmp-identical) | PASS |
| fresh | 3008 | 5 | 0 (rows+vectors identical) | FAIL=base FAIL |

- bases: tmp/verify-p5/merged-{full,hold,fresh}.

## 4. unit + build

- make clean&&make unit: default exit 0 + LZMESH_SCALAR=1 exit 0,
  0 warnings both, fail=0 all suites (incl new u35acc 6/6).
- new test pins: ref-verbatim differential (2000 PRNG streams),
  n>32 fail-safe, nbits32+32 / 31+32 / meta / empty / tails 0-7,
  8-lane i&7 interleave, pad sentinel, guard-page lanes.

## 5. bench (n=35 = 5x -n 7, interleaved, pinned corpus)

- e00 enc text +21.5 / mixed +9.4 (this lane's target).
- L1/L5/L9 enc +-6 overlapping (load noise; parse-dominated,
  u35 is 26-115K puts there vs 262K e00). dec +-7 overlapping
  (dec.c UNTOUCHED). zeros ties. out-bytes 24/24 keys symdiff 0.
- baseline: git-archive 2eec7385 port/ + pinned corpus
  (md5 mixed 2d678b3f text 348be8c7 zeros fcd6bcb5 = P5 pins).

## 6. evidence on branch (force-added, tmp/ ignored)

- tmp/p6-u35acc/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p6-u35acc/{bench_cmp.txt,cmp.py,run_bench.sh}
- tmp/p6-u35acc/{full,hold,fresh}/{summary.json,findings.jsonl}
- tmp/p6-u35acc/{unit-default.log,unit-scalar.log}
- this file: tmp/byteexact/LANE-P6-U35ACC.md
- NOT committed: basebuild/ (repro), probe/ (counters),
  fresh vectors/ (diff-r IDENTICAL to verify-p5 base),
  bench *.log files.
