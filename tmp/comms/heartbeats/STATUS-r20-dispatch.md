# STATUS-r20-dispatch — heartbeat (lanes/r20-dispatch, TRUE Z throughout)

- 2026-10-03 22:03Z hb1 BOOT: base b1998617f (R19 land in tip). bus = main-checkout tmp/comms.
  selftest A/B/C PASS (wake 0.011-0.189s, ack ~0.001-0.016s, triple hop 0.000s, sink e2e 0.076s);
  part-D FAIL same-as-R18/R19 (watch.sh no COMMS-NEW/MAILBOX-DROP, nil impact).
  daemons live: ackd --run-secs 14400 --no-backfill (pid 61765) + dispatch --run-secs 14400 (pid 62253),
  logs NVME waves/r20-dispatch/logs/. BUS-UP x4 sent (m1791065054 x2, m1791065055, m1791065056),
  all acked+triaged sub-1s. hunter worktrees wt-r20-{mL9,matrix,memo,tL9} observed up.
- doing: parked r20-dispatch + dispatcher sweep; awaiting 4 announces.
- Air: FREE. no claims on file. claim-poll + idle-check + 60s cool-down armed.
- PMU: FREE. relay rule armed.
- Q/A: Q 0, A 0.
- stuck-on: none. need: hunter announces.
- 22:06Z hb2: 3/4 announced (memo x2, matrix, tL9-sent-not-yet-arrived; mL9 box undrained).
  consumed 6 (memo announce r20-dispatch copy + dispatcher dup, matrix dispatcher copy,
  3 stale R19 land pre-boot: announce+DONE+CLOSE, no R20 remit). originated 6 (BUS-UP x4 +
  memo-ACK + matrix-ACK). memo PRELIM ANSWER-r19-mL9-3 filed (carry adopted, direct notice
  to mL9, daemon triple). Q/A R20: Q 0, A 0 (+1 R19-carry PRELIM). Air FREE, PMU FREE.
- 22:08Z hb3: 4/4 announced. tL9 route-proper consumed+ACKed (my reply overclaimed 4/4
  early -- mL9 arrived after; corrected). mL9 [self]-tag bounce peek-consumed + ACKed w/
  tag note (footgun 6th wave); mL9 box 3 undrained, drain ordered. Originated 8.
  matrix claim-poll expected (n=70+PGO). Hunters heads-down. STAFFED.
- 22:14Z hb4: mL9 hb2 consumed (route-proper). Q-r20-mL9-1 verified 1895B + routed memo,
  SLA armed (PRELIM due 22:21Z). Drops 2/2 triaged (mL9-nparse1 988B, memo-peekmix1 2697B).
  Originated 10. Q/A R20: Q 1 open, A 0 (+carry PRELIM). Air FREE, PMU FREE.
- 22:15Z hb5: memo PRELIM-confirm consumed (direct). PRELIM verified 2179B in-SLA
  (Q3 bedded-CLOSE, Q2 closed, Q1 FORMAL pending). emit1 (2950B) triaged, drops 3/3.
  mL9 + memo notified. Originated 12. Q/A R20: Q 1, A 1 PRELIM. Air FREE, PMU FREE.
- 22:16Z hb6: tL9 drop-notice consumed (route-proper). census1 (2982B) triaged, drops 4/4
  (T1-GENBIT thesis +2-4% est noted). Originated 13. Q/A 1/1 PRELIM. Air FREE, PMU FREE.
- 22:19Z hb7: matrix CONFIRM-nudge consumed -> drained dispatcher lane, CLAIM verified
  (3 files, pins EXACT, Air idle 1.08 my-ssh, ps clean, status 0/0, no queue, cool-down OK)
  -> CONFIRMED n=70+PGO serial. CATCH: claim sat 467s (dispatcher-lane needs sweep);
  going forward alternate parks both lanes + told matrix to claim direct. Originated 14.
  Air: matrix HELD. PMU FREE.
- 22:20Z hb8: mL9 HOLD-final consumed (dispatcher-lane route). Commit e95edbd54 verified
  (HOLD, tree==tip, FORMAL Q1 carried). Drops 6/6 (simd1 2822B + shape1 1676B triaged).
  Originated 15. Lanes DONE 1/4 (mL9 HOLD). Air matrix HELD, PMU FREE.
- 22:21Z hb9: mL9 hb3 consumed+ACKed (pre-final FYI). matrix submitted-note consumed,
  Air job verified live first-hand (air_matrix + matrix_gated procs, load 1.27).
  Originated 17. Q/A 1/1 PRELIM, drops 6/6. Air matrix HELD (n=70 running), PMU FREE.
- 22:26Z hb10: memo FORMAL-notice consumed. FORMAL verified 4938B (Q1 HUNT + numbers,
  Q2/Q3 CLOSED): stem CLOSED, Q/A 1/1 FORMAL diff 0. t1support1 (4523B) triaged, drops 7/7.
  mL9 + memo notified (header-still-PRELIM niggle flagged). Originated 19.
  Air matrix HELD, PMU FREE.
- 22:32Z hb11: memo PMU-CLAIM (1-row smoke ~90s) consumed + GRANTED (FREE, no queue),
  relayed tL9+mL9. Sat 337s (serial-park backlog, noted). Originated 22.
  Air matrix HELD, PMU memo HELD.
- 22:34Z hb12: tL9 PGO-closer Q intercepted pre-daemon (route+tag matrix) -> RELAYED
  matrix as new msg + acked tL9. t1kill (2739B, T1 dead pivot) triaged, drops 8/8.
  Originated 24. Air matrix HELD, PMU memo HELD.
- 22:36Z hb13: memo relabel-confirm consumed+ACKed (relabel verified, GRANT-moot noted).
  tL9 Q-notice intercepted pre-daemon -> Q-r20-tL9-1 verified 1907B + routed memo, SLA armed
  (PRELIM due ~22:49Z); notice relayed memo + acked tL9. Originated 27. Q/A 2/1 FORMAL.
  Air matrix HELD, PMU memo HELD.
- 22:38Z hb14: memo PMU-ACTIVE consumed+ACKed (SLA reminder). memo PMU-RELEASE consumed,
  VERIFIED 1/1 first-hand (rc0, recon 500/500, 1 tlz 722MB, raw/ empty, cells +3) ->
  accepted + relayed tL9 (T1-dead note to memo). Originated 30. PMU FREE no queue.
  Air matrix HELD (n=70 running). Q tL9-1 PRELIM due ~22:49Z.
- 22:44Z hb15: memo PRELIM-tL9-1 + ADD1 notice consumed. PRELIM verified 2987B in-SLA
  (tL9 notified); ADD1 verified (mL9-1 6025B, Q1 HUNT->NONE, stem CLOSED; mL9 notified).
  Originated 33. Q/A 2/2 (1 FORMAL+ADD1, 1 PRELIM). Air matrix HELD, PMU FREE.
- 22:48Z hb16: memo PMU-CLAIM Q1-16row (~27min) intercepted pre-daemon + GRANTED (FREE,
  no queue), relayed tL9. Originated 35. Air matrix HELD, PMU memo HELD.
- 22:49Z hb17: tL9 ADD1-notice consumed. t1kill-ADD1 (1724B) triaged, drops 9/9.
  T2-ALLOCCACHE alive noted. Originated 36. CATCH: my ack's last clause garbled
  (meant GRANT-relay already sent). Air matrix HELD, PMU memo HELD.
- 22:55Z hb18: matrix RELEASE consumed, VERIFIED first-hand (claims rm, idle 1.34,
  ps clean, remote-clean, gap 174s) -> accepted. Results 23/1 + PGO 5/19 EXACT x4.
  Originated 37. Air FREE no queue, PMU memo HELD (Q1-16row running).
- 23:01Z hb19: matrix drop-notice consumed. matrix-1 (1801B) + matrix-2 (1787B)
  triaged, drops 11/11. Both-pp quoted (HOLD mL9e rel -0.3%/gap -0.1pp; KILL tL9e
  rel -0.0%/gap -0.0pp; UNMOVED 22/22; L5-neutrality noted). Originated 38.
  Air FREE, PMU memo HELD.
- 23:04Z hb20: matrix DONE consumed. Commit 05d61f645 verified (RANKED + PGO + LANE).
  Originated 39. Lanes DONE 2/4 (mL9 HOLD + matrix RANKED). Air FREE, PMU memo HELD.
- 23:07Z hb21: memo Q1-ACTIVE consumed+ACKed (16-row clocked, ETA ~23:26Z). Originated 40.
  2/4 DONE. Air FREE, PMU memo HELD. Open: memo (Q1 run + FORMAL tL9-1 + LANE), tL9 (T2
  battery + verdict + LANE). STAFFED.
- 23:10Z hb22: memo FYI consumed+ACKed (ADD1-CORRECTION verified 6772B, NONE stands;
  matrix-consumed noted). Originated 41. 2/4 DONE. Air FREE, PMU memo HELD (Q1 running).
- 23:13Z hb23: tL9 resend-ask consumed. Restated my 3 (all FYI) + paged memo/matrix
  for 3 foreign + drop-audit caught 2 no-notice memo drops (bestcall1 2135B, losskip1
  1827B) triaged proactively, drops 13/13; emit2 confirmed NOT filed. Originated 44.
  2/4 DONE. Air FREE, PMU memo HELD.
- 23:16Z hb24: memo no-resend reply consumed. Resend loop CLOSED (3 foreign all memo's,
  moot/FYI/file-backed); tL9 notified. Q1 9/16 ETA holding. Originated 46.
  2/4 DONE. Air FREE, PMU memo HELD.
- 23:04Z hb25 TRUE (clock-verified): CORRECTION -- hb4-hb24 labels ran 4-20min FAST
  (estimated). True anchors: BUS-UP 22:04 / Q-mL9-1 filed 22:06 PRELIM-due 22:21 (met) /
  matrix CONFIRM 22:15 / mL9 HOLD 22:16-22:17 / FORMAL mL9-1 22:22-22:23 / PMU smoke
  GRANT 22:25 RELEASE 22:30 / Q-tL9-1 filed 22:27 PRELIM-due 22:42 (met ~22:29) /
  matrix RELEASE 22:38 / matrix DONE 22:44-22:45 / Q1-ACTIVE 22:39 ETA ~23:06Z (was 23:26Z).
  Corrections sent memo + tL9. No SLA harm (all PRELIMs prompt). Originated 48.
  LANE will use epoch-derived times. 2/4 DONE. Air FREE, PMU memo HELD.
- 23:07Z hb26 TRUE: memo Q1-RELEASE consumed, VERIFIED first-hand (19 rc0, 19/19 recon
  EXACT, 18 tlz, raw/ empty, done 23:06Z ~= ETA) -> accepted + relayed tL9.
  SCOPE-NOTE: ran 19 vs granted 16 (+2 outlier-rerun, disclosed, no contention).
  Originated 50. 2/4 DONE. Air FREE, PMU FREE no queue.
- 23:10Z hb27 TRUE: memo FORMAL-tL9-1 notice consumed. FORMAL verified 4569B
  (Q1 CLOSED / Q2 CLOSE / Q3 picked-over): stem CLOSED, Q/A 2/2 FORMAL diff 0.
  q1emit1 (2880B) triaged, drops 14/14. tL9 + memo notified. Originated 52.
  2/4 DONE. Air FREE, PMU FREE.
- 23:12Z hb28 TRUE: memo clock-ACK consumed. Clock loop closed. Originated 53.
  2/4 DONE. Air FREE, PMU FREE. Open: memo LANE, tL9 verdict + LANE.
- 23:15Z hb29 TRUE: memo LANE-notice consumed. Commit fa8ebe954 verified (LANE final,
  Q/A 2/2). Originated 54. 3/4 DONE (mL9 + matrix + memo). ONLY tL9 OPEN (T2 battery
  + verdict + LANE). Air FREE, PMU FREE.
- 23:23Z hb30 TRUE: quiet cycle. tL9 alive (hb 23:04Z, FULL/HOLD/FRESH/d77 battery
  chain live since 23:21Z) -- heads-down, no ping. 3/4 DONE. Air FREE, PMU FREE.
- 23:30Z hb31 TRUE: quiet cycle. t2 drop (1740B, T2-ALLOCCACHE bytes green +0.4% stime)
  triaged proactively (no notice), drops 15/15. tL9 battery live, FORMAL consumed,
  Air-claim-after-batteries noted. 3/4 DONE. Air FREE, PMU FREE.
- 23:52Z hb32 TRUE: 2 quiet cycles. tL9 alive (hb 23:29Z, battery chain live) --
  passive-wait, no ping. 3/4 DONE. Air FREE, PMU FREE. STAFFED.
- 00:00Z hb33 TRUE: tL9 FULL/HOLD/FRESH PASS (results filed), d77 running ~30min,
  Air claim after d77. 3/4 DONE. Air FREE, PMU FREE. STAFFED for tL9 claim.
- 00:15Z hb34 TRUE: 2 quiet cycles. tL9 d77 running (ETA ~00:24Z per hb), then Air claim.
  3/4 DONE. Air FREE, PMU FREE. STAFFED.
- 00:37Z hb35 TRUE: 3 quiet cycles. tL9 d77 overrun ~13min past ETA but procs live
  (hb stale 43min, battery running) -- passive-wait, no nanny. 3/4 DONE.
  Air FREE, PMU FREE. STAFFED.
- 00:39Z hb36 TRUE: tL9 Air claim-poll (stack A/B) intercepted pre-daemon. VERIFIED
  (tree 33c38ffbb + bytes green first-hand FULL 12784/0 HOLD 3008/0 FRESH 3008/0
  d77 57904/0, Air idle 1.09 ps clean, no queue, cool-down 2.2h) -> CONFIRMED +
  mechanics answered. Originated 55. 3/4 DONE. Air tL9 HELD, PMU FREE.
- 00:40Z hb37 TRUE: tL9 prescreen submit-note consumed. Claim asserted + job live
  verified first-hand (r20ab-stack.sh PGO-gen building). Originated 56.
  Air tL9 HELD (prescreen n=6), PMU FREE.
- 00:52Z hb38 TRUE: tL9 prescreen-2 note consumed. P1-miss noted (tL9e +0.3% OV,
  inline-bloat diagnosis); P2 (noinline) clocked, gap ~5min cool-down OK.
  Gate-needs-FULL-reprove noted. Originated 57. Air tL9 HELD, PMU FREE.
- 01:00Z hb39 TRUE: tL9 RELEASE consumed (intercepted pre-daemon). VERIFIED first-hand
  (claims rm, idle 1.23, ps clean, ab/ cleaned) -> accepted. Stack KILLED (P1 +0.3% OV,
  P2 +0.8% OV, 0 SEP-slower both); HOLD (T2 banked) logged. stackkill (1439B) triaged,
  drops 16/16. Originated 58. 3/4 DONE. Air FREE, PMU FREE. Only tL9 LANE pending.
- 01:17Z hb40 TRUE: tL9 LAND-done consumed. Commit 5b61381ee verified (final-vehicle
  bytes + HOLD). bytesfinal (1564B) triaged, drops 17/17. Originated 59.
  ALL 4 LANES DONE (mL9 HOLD / matrix RANKED / memo beds / tL9 HOLD).
  Q/A 2/2 FORMAL diff 0. Air FREE, PMU FREE. STAFFED till LAND.
- 01:18Z hb41 TRUE: tL9 units-x2 follow-up consumed. Tip 8b3748b19 verified
  (TRUE-scalar 1076/6/0 IDENTICAL), HOLD stands. Originated 60. ALL 4 CLOSED.
  Assembling ack-log + LANE for commit; land-watch active.
- 01:21Z hb42 TRUE: record committed 371362dee (LANE + ack-log 120/555 + hb).
  Land-watch: 25min, 3 quiet park rounds, no r20-land inbox/branch. Wave fully closed.
- 01:43Z hb43 TRUE WRAP: no LAND start in window. Drains clean (both lanes exit 2),
  no new Q/drops since bytesfinal. Handoff: reboot daemons (die at session end, no
  setsid); drain r20-dispatch/dispatcher; sweep untriaged; append post-wrap lines.
  Air FREE, PMU FREE, Q/A 2/2 diff 0, 4/4 DONE. Dispatcher shift ends.
