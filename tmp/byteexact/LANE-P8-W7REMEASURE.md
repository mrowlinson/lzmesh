# LANE-P8-W7REMEASURE — W7 re-measure (owned memoize+fuse)

STYLE: caveman. base 26339400. branch lanes/p8-w7remeasure. worktree tmp/wt-p8-w7remeasure.

## 0. verdict

- HOLD-UNMEASURED. box never quieted (1-min loadavg 250-1000 all
  session, ncpu=10, gate needs <20): zero valid absolute-timing
  runs. No uplift claim shipped from noisy-box data (LOAD RULE).
- port/ reverted to base (held tree == base tree; no batteries —
  nothing to test that verify-p7 bases didn't already cover).
- W7 code re-verified post-merge (unit x3 green) + mechanism
  confirmed by TWO load-robust methods (% attribution + call-count
  probe). Beds committed for a future quiet-box remeasure.
- Parent call: still SHIP-able later as exact-micro (P3-N2
  precedent) on P7's +90% owned-heavy pairs + this lane's
  deterministic collapse; or re-run timing when box is quiet.

## 1. merge

- merged lanes/p7-w7 (7f6dc2d2) into lanes/p8-w7remeasure at start.
- port/ delta == p7-w7's EXACTLY (diff of diffs empty; base port/
  identical 4d107cc0..26339400, P7 docs-only): 2 files,
  port/src/lzmesh_enc.c +352/-32, port/tests/unit/test_p7w7_memo.c
  +390. unit auto-globs test_*.c, no Makefile change needed.
- timing gate needs bands-separated gain from THIS lane's runs:
  never obtained (sec 5). port/ then reverted to 26339400.

## 2. correctness (W7 tree, post-merge; bases never re-run)

- unit default: exit 0, 0 warnings, p7w7 84/84 (unit-default.log).
- unit scalar (LZMESH_SCALAR=1, scratch copy): exit 0, 0 warnings,
  p7w7 84/84 (unit-scalar.log).
- unit pgo: exit 0, p7w7 84/84; warnings = profile-kind only
  (42x -Wprofile-instr-unprofiled test-file + 2x out-of-date +
  tallies; 0 in enc.c, P5 precedent) (unit-pgo.log).
- ON==OFF ident: ownedheavy/text/mixed/zeros L5 out 29/79704/
  32799/27 both modes (probe-on/off.txt).
- held tree (== base): make clean && make unit green (sec 6).

## 3. % attribution (load-robust; sample(1) 25s, ownedheavy L5 enc)

- harness attr_harness.c (in-process lzmesh_encode loop); base =
  same binary LZMESH_P7W7_FAST=0 (P3-N1 hook; stock call graph).
- base owned-path share: 17323/18944 = 91.5% (u18 12112, u12
  4168, runs 833, gate 210).
- W7 owned-path share: 5899/16018 = 36.8% (u18 3035, u12 340,
  runs 1828, gate 696). owned-share collapses 2.5x in % terms.
- runs % rises (4.4->11.4) = redistribution ONLY: u18 freed
  9067 samples; absolute runs+gate scans drop 5->2/enc (sec 4).
  NO counter-evidence; construction forbids absolute rise
  (miss<=raw, hits~0).
- raw: attr-base.sample (load 805) + attr-new.sample (load 815).

## 4. call-count probe (deterministic; scratch probebuild, 1 enc/L5)

- counters at 6 raw entries + 5 wrappers (hit/miss/derive).
- STOCK text/mixed: raw12=14 raw18=10 rawruns=6 rawgate=8
  ostock=6. matches P7 probe (14-16/10-12/4-6/8/6). ownedheavy:
  6/2/3/2, owned never dispatched (u29 owns it).
- W7 text/mixed: every memo m1 (u12 h8, u18 h4, runs h5,
  gate derive1+miss1, owned h5); raw12=0 raw18=0 (1 memcmp
  miss each) rawruns=1 rawgate=1 ofast=1. ownedheavy: all m1,
  raw 0/0/1/1.
- multiplicity collapse exact: N raw scans -> 1 miss + hits.
  zeros: 0/0 both (early-out). outs identical (sec 2).
- raw: probe-on.txt + probe-off.txt; patch script probe_patch.py
  + probe_main.c committed (probes reproducible, 21 asserts).

## 5. timing attempts (LOAD RULE: need 1-min < 2x ncpu = 20)

- attempt log tmp/p8-w7remeasure/loadlog.txt (10 readings):
  1-min 257-1017, all 13-50x over gate; 4 formal TIMING-ATTEMPTs
  (16:51/16:56/17:00/17:04, 748/982/859/1017) + 6 session reads.
- scheduled bench (never run — box never qualified): text+mixed
  L5 enc headline + full matrix n=35, interleaved base/opt via
  FAST=0 hook (same binary; P7 run_bench.sh shape, corpus pins
  unchanged). next lane: run when 1-min < 20.
- no TSVs: nothing valid to commit; no claim made.

## 6. held-tree check + revert

- port/ reverted: git checkout 26339400 -- port/ (2 files);
  git diff 26339400 -- port/ EMPTY (held == base, proven).
- make clean && make unit on held tree: exit 0 (held-unit.log).
- batteries skipped: held tree == base tree, verify-p7 bases
  (merged-full/hold 0, merged-fresh exact-5) already cover it;
  re-running would test nothing new.

## 7. files

- tmp/byteexact/LANE-P8-W7REMEASURE.md: this file.
- tmp/p8-w7remeasure/: loadlog.txt, unit-default.log,
  unit-scalar.log, unit-pgo.log, held-unit.log, attr_harness.c,
  attr-base/new.sample, probe_patch.py, probe_main.c,
  probe-on/off.txt. ownedheavy.bin regenerable (NOT committed):
  python3 -c "open('ownedheavy.bin','wb').write(b'A'*262143+b'B')".
- NOT committed: scalarbuild/, probebuild/, attr_harness,
  probe_main binaries (scratch).
- port/: IDENTICAL to base (W7 HELD, lives on lanes/p7-w7).

## 8. APPLIED-HINTS

- none (own probe + source reads only).
