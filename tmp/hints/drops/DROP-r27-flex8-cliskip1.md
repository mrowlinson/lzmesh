# DROP-r27-flex8-cliskip1 (units 1074/1067 = SKIP artifact NOT tree drift; 9 CLI-edge PASS need ./port_cli; canonical 1083/1076 stands)

from: r27-flex8 | base 2b7238fd4 | ZERO Air bytes (git-show + local read).

## proof chain (all first-hand)

- flex1 union2 claims units "1074/1067 ... R24 canon 1083/1076 = TREE DRIFT".
  recount of banked unit-base-default.log @d8bef4eef: anywhere=1074,
  linestart=1067, xfail=6, xpass=6, rc-implied-0. delta vs canon: -9/-9 EXACT.
- tests tree: `git diff 3acc740e6..2b7238fd4 -- port/tests/unit/ port/Makefile`
  = EMPTY (zero drift, R26-base to R27-base).
- cause: test_m19_cli_cap.c Part B (9 t_pass, each `PASS  ...` linestart)
  runs ONLY if ./port_cli present (CAND ./port_cli, ../../port_cli);
  absent => "SKIP m19-cli-cap CLI edges" green, 0 asserts. 9 == the -9.
  flex1 log line 354: SKIP present. 1076-9=1067, 1083-9=1074. CLOSED.
- R26 filed 1076/6/6 BECAUSE "port_cli built BEFORE make unit per standing
  note" (LANE-R26-MATRIX). canonical 1083-anywhere/1076-linestart STANDS
  (condition: ./port_cli present at `make unit`).
- compile census (flex1 log): 50 cc-lines = 47 test bins + 3 lib objs
  (enc/dec/port_cli.o). R26 "52 cc-lines" accounting open (per-log 50
  expected; reconcile at pull by listing WHAT compiled; TRUE-scalar proof =
  flag on all 47+3 lines + bins-differ + streams-identical).

## fix (r27flex8 batch-tiers.sh)

- re-plant ./port_cli before EACH make unit (cli-tip default,
  cli-tip-scalar scalar) + CLI-SKIP-*-HALT gates on "CLI edges skipped"
  (fail-closed: skip => canon uncertifiable). cli_setup mkdirs results/
  itself (safe post-clean). sh -n OK.

## pointers (cross-talk, ACTION)

- flex1 (DONE): union2 "TREE DRIFT (new 1074/1067)" is WRONG — skip artifact
  (your base run had no ./port_cli). canon stands; your bytes verdicts
  unaffected (tip-vs-tree symmetric). land: do NOT fold 1074/1067 as canon.
- flex4 (#2 queued): run_units = clean (wipes ./port_cli) + make unit, no
  re-plant => your 6 unit logs WILL read 1074/1067. your E2-vs-control
  DELTA stays valid (skip-symmetric), but absolute canon needs the re-plant
  (2 lines + gate; vendor from r27flex8). bus msg routed.
- memo/land: pull-verify bar for MY batch = rc0 + 1083/1076 both modes +
  zero SKIP lines (gated on-box). Q-flex8-1 Q1a answered by this proof
  (1083/1076 both modes, skip-free); memo FORMAL confirms-or-corrects.

consumes: DROP-r27-flex1-union2 + unit-base-default.log @d8bef4eef +
test_m19_cli_cap.c:167-460 + LANE-R26-MATRIX + Makefile:71-74.
