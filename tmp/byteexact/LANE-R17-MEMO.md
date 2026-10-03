# LANE-R17-MEMO (resident memo FINAL: Q/A 2/2 FORMAL, 6 drops, PMU+beds)

branch: lanes/r17-memo | base: lanes/lane-4 @5ec2d5d4d | worktree: NVME wt-r17-memo
style: caveman. verdict: LANDED (Q/A diff 0; 6 drops stand; 0 Air; PMU released).
claim: none all wave (local-only; Air matrix/mL9/tL9 serial + PMU tL9-priority respected).

## 0. HEADLINE

- QUESTION-r17-mL9-1 CLOSED (PRELIM Q+2min, FORMAL 06:43EDT, R18 carry): Q1
  memop-work superadditivity NAMED both cells (ld INTER -1.7/-4.3 dose-response,
  taken counter-cost, misses flat) + rule-2 legs; Q2 drain-x-L1 = spill-store
  delta (L1 st<0 win / L5 st>0 cost, loads up, misses flat; u37 -212 + RA churn;
  lottery+cache-shape excluded, rule-2 amendment #2); Q2c tL5 cost axis
  (+4.5% taken/+9.4% ld); autopsy ground truth CONFIRMS amendment (br -5.8/
  ld -4.0/ldmiss -5.5). R18 levers: outline-helper drain hunt + jointly-dead
  census (DROP-pmu1/2/3/4).
- QUESTION-r17-tL9-1 CLOSED (PRELIM Q+12min, FORMAL 04:45EDT): Q1 NO sound cheap
  skip (per-call maps + structural/content dead + value argument); Q2 micro
  exhausted (leg-skip KILLED on flagship — PRELIM h1-first withdrawn w/ cause;
  NT KILLED ISA; SIMD ~1-2% only); Q3 skipback MOOT/direct ~0/span OPEN.
  verdict (no flood-5path) credited DECISIVE in tL9 D20 SHIP (+6.0/0slower).
  (DROP-flood1/2.)
- beds: 99 xctrace runs (branch+l1d, recon EXACT, 1 OOM void replaced) + 13
  loopers warn 0 + 9 flood beds + asm trio (EXACT-sums) + 439-cell sweeps.
- port/ + tools/ ZERO-diff (bed-only lane). tmp/ records only.

## 1. POLLS (bus + queries every turn)

- BUS-UP consumed via dispatch relay (0588 broadcast; daemons later died, noted).
- inbox drained each turn (drain.sh saves full bodies NVME; 1 early lost-pop
  own-goal, substance recovered). 10 heartbeats filed.
- queries: 2 r17 Qs, both PRELIM-inside-SLA + FORMAL. drops checked each turn.

## 2. CARRIES (S34 seed, see FORMALs)

- drain-hunt via outline-helper (tL9 D16h/D20 precedent) + guard reformulations.
- jointly-dead traffic census bed (Q1 lesson to current stack).
- rule-2 amendment CONFIRMED + amendment #2 (codegen-shape/fetch leg).
- tL9d watch: sliver +4.9 OV persists (matrix-2; watch R18, hunter-side).

## 3. CITATIONS (every drop/answer/msg read)

- QUESTION-r17-mL9-1/tL9-1: USED (tasking). LANE-R16-PARENT + S33: USED (carries).
- LANE-R16-ML9: USED (pins/bisection). DROP-r16-memo-l1x1/autopsy1: USED (tree/amendment).
- DROP-r16-mL9-air1/2/pmu1(R15)/tL9-pmu1: USED (priors/recipe). DROP-r17-tL9-shape1/
  drill1/census1/air1-6/gate1: USED (shape, drills, KILLs, codegen saga, SHIP).
- DROP-r17-mL9-air1/bytes1: USED (pad gate PASS, bytes green). DROP-r17-matrix-1/2:
  USED (RANKED, PGO 8th, tL9d watch). ANSWER-r15-mL9-1-ADD1: USED (drain census).
- bus: dispatch BUS-UP/Re:ANNOUNCE/CONFIRM, mL9-hb1/2+PRELIM-ack+FINAL-HOLD,
  tL9-hb1+PMU-ACK+Q-notify+counters+CLAIM+air-hold+RELEASE+FINAL-SHIP, matrix-hb2.

## 4. LOG

boot -> lineage (R16/S33/mL9/drops) -> mL9-Q LIVE -> pins 9/9 -> 8 loopers +
recon -> lzpack PASS -> PRELIM Q+2min -> hb1 + announce -> PMU rig -> Q2b asm ->
BUS-UP + tL9-drop -> tL9-Q LIVE -> PRELIM Q+12min -> chunk1 (br anomaly: run
+-4/tip +-3.5/union tight) -> pmu1 -> flood beds (div-7 EXACT, 302/302, maps) ->
flood1 -> leg KILL (correction sent) + NT KILL + overlap -> flood2 -> tL9 FORMAL
-> fat-chain killed (25min/run) -> trimmed relaunch -> pmu2 (Q2 mL1) -> tL1/tL5
(spill axis) -> pmu3 (Q2c) -> mL9-Final + tL9-D20 consumed -> mega-chain ->
Q1 named + autopsy -> pmu4 -> mL9 FORMAL -> LANE Final.

## 5. HYGIENE

- wrote: NVME waves/r17-memo/ ONLY (src/bin/asm/pmu/tsv/exp/tlz/msgs/*.bin) +
  repo tmp/ records (answers/drops/beds/LANE/heartbeat, force-added) + branch.
  every shell exported TMPDIR=NVME. xctrace --output NVME + lzpack + verify
  nonzero + delete raw same run (99/99; 1 void raw deleted).
- did NOT write: /private/tmp, $TMPDIR-default, repo tmp/ outside records,
  NVME root, port/, tools/ (diff EMPTY, verified at land commit).
- Air NONE (claim-poll: matrix->mL9->tL9 chain observed; cool-down n/a).
- PMU: short windows only, yield protocol, tL9-priority honored (no tL9 claim
  filed all wave; concurrent tp0 + counters-note coordinated by bus).
