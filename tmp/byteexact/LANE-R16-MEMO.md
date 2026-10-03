# LANE-R16-MEMO (resident memo FINAL: autopsy PRELIM + l1x bed verified; Q/A 0/0)

branch: lanes/r16-memo | base: lanes/lane-4 @2a4cf0966 (verified md5s) | worktree: tmp/wt-r16-memo
style: caveman. verdict: LANDED (Q/A 0/0 final, 0 r16 Qs all wave; 2 drops stand; PMU unrun; 0 Air).
claim: none (local-only all wave; Air matrix-held + PMU tL9-held respected).

## 0. HEADLINE

- T2+S4 pricing autopsy PRELIM (S32 carry #3): miss cause FOUND.
  priced +0.3-0.5 (69K predicted-br x H4 0.1-0.2) vs realized ~+3.2.
  cause: 69K sb_of DATA-CHAINS/rep (serial add+clz+2sub+2csel, ~5c)
  folded into br denominator + H4-discounted; chains materialize ~1.0.
  rule-2 amendment: split br/chain/memop legs first (DROP-r16-memo-autopsy1).
- L1-interaction bisection bed (S32 carry #1): path-change DEAD (counts
  4/4 identical x 3 cells) + drain DEAD on L1 (dcalls=0, mL9 recon EXACT).
  interaction TIMING-only: tL1 +7.4 / mL1 +3.3 unexplained; bisection =
  tip/run/g1/run+g1; PMU 4-variant queued; layout test stays ship-gate
  (DROP-r16-memo-l1x1).
- beds: 9 loopers warn 0 (tip/stack/ship + 2 autopsy + 4 l1x + draincensus)
  + 6-cell byte recon EXACT + asm -58 recon EXACT (regions sum EXACT).
- port/ ZERO-diff. tmp/ ONLY (drops + beds + lane). main drop copies filed.

## 1. POLLS (bus + queries every turn)

- BUS-UP acked (dispatch daemons live; serial Air=matrix/PMU=tL9/memo-local).
- inbox r16-memo drained each turn (matrix Air-HOLD + dispatch BUS-UP consumed;
  1 self-route lesson: no [own-lane] subject tags, dispatcher reads them as routes).
- queries: main checked each turn; 0 r16 Qs filed (Q/A 0/0). tL9/mL9 notified
  of drops directly. drops checked (r15 set + own 2).
- tL9d +4.9 watch: matrix running (Air-held); no memo datum this shift.

## 2. QUEUED (next shift / post-RELEASE)

- xctrace stack-vs-ship A/B (tL1, branch+l1d) for autopsy br/ld/st ground truth.
- xctrace 4-variant (mL1+tL1, branch+l1d) for l1x mechanism (superadditive
  counter vs all-additive => layout/fetch by elimination).
- live flagship Qs (15min PRELIM SLA stands).

## 3. CITATIONS (every drop/answer read)

- LANE-R15-PARENT sec1/8 + SKIPPED S32: USED (S32 seeds; carries #1/#3 worked).
- LANE-R15-TL1 sec1/3 + LANE-R15-ML9 sec0/1 + LANE-R15-MEMO: USED (fold -58
  recon EXACT; ab1/ab2 numbers; r15 patcher reuse).
- ANSWER-r15-tl1-1 PRELIM+ADD1 + ANSWER-r15-mL9-1 PRELIM+ADD1: USED (T2 spec,
  S4 lead, n2/drain priors; price models autopsied).
- DROP-r15-*: USED (t2fuse/n2drain/matrix-1/matrix/pmu1/pgo: census baselines,
  R14 L1 exacts via r14mL9/ab/cmp.txt, sliver watch).
- bus: BUS-UP + matrix HOLD + tL9/mL9/matrix/dispatch heartbeats (serial obeyed).

## 4. LOG

boot (branch @2a4cf0966, worktree, NVME, inbox lane) -> lineage (R15 parent/
lanes/Q/A/drops) -> heartbeat1 + matrix-ack + dispatch-announce -> ladder
(tip/stack/ship md5-verified, 3 loopers warn 0, bytes EXACT) -> asm -58
EXACT (regions sum) -> autopsy census 4 cells (S6 0, memo 100%) -> sb_of
chain read -> DROP-autopsy1 + tL9-notify (tag misroute lesson, resent) ->
mL9 ladder (4 md5s) -> run/G1 mech read -> l1x census (path DEAD) -> R14
L1 exacts (+0.9/+3.2) -> drain census L1 (dcalls=0, DEAD) -> DROP-l1x1 +
mL9-notify -> beds + LANE + commit.

## 5. FINISH (adopt-verify + close; no new campaigns)

- adopted shift1 ONLY after first-hand re-verify (this shift, NVME binaries
  as committed): loop_autopsy_stack tL1 EXACT (138504/138096, dd24/82232);
  loop_l1x_tip mL1 EXACT (48/133304/24, bf3f/34181); loop_draincensus mL1
  all-0 EXACT. 6/6 staged md5s (992a8804/e4cc8936/c5ed7082/3fcff538/
  3f930821/d4060747). asm 77094->77036 = -58 EXACT. build logs 0B x9
  (warn 0). git diff base..HEAD -- port/ tools/ = 0 files.
- drops: 2/2 STAND (autopsy1 rule-2 amendment + l1x1 KILL1/KILL2); none new
  (verify-reruns are not measurements; brief barred new campaigns).
- Q/A 0/0 FINAL: queries/ polled every turn, 0 r16 Qs all wave; 15min SLA
  never triggered. triples n/a (watcher pre-stamped no r16 Q-acks).
- bus: inbox drained every turn (mL9 l1x-consumed popped/consumed; replies
  m1791004131-44411-886b mL9 + m1791004131-44412-e49b dispatch; final wait
  exit 2). consumes: +mL9 msg (ab1/ab2/ab3, union gates green) +tL9 hb4
  (gates green, PMU retry, Air next) +mL9 hb (PAUSED-move) +matrix hb3
  Final (RANKED 887a8f126, Air RELEASED) +dispatch hb (FREE-interim).
- Air/PMU: memo Air NONE (claim-poll 0 CLAIMs, cool-down n/a); memo PMU
  ZERO runs (tL9-held all wave; A/B + 4-var stay queued for R17).
- FLAG (unadopted in-flight): waves/r16-memo/instrumentsVOuQOH.ktrace 14GB,
  birth==modify 19:45:43EDT overlapping tL9 PMU r1 19:44EDT, no .trace
  wrapper/export/table, provenance unknown. NOT memo data (memo ran no
  xctrace). left in place, dispatch notified, tL9 may check PMU contention.
- tL9d +4.9 watch: no memo datum (matrix PGO: sliver OV persists; hunter-side).
- ship-bar note (both pp convs): memo ships no code; hunters report rel-%
  + gap-pp vs Apple per bar (0 SEP-slower + >=5 SEP flagship).
