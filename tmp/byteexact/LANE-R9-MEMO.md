# LANE-R9-MEMO (resident memo: fix-lane Q/A + SUPERADD-WHY proactive)

branch: lanes/r9-memo | base: lanes/lane-4 @da1ecef95 (rev-parse verified)
worktree: tmp/wt-r9-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT-DONE (bed-only; port/ ZERO-diff; answers derived).
claim: tmp/CLAIM-r9-memo.md (main; parent removes at land).

## 0. HEADLINE

- Q/A: 2/2 answered (r9-mix1-1 prescan FLAT; r9-text1-1 takes
  GREEN/WEAK). polls P1-P5 + final: diff 0 at exit.
- SUPERADD-WHY CLOSED: +15.8 = independent time-add (+15.63%
  pred, residual 0.2pp << solo 1.0pp spread). NOT synergy, NOT
  layout. ROBUST. HINT-SUPERADD landed.
- rigs: r8memo 13/13 carried; 4-variant PMU 36/36 + 6 extra;
  5-layout shuffle; 2 Q-beds. bytes 18/18 + 4/4 shuffle IDENT.
- port/: UNTOUCHED (copies only; flag-off ident by construct).

## 1. ANSWERS (main tmp/hints/answers/; parent lands)

- ANSWER-r9-mix1-1: oracle L1 prescan FLAT (orc 160k->157k OV,
  n=50; port cliff 330k->1263k 3.83x SEP). restructure freely.
  beds: tmp/r9memo/q-r9-mix1-1/ (mkAB, orc_loop, A/B, tsv/).
- ANSWER-r9-text1-1: text-L1 takes n=34626 (DIV=0 transfer Y):
  len<=8 80.8% (GREEN for extend pre-check); litrun>=1 11.1%,
  chw wins 0 (WEAK for J4-gate). beds: tmp/r9memo/q-r9-text1-1/.
- polls: P1 09:40Z 0Q; P2 09:48 1Q(new mix1-1); P3 09:50 1Q;
  P4 10:04 2Q(+text1-1); P5 10:05 diff 0; P6 final diff 0.

## 2. RIGS (tmp/r9memo/; copy-only precedent, byte-gated)

- carry/: r8memo 13/13 verbatim (lanes/r8-memo@5d12df87a).
- var/: 4 enc.c md5 == R8 pins (regen-excluded) + build/
  (cli/bench x4, warn 0) + bytes/ (excluded).
- pmu/: run_pmu9.sh + agg9.py + join9.py + cells.csv + tsv/ +
  runs.log (traces deleted, exp/*.xml excluded per 50MB cap).
- layout/: 4 .o (excluded) + summary. shuf/: 4 relayout .c
  (regen-excluded: 5-line mechanical recipe in bed log) + .o.
- q-r9-mix1-1/: mkAB.py + orc_loop.c + A/B .bin + tsv/ + summary.
- q-r9-text1-1/: orc_dump.c + t4take.log + summary.

## 3. GATES

- builds: cli x4 + bench x4 + shuffles x4 + orc loop/dump rc 0,
  warn 0 (14 binaries).
- bytes: 4-variant x 6 cells 18/18 IDENT; pins 6/6; shuffle
  4/4 IDENT; A/B det-OK; text-L1 orc==port DIV=0; T4 trace
  bytes IDENT; PMU TSVs out=34181 every row.
- PMU: 36/36 + 6 extra rc 0 rows; retired spreads <=0.44%;
  fracsum 1.000 x12; kperf fails topped-up with cause.
- flag-off: port/ zero-diff vs da1ecef95 (verified at land).

## 4. SUPERADD-WHY (verdict: HINT-SUPERADD sec0)

- air math: time-add +15.63/+16.06 vs +15.81 obs (res 0.2pp).
- PMU additivity: branch 0.97 / taken 0.95 / loads 1.24 (CSE,
  inferred) / stores 0.25 (spill, inferred) / cycles ~1.0.
- layout: union parse = l9 size (mix1 -996 absorbed); shuffle
  5 layouts counts +/-0.1%, cycles <=noise; era swing -7%
  dwarfs layout. delivery frac flat .10. ROBUST verdict.
- l9@L1 = R-riders only (C3 dead: loads -0.45%); mix1@L1 =
  mx-leg + nobitmap + nowin. orthogonal cost classes.

## 5. LOG

- checkpoint1 681713816: claim + worktree + rigs + variants +
  bytegate + LANE draft (SLA met).
- final: PMU matrix + shuffle + 2 Q-beds + HINT + close.
  worktree dirt left: build/*, bytes/*, exp/*.xml, layout/*.o,
  shuf/*.c+o, var/enc-*.c, q-binaries+logs (all regen).
  main dirt: CLAIM-r9-memo.md + 2 ANSWERs (parent lands).
