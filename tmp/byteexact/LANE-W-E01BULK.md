# LANE-W-E01BULK (wave-W, Job F1: e01 bulk 8 cells)

Base: lanes/lane-4 @ ea59f563 (full-4sel 22, holdout 8).
Branch: lanes/w-e01bulk. Worktree: tmp/wt-w-e01bulk.

## fix1: lane0 minimal-overlap trust (padsim_v1) — s04-n1000 e01 FLIP

- s04-n1000 e01: takes 3/3 IDENT, streams IDENT, 1-byte div (off 93 o34/p14).
  Lane0 N1=516, nV=519: U5 fallback (nV>N1, N1!=8) -> B-TAB pad bit 0, TRUE 1.
- l0brute (v): shift-0 matches. C sim: shifts 0 AND -1 BOTH fit data bits
  (S2[0]=1 overlaps a data-1 at -1); pads differ (1 vs 0). Unique-fit DEAD.
- Rule: minimal-overlap — try shifts {0,-1,-2} in order, first data-verifier
  wins (concat default, cf T2-2). None-verifies/uncovered -> U5 fallback.
  U4 N1==8 shift-2 path untouched.
- Result: full 22->21 NEW 0 EVO 0; holdout 8=8. Unit 6/6 (new pin
  w-s04n1000-e01 563B). Build 0 warnings.

## classify (8 e01 residue)

- s04-n100000: blk0 [0,16310): 93/93 takes, 91 IDENTICAL; single div idx91
  (port NEW-6@15869 d4468 vs oracle REP-2@15911 d12510; cascade via rep0).
  KO-takes beds: 11401/7215-class sources unread (IDENT 716->716); controls
  DIV. Port blk0 RAW fo16149>ds16078 (+71); oracle COMP16310.
- Cut law (lane-derived): port spend rule on oracle takes gives Cb=16152
  (B0=16384); M-lookahead fires only with GLOBAL run (240, not block-rel 8):
  16153+247=16400>16391. Oracle cut 16310 = take-end 16078 + (B0-Cb)=232:
  fill-to-spend-B MID-SEA (L1 lacks F1 arm; remaining=8 <L5 TEST2-9!).
- s13/s12/s03/s07/s09 (desert-5): first 17 takes IDENTICAL, then oracle silent
  (s13: 18/blk0) while port adds ~103 (first NEW-6@9985 d2770). KO@7215 takes
  IDENT (unread). Blk0 TIER-1 declines fo>ds by +28..+72. Mechanism: oracle
  sparse absolute visits vs port dense walk.
- s01sp: u37 ACCEPTS; port MX chain @33294 = [16999 vf=0, 16266 vf=1],
  D3-stop -> miss; oracle reads 16266. KO@16999 local-only DIV (t1146 intact);
  KO@16266 falls to port shape. Both match-internal span class; skip-vs-shadow
  discriminator OPEN (s06@3 visit shadows 33/33; byte0-key DEAD).
- s04-n1000: FLIPPED (above). EVO-history pins s02/s04-n1000: no regress.

## mailbox

- Q1 (cut law ds0=f(take-set), graded KO map), Q2 (visit-stride law f(cpos) +
  11401/7215 status + G1 interplay), Q3 (16999-skip vs s06-shadow) filed.
- Consumed: A-u-e01bulk-1 (triple gate), A-v-e01bulk-1 (size arb),
  A-v-e01bulk-2+ADD1 (pads origin; take-framing caution), A-v-e01bulk-3
  (keymatch route; REFINED to MX lane by lane beds).
- s04/s13/desert take fixes + s01sp query-pick BLOCKED on Q1/Q2/Q3 answers.

## beds (tmp/w-e01bulk/)

census.py, takealign.py, s04align.py, kosrc.py, kosrc2.py (+ s13 traces).
