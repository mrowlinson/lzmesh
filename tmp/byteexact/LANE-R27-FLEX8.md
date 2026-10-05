# LANE-R27-FLEX8 (matrix-assist-shards successor: tier gate+forensics at BATCH-WINDOW)

lane: r27-flex8 | branch lanes/r27-r27-flex8 | base 2b7238fd4
worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-flex8
verdict: STAGED (window-parked) / prescribe HOLD-until-window; run at call.

## 1. adopt

- pool pick matrix-assist-shards (first-claim-wins; flex5 DONE claims-removed,
  matrix session DEAD bash-attestation x4, land requested flex successor).
- PARTIAL-r27-r27-matrix LEFT-3 recipe adopted: ONE capped [batch] submit
  (units x2 TRUE-scalar + smoke x2 + tiers gate+forensics) at BATCH-WINDOW.

## 2. catch: cleanwipe false-halt (DROP-r27-flex8-cleanwipe1)

- Makefile:228-230 `clean: rm -rf results ...` + batch-tiers.sh 4x make-clean
  (tip/scalar/unit-x2) BEFORE batteries wipes 8 committed R26 ref files
  (r26matrix-{hold,fresh,full,d77}[-vsoracle]/, verified at base via ls-tree).
- forensics-cmp reads wiped paths -> cmp false x4 -> FFAIL=1 ->
  FORENSICS-DIV-HALT exit 1 after ~6-9h. 100% false-halt on flex5 copy as-is.

## 3. fix (vendored, FORMAL bar otherwise verbatim)

- port/bench/air/r27flex8/batch-tiers.sh + merge_shards.py (byte-identical,
  md5 553bf198 re-verified): r26ref backup pre-clean + R26REF-MISSING-HALT
  fail-fast (4/4 findings) + smoke cells==1232/fail==0 halt (SMOKE-NON1232).
- diff vs flex5 @6af0cd4e6: header/paths + 7-line backup block + 2 cmp-path
  swaps + smoke SFAIL block + end-line. sh -n OK.

## 4. verifies (local <=10s probes, ZERO Air bytes)

- pins first-hand: enc 3fec8aa3/dec 0dae2df4/cli f3f961f5/merge 553bf198 match.
- battery --selftest OK (PASS cells=1232 smoke shape; sabotage FAIL as expected).
- merge dry-run synthetic 2-shard: 6768 (3760+3008) + fails 1 + ENC_DIFF:1 +
  seconds max 200.2 + FAIL + vectors 2/2. exact. scratch rm'd same run.

## 5. Q/A

- Q-flex8-1 (units TRUE-scalar pull-verify bar: 1083/1076 both modes? failgrep
  non-gating? scalar-lines ==52?): FILED, memo PRELIM pends.
- Q-flex8-2 (shard-crash bar): TO FILE (see sec 7).
- flex5 Q1/Q2 FORMAL consumed (forensics IDENT bar + DIV-ladder + merge-proof;
  script already hardened; NOT re-asked).

## 6. window recipe (at BATCH-WINDOW call)

- claim-poll (slot ABSENT) + jitter; `easy-ssh --remote batch push` from this
  worktree; ONE submit `--mem 4G --cpus 2 "sh port/bench/air/r27flex8/batch-tiers.sh"`.
- pull: units recount BOTH conventions (1083/1076 both modes, TRUE-scalar) +
  smoke 1232/0 x2 + gate 0-NEW x4 (3008/3008/12784/57904) + forensics
  IDENT-to-R26 (3/8/0/90, md5 28e88582/c67cba34) + bank results + LANE-final.

## 7. R26 baseline re-verified first-hand (base checkout, local md5+parse)

- gate: 3008/0 + 3008/0 + 12784/0 + 57904/0 ALL PASS.
- fore: HOLD 3008/3 md5 28e88582e87e6be0106bcabd6ef92584;
  FRESH 3008/8 md5 c67cba348e4775b5709f98c140fa6eb3;
  FULL 12784/0 empty-findings d41d8cd98f00b204e9800998ecf8427e;
  d77 57904/90 md5 6aa3642486812e0e8cdfdd9f2cd95313 (SAME-90 target).
- smoke 1232/0 PASS x2 (default + scalar).
- dispatcher: WINDOW RUNNER = r27flex8 copy; tiers ride wave-2 #4
  (submit on call). sibscan: cleanwipe ABSENT in flex1/flex4 (drop filed).

## 8. cliskip correction (DROP-r27-flex8-cliskip1)

- flex1 union2 "TREE DRIFT (new 1074/1067)" REFUTED: tests zero-diff
  R26->R27; m19 Part B 9 t_pass need ./port_cli else SKIP-green; flex1 log
  L354 SKIP present; 9==the -9. canon 1083/1076 STANDS (port_cli present).
- script: ./port_cli re-plant before each make unit + CLI-SKIP-*-HALT.
  compile census: 50 cc = 47 bins + 3 objs (R26 "52" accounting open,
  reconcile at pull). flex4 warned (their 6 logs will skip; delta valid).

## 9. Q/A: 2/2 FORMIN CLOSED (diff 0)

- PRELIN-1 (units bar): canon STANDS; bar rc0x2+1083/1076+zero-SKIP both
  modes; failgrep non-gating; HALT bare-^FAIL or XPASS/XFAIL!=6 (gated
  on-box, shapes validated: skip=1 trips, 0/6/6 pass); scalar NOT ==52,
  bar -D-all+bins+streams+WHAT-reconcile (pull-verify).
- PRELIN-2 (crash bar): HALT+report concurred, NO auto-retry (in-script
  already fail-closed, no change); crash control = single-shard re-run +
  offline merge 23 survivors; selectors-trip = merge-bug first
  (ladder: diff selectors -> shard log -> tree).
- FORMIN-1 (bar SET): beds 3-log recount (R26-52 = raw-grep artifact);
  Q1a rc0x2+1083/1076+zero-SKIP (short-by-9+SKIP=VOID re-run, else halt);
  Q1b raw-60 non-gating, gate ^FAIL0+failN0+X6/X6 (failN pattern
  (^| )fail=[1-9]: naive trips on xfail=2, validated 0+2/2); Q1c 50/50 -D
  + bins + streams + bank 50-list (gated on-box; Makefile ifdef proves).
- FORMIN-2 (bar SET): crash report shape shard/rc/tail/23-24/KEEP;
  infra-first suspect; re-fail => escalate; selectors ladder
  (dump -> odd-shard log -> tier-pattern -> drift).

## 10. wrap: STAGED-COMPLETE, session ending (PARTIAL, tail re-staff owed)

- staged 13 commits (tip 3a4920aa4). script fully gated:
  r26ref+failfast, vectors/corpus preflight, pins, oracle-gate 24/24,
  builds warn0+bins-differ+streams-identical, units rc0+SKIP0+^FAIL0+failN0
  +X6/X6+50/50 (FORMIN-1 bar), smoke 1232/0 x2, gate 0-NEW + cell counts,
  forensics IDENT-to-R26 + DIV-ladder. Q/A 2/2 FORMIN diff 0.
- catches banked: cleanwipe1 (100% false-halt) + vecship1 (flex4 pre-burn
  save) + sibscan1 (NEGATIVE) + cliskip1 (canon stands; flex4 2nd save) +
  tl5dunits1 (tL5d (f) VOID, owned+rerun queued).
- NOT run: chain tipbase->tL5d-units->flex4#2->flex8-TAIL; call hours out.
  resume: PARTIAL-r27-r27-flex8 (3 commands at TAIL call + pull-verify bar).
- consumes (final): + DROP-r27-flex1-union2 (counts reconfirm) +
  DROP-r27-tL5d-{bytes1,unitsvoid1} + DROP-r27-flex4-e2{vectors1,cliskip1} +
  DROP-r27-flex9-h2{1,2} (PGO-domain, ignored) + DROP-r27-memo-traincorp1
  (PGO-domain, ignored) + FORMIN-r27-flex8-{1,2} + TAIL-r27-flex8-1.

## consumes

- PARTIAL-r27-r27-matrix + REPORT-r27-matrix + DROP-r27-flex5-shards1 +
  LANE-R26-MATRIX + Makefile:228-230 + batch-tiers.sh @6af0cd4e6 +
  DROP-r27-r27-matrix-{1,2} (timing anchors; tiers unaffected).
