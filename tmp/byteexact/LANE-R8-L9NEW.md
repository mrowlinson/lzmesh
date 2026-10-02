# LANE-R8-L9NEW (fresh L9 stack: IRA+C1+C2+C3+R; SHIP-CANDIDATE)

lane: r8-l9new | base: lanes/lane-4 @22665c5d8 (rev-parse verified, drift 0)
branch: lanes/r8-l9new | box: LOCAL (bytes/counts/PMU) + Air (timing only)
TARGET: fresh >=5 L9 mechanism (text-L9e -73.0 / mixed-L9e -74.0)
style: caveman full. fragments. numbers-first.

## 0. HEADLINE

- Stack: R7-IRA floor (subsumed b4379cbd) + C1 flood-guard hoist +
  C2 store load-fusion + C3 u27 tail-gate + R riders (7 micro).
  1 file port/src/lzmesh_enc.c. tip md5 df932e81.
- Bytes GREEN: FULL(17/0) 12784 DIV=0 + HOLD(4/17) 3008/0 +
  FRESH(4/21) 3008/0 = 18800 DIV=0 vs ac44f320. smoke 12/12
  IDENT bytes + env arms (H1=0/RUN=2/SLOT=0) match. units new
  1076/0 x2 vs base 1076/0 x2 (parity first-hand). warn 0.
- Mechanism in PMU (xctrace CPU Counters, 300 reps/side, out exact):
  text-L9 br -35.5% / taken -24.8% / loads -35.8% / stores -0.8%;
  mixed-L9 br -39.5% / taken -24.1% / loads -43.4% / stores +0.6%.
  __text +3356B (+1.4%), bl 1062 -> 1065 (+3 cold env stubs).
- Timing (Air prescreen, gated A/B 951, quiet box, 2 runs n=25):
  ab1: text-L9-enc +25.2% SEP, mixed-L9-enc +25.7% SEP, 0 slower.
  ab2: text-L9-enc +25.1% SEP, mixed-L9-enc +25.3% SEP, 0 slower.
  2/2 agree. ALL 6 enc cells SEP ab2 (L1/L5 too). dec/zeros OV.
- Gap: text-L9 -73.0 -> -66.1 (+6.9pp); mixed-L9 -74.0 -> -67.3
  (+6.7pp) vs R7 matrix apple medians.
- Verdict: SHIP-CANDIDATE. NEW=0 + parity + 0 slower + >>5 SEP
  on both L9 flagships. S24 CLOSED by stack (floor subsumed).

## 1. WHAT WAS BUILT (port/src/lzmesh_enc.c, 5 commits)

- f96213082 IRA-subsume: R7-IRA enc.c verbatim (mix9rev 200cc8d64).
  md5 b4379cbd. floor, never re-run unchanged. +118/-38.
- 0f248939d C1 flood-guard hoist: per-pos `slot!=0u` guards ->
  per-call snapshot (3 pos0 slots) + unconditional loops +
  restore-iff-0. exact: value-0 writt
...[truncated 6194 chars]