# LANE-R27-FLEX2 (DRAFT; flex pool E1-build: ImmMask clone + encodability + bytes + bank)

- base: 2b7238fd4 (R26 land). lane branch lanes/r27-r27-flex2.
  worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-flex2, scratch e1scratch/.
  Air batch for builds + ALL batteries (AIR-MAX); local = edit + probes only. caveman.
- claim: tmp/CLAIM-r27-r27-flex2.md + tmp/CLAIM-r27-flex2-e1build.md (adopt 03:13Z;
  first-claim-wins; no sibling E1 claim; flex1=h3fact-union, tL5d=L0-gate T1).
- T2 split (bus m1791184737): E1-build MINE (clone+encodability+bytes+bank);
  mL9 owns E2-build + union pricing + Q-2 sub-site. no dup (mL9 will not build E1).

## 1. design (garnish1 E1 + R26-ADD1 Q3, verdict'd)

- ImmMask: mf mask-table -> logical-imm per const-need clone. kills 1 table
  load x 1.288M/train. zero decision risk. ~0.02% cell est. additive-SAFE.
- census (own read @base): 16 static mf sites: 5x generic mf_head_eq (11727
  rep_best need=j==0?2:4 NON-const; 12033/12076 7u; 12096 5u; 12117 3u) +
  11x r0 (11751 r8 need-param, all 7 r8 callers const 2u/4u: 11775/12239/
  12364=2u, 11779/11783/11787/12243=4u; 12177/12277 7u; 12189/12289 5u;
  12203/12303 3u; 20097/20110 S2 MXHEAD=6u).
- need-set EMPIRICAL {2,3,4,5,6,7}. memo spec {2,3,4,5,7} OMITS 6 (S2 L1-leg
  r0 x2) -> Q1a. n=0/1/8 unreachable at mf sites.
- encodability 6/6 PROVEN (local tinycase -S, probe not build): and-x-#imm x5
  (2/3/5/6/7) + mov-w x1 (4) + eor/tst-#imm/cset idiom; 0 literals.
- shape (Q1c, implemented): mask-as-arg (2 e1 clones; call sites pass MF_MASK
  literal + n for fallback). rep_best j-split (Q1b-a). S2-6 INCLUDED (Q1a
  pending memo veto; 2-line revert if vetoed).
- patch: 95+/0- (15 guarded blocks: A defs + B rep_best + C r8 + 4 generic +
  6 r0 + 2 S2 + stock-fn #ifndef for warn0). both-modes syntax rc0 warn0.
  bed-e1.patch generated from worktree diff at commit; src reverted (flex2
  R26 pattern: patch file only, zero port/src delta on branch).

## 2. gates (Air batch; HOLD for gate RELEASE at draft time)

- job1 (ready, e1scratch/job1.sh): 5 builds (base/tip/e1 + scalar pair) warn0
  + tip==base md5 + -S census (mf_masks refs, imm counts, size/otool per
  matrix recipe) + root tests 2/2 + clismoke x2 + port units x4 configs
  (tip/e1 x default/scalar; counts ^PASS/anywhere-PASS/XFAIL/XPASS/FAIL/SKIP
  + sha) + smoke tip-vs-tree x2 (1232 cells, e00,e01,e05,e09).
- job2 (ready): FULL17 (12784) + HOLD (3008) + FRESH (3008) x default+scalar.
- job3 (ready): d77 (57904) x default+scalar.
- bar: 0 NEW everywhere + units TRUE-scalar both conventions + smoke 1232/0.
- fold-check (job1 -S): if clang already folds mf_masks[const] at 15/16
  sites, E1 shrinks to rep_best-only + table delete (verdict dropped either
  way; bytes veto-proof: all shapes decision-identical).

## 3. results (Air prescreen job1/job1b/job1c; E1 KILLED by fold-check)

- builds 5/5 warn0 (base/tip/e1/tips/e1s): tip==base md5 68a295d9 (== R26
  base pin; tree==base proven) AND e1==tip 68a295d9 / e1s==tips 2c876ebe
  (E1 BINARY-IDENTICAL both modes). rebuild (job1c) md5-match all 4
  (deterministic).
- fold-check: enc-tip.s == enc-e1.s BYTE-IDENTICAL (md5 3fed3420, 2245291 B;
  kept uncommitted in worktree e1scratch/ev1/, reproducible via job1 step 3).
  mf_masks_refs 0/0 (tip already folds ALL const sites) + imm 312/312 +
  adrp 1241/1241 + otool insn 58590/bl 1022 == R23-R26 pins. enc.o md5
  IDENTICAL edaacf68. rep_best j-split ALSO folded (nrep==1/instance).
  16/16 folded, 0 shrink remainder => memo FORMAL KILL-or-SHRINK FIRES KILL.
- units x4 rc0: 1067 linestart / 1074 anywhere / 6 XFAIL / 6 XPASS / 0 FAIL /
  1 SKIP, IDENTICAL all configs; test streams byte-ident (only cc-flag
  lines differ). TRUE-scalar via -DLZMESH_SCALAR=1 rebuilds. brief canon
  1083/1076 STALE (R24); current-tree canon 1074/1067 (concur flex1).
- smoke tip-vs-tree x2: 4928/0 PASS (x4sel e00,e01,e05,e09; 1232/0 per-sel
  equiv) + empty findings x2. root: api_contract 41/0 + roundtrip 152/0 +
  clismoke 10 PASS, tip==e1 identical logs.
- tiers CANCELLED with cause: identical binaries => FULL/HOLD/FRESH/d77
  NEW=0 vacuous (comparing a binary to itself proves nothing). batch #3
  spot vacated to flex5/next (dispatcher notified). E1 union-stack term =
  0.0 EXACT (mL9 pricing pointer sent).
- footguns owned x2: (1) job1 halted at units: e00 fixtures excluded from
  Air sync (.easy-ssh-ignore vectors/); 216K re-shipped via rsync; job1b
  GREEN. (2) remote ev1 cleaned BEFORE findings/root logs pulled; job1c
  repair re-ran + re-pulled complete set (this evidence). 0 data loss.

## 4. comms

- filed: claim x2 + STATUS + Q1 (queries/QUESTION-r27-flex2-1.md; misfile at
  tmp/ root caught by dispatcher QCHK, re-filed + removed) + drop e1census1.
- sends: drain-lane+Q1-refiled to r27-dispatch (m1791185137, ack sub-1s) +
  T2-split-ACK to mL9 (m1791185142, ack sub-1s). bar 2/2 <=15s.
- inbox: BUS-UP + QCHK + mL9 T2-split + DRAINACK + mL9 RECONCILE (my 16-site
  census supersedes their 12; fold-check first-result-shared) + PRELIN.
- Q/A: Q1 CLOSED (PRELIM 07:32Z + FORMAL 07:34Z, both <=15min SLA): Q1a mask6
  IN (S2 L0-inert proven by memo) + Q1b j-split concurred (my 100% proof
  checked) + Q1c mask-as-arg concurred. E1-build + bytes UNGATED.
- Q2 filed (queries/QUESTION-r27-flex2-2.md): E2 fold-risk pre-check before
  flex4 batch burn (E1 precedent: verify-before-burn; E2 EXPECTED live =
  control-flow class). status at DONE: memo DARK (bash-path down), PRELIM
  BREACH-noticed, proceed-on-proofs; backstop SENT to flex4 (self-check
  6-cmps-live via local -S before #2 burn). Q2 stays open for memo FORMAL
  at land/adopter; my lane needs nothing from it.
- sends 9/9 (drain+refile, mL9 T2-ACK, batch-ready, prescreen REQUEST,
  RUN-START job1, RUN-STOP job1 + vacate #3, mL9 E1=0.0 pointer, RUN-STOP
  job1b, flex4 E2-backstop). ack bar verified at DONE (triples checked
  first-hand, all sub-1s).

## 5. consumes

- garnish1 E1 + R26-ADD1 Q3 + LANE-R26-ML9 sec2/5 + LANE-R26-FLEX2 (bed
  recipe) + LANE-R26-MATRIX (unit/-S recipes) + PRE-REG-R27-ML9 v1 +
  QUESTION-r27-flex1-1 (union prescreen spec; Q2b E1-interaction read noted)
  + QUESTION-r27-mL9-2 (J4-SAT V1 named; no E1 overlap) + ANSWER-r27-mL9-1-
  PRELIM (P1-class dual-L0 steer; E1 L0-inert stands) + DROP-r27-flex1-union1
  (INTERIM: units new canon 1074/1067 at base, brief 1083/1076 STALE R24;
  my gate = tip-vs-tree IDENTICAL counts; FULL17 1786s local ref).
- observed (not mine to rule): flex1 Q1 says union byte-gate "running R27
  batch now" while gate HELD by matrix (dispatch owns serial; noted only).

## 6. evidence (committed)

- lanes/r27-r27-flex2: this LANE (tmp/byteexact/ + tmp/r27flex2/ copy) +
  tmp/r27flex2/bed-e1.patch (95+/0-) + tmp/r27flex2/scripts/ (mk_e1.py +
  job1/1b/1c/2/3.sh; job2/3 CANCELLED-moot, kept as staged record) +
  port/results/r27flex2-E1/ (21 files: smoke x2 summaries+empty-findings,
  unit logs x4 + counts + md5 + sha, census, md5 + md5-rebuild + md5-o,
  roottip + roote1, build tip/e1 logs, size tip/e1). src REVERTED
  (zero port/src delta; tree==base).
- uncommitted (worktree e1scratch/ only): enc-tip.s + enc-e1.s (2.2MB each,
  byte-identical md5 3fed3420; reproducible via job1 step 3) + base_enc.c
  (== HEAD:port/src/lzmesh_enc.c, md5 3fec8aa3) + job logs.
