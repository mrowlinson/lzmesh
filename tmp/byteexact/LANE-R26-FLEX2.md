# LANE-R26-FLEX2 (flex top-up N=2, h3 decision-beds for r26-mL9)

- base: lanes/lane-4 @3acc740e6 (R25 land). lane branch lanes/r26-flex2.
  worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r26-flex2, scratch r26-flex2.
  local only, NO Air. caveman.
- claim: tmp/queries/CLAIM-flex2.md (rank: all r26 lanes tie zero files;
  tiebreak = hardest open work on gap #1 mL9e; complements flex1 runscan-port).

## 1. mission (S42 seed + DROP-r25-memo-h3micro1)

- h3_split 8.4%: bench fire table = 24 cuts ALL arm1; arm2/arm3/seacut-twins/
  S1-count 0-fire ON BENCH. bed each vs FULL battery before cutting anything.
- variants (-D on guarded patch, bed-only, never merged):
  NOARM1 (control, expect DIV), NOARM2, NOARM3, NOSEACUT (all twins quiet),
  NOYF (S1-count delete), SLIM (factored sea predicates, must be IDENTICAL).
- corpus map proven first-hand: FULL=seeds0-16 (12784), d77=seeds0-76 (57904),
  HOLD=seeds17-20 (3008), FRESH=seeds21-24 (3008), all x4 selectors.

## 2. rig validation

- no-flag build md5-identical to base CLI (68a295d9f43769fcb7e7e027467865fd),
  0 warnings. 8 variant builds 0 warnings (NOARM1/2/3, NOSEACUT, NOYF, SLIM,
  NOARM2L9, NOARM3L9).
- smoke (4928 cells x4sel): 6/6 PASS incl control (weak screen, crash-check).
- BASE-vs-BASE FULL17: 12784 cells 0 fail PASS (deterministic).
- NOARM1 control FULL17: 24 ENC_DIFF FAIL (corpus exercises arm1; rig proven).

## 3. verdicts (FULL17 12784 cells tip-vs-tree)

- KILL global arm2 delete: NOARM2 1 DIV (s04-n100000-alphabet e01). L9-clean.
- KILL global arm3 delete: NOARM3 1 DIV (s12-n65536-alphabet e05). L9-clean.
- KILL seacut delete: NOSEACUT 8 DIV (e01x4/e05x2/e09x2; s05/s12/s13-class).
  e09 DIVs => even L9-scoped twin delete DEAD. no scoped variant built.
- LIVE NOYF (S1-count delete): FULL17 12784/0 + HOLD 3008/0 + FRESH 3008/0.
- LIVE SLIM (factored sea predicates): FULL17 12784/0 + HOLD 3008/0 + FRESH 3008/0.
- LIVE NOARM2L9 (L9-scoped arm2 delete): FULL17 12784/0 + HOLD/FRESH 0.
- KILL L9-scoped arm3 delete: NOARM3L9 d77 5 ENC_DIFF e09 (s52-n100000 /
  s63-n262144 / s65-n65537 / s69-n262144 / s71-n65537 alphabet; same-len
  diff-bytes). arm3 fires on L9 rarely (big-alphabet only). FULL17-clean
  was seed-luck: d77 mandatory.
- GATED NOYF: d77 57904/0 PASS (8566s). full proof stack complete.
- GATED SLIM: d77 57904/0 PASS (8510s). full proof stack complete.
- GATED NOARM2L9: d77 57904/0 PASS (8584s). full proof stack complete.
- d77 NOARM3L9: FAIL final (5 e09, 8371s). all 8 variants + base terminal.
- units 47/47 PASS x4 survivors (e00/s3 need port/ cwd, proven on base) +
  root tests 2/2 + clismoke PASS x4.

## 4. consumes

- LANE-R25-ML9 sec5 (R26 seeds) + DROP-r25-memo-h3micro1 (fire table) +
  DROP-r25-land-gates1 (bar/vetos) + S42 + battery.py corpus fns.
- r26 sibling traffic consumed: DROP-r26-mL9-rsvoid1 (runscan VOID, Track A =
  best-bedded garnish) + DROP-r26-mL9-prereg1 (A-pre vehicle gated on
  ANSWER-1) + DROP-r26-memo-h3probe1 (probe micro exhausted; decision beds
  hunter-owned = this task) + DROP-r26-memo-runscan-erratum1 +
  DROP-r26-memo-tipfrozen1 (tip src frozen, R25 statics carry) +
  QUESTION-r26-mL9-1 (Q3 h3 steer: this DROP answers empirically).
