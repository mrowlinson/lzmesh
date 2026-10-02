# LANE-R7-MEMO (resident memo: mix9rev + mix1push + matrix answers)

branch: lanes/r7-memo | base: lanes/lane-4 @aa28097f8 (rev-parse verified x2)
worktree: tmp/wt-r7-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT (bed-only; port/ ZERO-diff; answers derived).
claim: tmp/CLAIM-r7-memo.md (main, filed ~13:10 UTC).

## 0. HEADLINE

- Q/A: diff 0 at every poll (4 polls). mix9rev/mix1push/matrix filed
  NOTHING this run. no lanes/r7-* branches exist yet.
- rigs: store7 + duel7 adapted to T9+QBR enc.c, all gated.
  builds 0 warn x6 (base + 4 store + duel). bytegate 3/3 + 9/9.
  duelgate 9/9 IDENT. sweep 14476 0/0/0 DIVs. smoke 1232/0.
- HINTs (proactive, branch tmp/hints/): HINT-R7-L1REPRO (S23) +
  HINT-R7-IRA (S22). answers: none owed (diff 0 at exit).
- port/: UNTOUCHED (in-port census fwd-port DROPPED, sec4 cause).
- census reuse: r6-memo@df40b3316 verbatim copy -> tmp/r7memo, then
  adapt. r4/r5 rigs cited, not carried (branch-lean; sec2).

## 1. ANSWERS (main tmp/hints/answers/; parent lands)

- none filed against r7-memo (0 Q). HINTs on branch (sec0).
  resident loop: exit at diff 0 + no lanes live (parent relaunches
  when r7 fix lanes file Qs).

## 2. RIGS (tmp/r7memo/; copy-only precedent, byte-gated)

- mkstore7.py (count/nobitmap/nok5/noshortloss) + store-census7.c +
  sweep7.py. r7 delta: viswin anchor +loss-ctx prefix (bare win x5
  after QBR/T9 r0/r1 helpers; all other 19 anchors x1 UNCHANGED).
  L1 mx_best + S4 store sites byte-identical across T9+QBR.
- mkduel6.py: RETARGETED (R1 QBR fast-path both-eval, R4L9 r6_m4,
  R4j3 L5/k2 leg, R6L9 r1+stock arms, R7 R6-T9 anchor; 13 edits+6
  reps, all x1) + duel-census7.c (driver from r5memo@r6-memo).
- r6join.py: carried, unrun (L1 transfer re-bed if asked).
- provenance: cp -r tmp/wt-r6-memo/tmp/r6memo @df40b3316, repathed
  r6memo->r7memo. r5 (mkduel5/mkpads5) + r4 (beds/pm) rigs live on
  lanes/r6-memo branch (tmp/r5memo tmp/r4memo); not copied (19M+).
- commit set: *.py + driver + bytegate logs + LANE. excluded (regen):
  enc_*.c binaries base-src census-src r6-output-dirs sweep7r7/ (until
  final). worktree keeps untracked reference copies.

## 3. GATES

- builds: base port_cli 0 warn; store/nb/nk/ns 0 warn x4. (logs: rerun
  make for record at final; console clean observed.)
- bytegate (bench L1, e01): count==port 3/3 (mixed/text/zeros).
  nb/nk/ns==count 9/9. logs tmp/r7memo/bytegate/*.log.
- census repro: mixed L1 mxq/link/hide/d3/k5set/viswin/g0 EXACT vs r6
  (25878/10184/3836/1211/108/5137/38). text EXACT (43655/35609/109/
  976/61/34524, g0=184). zeros all-zero. ONE delta: elig0 1->0 (QBR
  elig-once: mx_best never called on elig-fail; mechanism, benign).
- sweep7r7: DONE 14476 inputs. 0/0/0 DIVs (nb/nk/ns). ALL 21
  counters EXACT vs r6 (only elig0 differs: 1->0 bench, QBR
  elig-once mechanism, sec5). K5 set IDENT (36 in, 48 fires,
  same IDs). g0 rows 179. tsv+log committed.
- duelgate7: 9/9 IDENT (3 bench x L1/L5/L9). R5 CUR/both/duels
  EXACT vs r5flag-1 (22113/32620/22281/33096; 5590/31948/5712/
  32382). R6 CUR/OTHER EXACT (5310/162774, 34781/254136;
  37/336/45/341). summary committed (2.7KB; full logs worktree).
- smoke: 1232/0 PASS (65.2s, e05, 77 seeds, oracle_probe vs
  build/port_cli). summary+findings committed.
- full: NOT rerun (port/ == land bytes; land FULL 12784/0 stands).
- flag-off ident: port/ ZERO-diff vs aa28097f8 => holds by construct.

## 4. UNION (this branch vs aa28097f8)

- port/: NO diff (by design). in-port census (R4MEMO/R5/R6 ifdef
  blocks) NOT fwd-ported: 3-way merge vs T9+QBR enc.c yields 4
  conflicts inside rewritten u37_best/duel/peek bodies; census
  served CLOSED R4 Qs; re-port = new-binary risk for dead Qs.
  copy-rigs cover all openable Qs. cause filed, reversible.
- duel6 retarget DONE (all anchors x1, 13 edits+6 reps): R1 QBR
  fast-path both-eval (CURQ at elig reach; r0 legs; decide order
  stock-identical); R4L9 r6_m4; R4j3 L5 k2_drain leg (full-call
  anchor; mid-call insert was build error, fixed); R6L9 = 2 arm
  wraps (r1 + stock; if-chain unwrappable as unit); R7 R6-T9
  comment anchor. carries: R2entry R3x4 R4L5 R4direct R5end R6L1
  R6L5 R7f3 R8ext verbatim (all x1, T9/QBR-untouched).

## 5. LOG

- checkpoint1 bbaf1d1c1: claim + rigs + bytegate + LANE draft.
- final: duel7 + sweep DONE + smoke + 2 HINTs + LANE close.
  worktree dirt left: binaries, enc_*.c, r6-output refdirs,
  duelgate/bytegate bins+logs, sweep7r7 in/out bins (all regen/
  ref; commit set = scripts + driver + tsv/log/summary + HINTs
  + LANE). main dirt: CLAIM-r7-memo.md only (remove at land).
