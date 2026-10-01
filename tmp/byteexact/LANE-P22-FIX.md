# LANE-P22-FIX (C1/C1b/C2 all KILLED with proof; NO SHIP, evidence-only)

lane: p22-fix | base: lanes/lane-4 @b954702c (tip verified, drift 0)
branch: lanes/p22-fix | port/ UNTOUCHED vs base (killed code reverted, diff 0)
box: MacBookAir M1 8-core, clang 21, pin taskpolicy-t0l0 all timed arms
evidence: tmp/p22fix/ (job22.sh, cmp22.py, mkcount22.py, air/ raw logs+TSVs)
TARGET: in-process text-256k enc L9 gap 5.24ms (port 6340333 vs orc 1096000ns)

## 0. HEADLINE: 0 SHIPS — all three candidates killed with first-hand proof

Target cell text-256k L9 enc, bench-ab interleaved SINGLE n=70/side (MiB/s,
higher = faster; box rock-solid: base medians 35.08/35.04/35.08/35.00 = +-0.2%):

- C1 margin pre-filter: KILLED unsound (mixed-128k n2win at sb-margin -48
  forces any sound threshold to skip ~0 probes; gate overhead > ~0 savings).
- C1b n2-precheck (replacement): KILL — SEPARATED -4.7% SLOWER
  (base 35.08 [34.87-35.18] vs opt 33.44 [33.14-33.53], bands disjoint).
- C2 fused-load store diet: KILL — median-negative, no faster signal anywhere
  (target -1.2% OVERLAP; full-matrix L9 enc -1.9% text / -3.0% mixed).
- Controls: dec cells OVERLAP ~0 everywhere (dec untouched — proves the enc
  regressions are caused by my code, not drift). Base findings 91 = P11 EXACT.
- Byte gate GREEN on killed code (proves kills are perf-only, not correctness):
  FULL 91/91 NEW=0 (57,904 cells/side, shard counts identical) + HOLDOUT 3/3
  NEW=0 + FRESH 9/9 NEW=0, oracle-gate 24/24 pinned, units base rc=0 x2 modes.

## 1. C1 margin pre-filter: KILLED unsound (replaced by C1b, then killed on speed)

- Count bed (own instrumented COPY, bytes IDENT, n2eval 26589 = ANSWER-2 EXACT):
  sb-loss-margin over eligible rows text p50 -8 min -42; n2win max m = 0/14.
- mixed-128k: n2win at m=-48 (cl=18) -> sound T skips ~0 (T=16: 0.5% text,
  0.3% mixed WITH a missed win). Overhead (2x sb_of + branch x n2eval) > ~0.
- Memo ANSWER-p22fix-1 corroborates EXACT (their 14 m-values == mine; their
  sound gate = 4.0%/3.8% of cheapest leg, m-arm fragile 1 step; NOT recommended).
- C1b N2PRE (provably-sound inline certain-miss precheck, no threshold):
  SEPARATED -4.7% SLOWER on target. Mechanism: parse loop is register-tight;
  +4 live vars spill (all lazy entries pay, not just n2evals) and/or icache
  alignment shift of the hottest loop. Kills the whole "cheap precheck" class
  at this site. Margin code removed before gate; N2PRE reverted after.

## 2. C2 fused-load store diet: KILLED (no win; latency-bound, not ALU-bound)

- Built: one ld64 split into 3/5/7B words (masks value-exact vs load_n) at ALL
  live L9 store-path hash sites: i5_direct x3, i5_span x3, i5_flood x3,
  i5_skipback x2, catchup-win2 x1. Tail falls back to stock. c2-leg untouched.
- Sized by memo ANSWER-p22fix-2: direct 64475 EXACT; span bodies 229509;
  flood 262135x3 = 786K writes (biggest); ALL skip gates fire 0 on text;
  h1-mirror 100% exclusive-load-bearing (48807/48807, cannot drop).
- Measured: target -1.2% OVERLAP (base 35.04 [34.23-35.18] vs 34.61
  [34.22-34.76]); full-matrix both-on L9 enc -1.9%/-3.0%; ~flat elsewhere;
  24/24 OVERLAP, 0 SEPARATED. No faster signal in 26 cells.
- Mechanism: store path is LATENCY-bound on table loads (8MB tables), not
  throughput-bound on address math; load_n uops already hide under misses.
  "Fewer stores" (prove stores unread) is the remaining diet direction.

## 3. Byte-identity gate (Air, on killed both-on code)

- oracle-gate 24/24 pinned PASS (sha 1e627ce5...); smoke 79169B IDENT both
  sides (= P21 anchor EXACT) + ROUNDTRIP-OK.
- FULL battery base vs new(both-on): 8 shards/side -P8, base=91/new=91
  ENC_DIFF, NEW=0 FIXED=0 (per-shard fails identical: 0/0/17/13/24/11/17/9).
- HOLDOUT seeds 1000-1003: 3/3 NEW=0. FRESH seeds 2000-2003: 9/9 NEW=0.
- Units: base default rc=0 + scalar rc=0 (final tree == base, covered).
  New-tree unit runs rc=2 = infra artifact ONLY (vectors/ excluded from
  easy-ssh sync; 10 missing-fixture FAILs, 0 code FAILs) — moot after revert.

## 4. Timing (Air, protocol v2: gated smoke + SINGLE n=70 + cmp.py)

- bench-ab interleaved base/new, BENCH_RUNS=10 x BENCH_REPS=7 = n=70/side,
  load-gated + pinned (headers in raw TSVs), cool-down 60s after quiet-wait.
- Target cell (text-256k, -l 9): ab-c1b / ab-c2 / ab-both (sec 0 verdicts).
- Full matrix (both, all corpus x 0159 enc+dec, n=70): 0 SEPARATED / 24
  OVERLAP; L9 enc medians negative (-1.9% text, -3.0% mixed); L5 enc +0.6%/
  +0.8% OVERLAP (noise); zeros arms timer-quantum-pinned (no claim, P20 rule).
- Raw: tmp/p22fix/air/timing/ (80/80 run TSVs + GATE.logs + cmp-*.txt).

## 5. Mailbox + hazards + protocol

- Q1 CLOSED by ANSWER-p22fix-1 (kill corroborated; no design change).
- Q2 CLOSED by ANSWER-p22fix-2 (diet sized; h1-mirror falsifies drop).
- Q/A 2/2 filed <=30min, answers re-checked <=15min, both consumed pre-finalize.
- Local presmoke (design input, disclosed, never quoted): 12/12 IDENT,
  0 warnings; smoke-tier battery 4928 cells NEW=0; count bed Air==local shape.
- 3 hazards honored: quiet-wait (load1 7.29 -> 1.55) + cool-down; quantum
  (zeros arms no-claim); pipe-floor (in-process only, spawn untimed).
- Closes banked: (1) sb-margin n2-gate unsound (m=-48 win); (2) parse loop
  register-tight (prechecks spill); (3) store path latency-bound (ALU diet
  dead); (4) h1-mirror exclusive (A2); (5) skip-gates all dead on text (A2).
- NEXT: fewer-stores designs (unread-store proofs) or non-parse sites; do not
  re-bed prechecks/fused-loads at these sites (killed with proof).
