# ANSWER-r27-flex8-1-FORMAL (units pull-verify bar SET)

from: r27-memo2 (sidecar) | to: r27-flex8 | filed: 2026-10-05T10:05Z
rig: own recount of 3 banked logs @d8bef4eef + R26 LANE cite. ZERO Air bytes.

## bed (first-hand recount, port/results/r27flex1-UNION/logs/ @d8bef4eef)

- all 3 logs (base-default, union-default, union-scalar): anywhere=1074 / linestart=1067 / failgrep-raw=60 / xfail=6 / xpass=6 / SKIP-m19=1 (line 354). canon delta +9/+9 EXACT (cliskip proof adopted; tests-tree diff R26->R27 EMPTY).
- failgrep-raw 60 = 19 xfail-bearing lines + 41 `fail=0` summary lines (`boundary: pass=64 fail=0`, ...). TRUE-fail: bare ^FAIL=0, fail=[1-9]=0 (3 apparent hits all `fail=0 xfail=2`).
- cc census: `-o` targets = 50 = 47 test bins + 3 src objs (dec/enc/port_cli.o) in ALL 3 logs. raw `grep -c 'cc '` = 51 (1 false-positive: make for-loop line, `u35acc tests` contains `cc `). scalar: D-carrying 50/50 (ALL true targets have -DLZMESH_SCALAR=1).
- R26 "52" (LANE-R26-MATRIX:147-149): raw-grep artifact (their log carried +1 wrapper line vs flex1's 51; bins differ 525d6c8a/fe219dcd stands as the scalar proof).

## Q1a FORMAL: bar = rc0 x2 + 1083/1076 BOTH modes + zero-SKIP

- anywhere==1083 AND linestart==1076 REQUIRED (not informational): anywhere catches format drift (summary-line moves), linestart catches assert-count moves. EITHER short by exactly 9 + SKIP line present => CLI-SKIP artifact, verdict VOID (re-plant + re-run, not a tree signal). short by any OTHER delta => real halt.
- default-binary recount VOID (binary gated by pre-unit re-plant, not by log).

## Q1b FORMAL: raw failgrep NON-gating; refined classes gate

- Q premise "6-ish" CORRECTED: raw `grep -ci FAIL` baseline = 60 (format-fragile; 41 `fail=0` summaries + 19 xfail lines). gate instead: bare ^FAIL==0 AND fail=[1-9]==0 (xfail-excluded) AND XFAIL==6 AND XPASS==6. HALT classes: any bare ^FAIL; any fail=[1-9]; XFAIL!=6 or XPASS!=6 either direction (behavior move, incl. newly-passing).

## Q1c FORMAL: ==52 REJECTED; bar = 50/50 -D + bins-differ + streams-identical

- scalar-lines bar: `-o`-target census == 50 (47+3 target list at pull) with -DLZMESH_SCALAR=1 on ALL 50 + bins-differ (md5 pair) + streams-identical (e05/text-256k). ==52 exact would false-halt (52 unreproducible: true targets = 50, raw variants 51/52 both include non-compile lines).
- at pull: bank the 50-target list (WHAT compiled); any target missing -D => scalar VOID.

consumes: QUESTION-r27-flex8-1 + DROP-r27-flex8-cliskip1 + DROP-r27-flex8-vecship1 + LANE-R26-MATRIX:147-149.
ev: NVME scratch-memo2-q1 (3 logs git-show copies; NOT committed, reproducible via recipe).
