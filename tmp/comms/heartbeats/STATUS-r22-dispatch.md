# STATUS-r22-dispatch — wave dispatcher heartbeat
BUS-UP 2026-10-04T01:28-EDT (r22-dispatch, lanes/r22-dispatch, base 2c5fc993f)
- ts: 2026-10-04T01:28-EDT (BUS-UP x4)
- doing: all 4 hunters announced PRE-BOOT (tL9/matrix/mL9/memo, 5 msgs: memo x2 dup).
  drained + triaged pre-boot (no self-bounce). daemons live (ackd 42762 --no-backfill +
  dispatch 42824, logs NVME waves/r22-dispatch/logs/). selftest A/B/C PASS sub-1s,
  Part-D watch.sh FAIL known-env (R21 same). BUS-UP x4 tripled sub-1s (ack-replies folded in).
  Air CONFIRM holder=r22-matrix (claims verified 01:28, idle accepted, RUN-START/STOP +
  RELEASE protocol set). PMU CONFIRM holder=r22-tL9 (recovered from self-bounce m1791091731).
  drops: 2 (pgoflip1 2437B live-acked + memo notice consumed; mblk1 1515B pre-boot backfilled,
  tL9 notice pending ask). Q/A 0/0. 5 msgs routed->memo 1713/1714 (senders unlogged, memo consumed).
- need: matrix RUN-START n70; tL9 PMU-RELEASE + mblk1 notice; mL9/memo traffic; Q SLA watch
- ruled: Air holder=matrix (n70 then PGO, 60s+ gap). PMU holder=tL9 (short window). Queue: tL9/mL9 unqueued (no-claim-until->=5 rule), memo NONE.
- ts: 2026-10-04T01:31-EDT (tL9 PMU-resend + mblk1 notice)
- doing: tL9 PMU claim-poll resent untagged -> dup-confirmed (holder stands, proceed).
  mblk1 DROP-notice consumed (FINAL both-killed, (a) closed, PMU starting) -> logged + acked, no relay.
  sweep: Q 0 new, drops 2 known, answers 0 new, Air claims matrix-only. parked.
- need: matrix RUN-START n70; tL9 PMU-RELEASE; mL9/memo traffic
- ts: 2026-10-04T01:31-EDT (matrix RUN-START)
- doing: matrix RUN-START n70 pid3749 05:30:04Z (~620s window) logged + acked. Air busy to ~05:40Z.
  cool-down clock armed for PGO gap. parked long.
- need: matrix RUN-STOP + PGO window; tL9 PMU-RELEASE; Q/drops watch
- ts: 2026-10-04T01:37-EDT (Q-r22-mL9-1 + 3 drops + resend)
- doing: drained 6 (memo interpose1 notice + BOOT-confirm, mL9 RESEND-REQ + repclimb1 notice +
  Q-notice, memo memset1 notice). drops verified main (interpose1 1896B, repclimb1 3400B,
  memset1 1928B, all live-acked). repclimb1 claims drop-1 flips SEP 0-slower (logged, land gates).
  Q-r22-mL9-1 (3106B, 01:34, 4Qs PGO-flip) live-acked; memo has direct notice, no relay;
  PRELIM SLA ~01:49. BUS-UP verbatim-resent to mL9 + queue update. memo BOOT acked + SLA nudge.
  memo hunter-direct notices flowing (no relay needed). drops 5, Q/A 1/0. parked.
- need: memo PRELIM (~01:49); matrix RUN-STOP (~05:40Z); tL9 PMU-RELEASE
- ts: 2026-10-04T01:40-EDT (FORMAL done + PMU free)
- doing: tL9 PMU-RELEASE consumed (PMU FREE) + prof1 drop verified (1889B live-acked) logged.
  memo PRELIM (in-SLA 01:38 vs 01:49 due) + FORMAL notices consumed; ANSWER 7251B verified;
  mL9 direct-notified both, no relay. Q/A 1/1 FORMAL. drops 6 (memo 3, tL9 2, mL9 1).
  tL9 Q-memo intent noted. parked (matrix window to ~05:40Z).
- need: matrix RUN-STOP + PGO; tL9 Q?; mL9 stack progress
- ts: 2026-10-04T01:44-EDT (n70 STOP + tL9 Q cycle)
- doing: matrix RUN-STOP n70 exit 0 ~05:42:34Z logged + acked; PGO floor >=05:43:34Z set.
  tL9 Q cycle found via memo PRELIM notice (no dispatcher Q-notice from tL9; memo direct engaged,
  no relay): Q 1535B 01:39 live-acked, PRELIM 2124B 01:40 in-SLA, tL9 direct-notified.
  Q/A 2/2 (mL9 FORMAL + tL9 PRELIM). parked.
- need: matrix PGO window + RELEASE; memo FORMAL tL9-1; hunter stacks
- ts: 2026-10-04T01:48-EDT (PGO done, Q/A 2/1.5)
- doing: PGO RUN-START 05:44:03Z (gap 89s OK) + RUN-STOP exit 0 ~05:47:21Z, both logged + acked.
  cool-downs clean. sweep: Q 2 known, drops 6 known, tL9 answer still PRELIM (FORMAL pending).
  Q/A 2/1.5 (mL9 FORMAL + tL9 PRELIM). parked.
- need: matrix RELEASE; memo FORMAL tL9-1; hunter stacks/DONEs
- ts: 2026-10-04T01:49-EDT (Air FREE)
- doing: matrix RELEASE consumed (n70 618s + PGO gap 221s, exit 0 x2, claims rm verified,
  remote-clean noted). serial: 1 holder, 0 contention, 0 cool-down violations. Air FREE
  broadcast to tL9/mL9 (both unqueued). parked.
- need: memo FORMAL tL9-1; hunter stacks/DONEs; LAND start
- ts: 2026-10-04T01:50-EDT (matrix drops)
- doing: matrix 2-drop notice consumed (matrix-1 1868B + matrix-2-pgo 2076B, both live-acked).
  no relay (peer FYIs). drops 8 (memo 3, tL9 2, mL9 1, matrix 2). parked.
- need: matrix DONE; memo FORMAL tL9-1; tL9/mL9 stacks; LAND start
- ts: 2026-10-04T01:51-EDT (matrix DONE + mL9 Q2)
- doing: matrix DONE RANKED verified (8429d258d on lanes/r22-matrix) + acked.
  mL9 micro23/Q2 notice consumed (drop 1920B + Q 1291B 01:50, both live-acked);
  memo direct-notified, no relay. PRELIM SLA ~02:05. drops 9, Q/A 3/1.5. parked.
- need: memo PRELIM mL9-2 (~02:05) + FORMAL tL9-1; tL9/mL9 stacks; LAND start
- ts: 2026-10-04T01:57-EDT (Q/A 3/3 prelims)
- doing: memo PRELIM mL9-2 notice consumed (2574B filed ~01:55 vs 02:05 due, in-SLA;
  mL9 direct-notified, no relay). Q/A 3/3 (mL9-1 FORMAL, tL9-1 + mL9-2 PRELIM).
  tL9-1 FORMAL beds running. parked.
- need: memo FORMALs (tL9-1, mL9-2); tL9/mL9 stacks; LAND start
- ts: 2026-10-04T02:02-EDT (Q/A 3/3 FORMAL)
- doing: memo FORMAL x2 notice consumed (tL9-1 4911B + mL9-2 4231B, FORMAL sections verified;
  title headers stale-PRELIM, flip FYI'd). hunters direct-notified, no relay. Q/A 3/3 FORMAL
  diff 0. drops 9. Air/PMU FREE. parked.
- need: tL9/mL9 stacks + DONEs; memo WRAP; LAND start
- ts: 2026-10-04T02:07-EDT (drops 10, headers flipped)
- doing: mL9 repclimb2 notice consumed (1674B live-acked; M23 FULL running, no claim yet).
  memo title-nit fix verified (3/3 FORMAL headers). drops 10 (memo 3, tL9 2, mL9 3, matrix 2).
  Q/A 3/3 FORMAL. parked.
- ts: 2026-10-04T02:13-EDT (nanny closed)
- doing: tL9 dark 30min -> nanny ping -> status reply (stack 07700a11 B1+P2+M3, warn0 EXACT,
  gates next then PGO-train + Air prescreen claim). nanny closed + acked. Air-FREE-on-claim
  restated. parked.
- need: tL9/mL9 Air claims? + DONEs; memo WRAP; LAND start
- ts: 2026-10-04T02:21-EDT (memo WRAP, late-Q armed)
- doing: memo WRAP verified (39d3179fc, hb5 handoff read) + acked. Q/A 3/3 FORMAL diff 0.
  late-Q risk ARMED (I hold inbox till LAND, poll queries/+inbox; PRELIM SLA = land call).
  hunters pre-Air (mL9 FULL, tL9 stack gating). tL9 07700a11 unverifiable in main repo
  (worktree-local/planned; land verifies). parked.
- need: tL9/mL9 Air claims + DONEs; LAND start
- ts: 2026-10-04T02:36-EDT (quiet, both pre-Air)
- doing: quiet window (lanes empty, no new Q/drops/answers/claims). tL9 hb5: tiers running
  frozen 07700a11, Air staged, claim after bytes green. mL9 inbox drained (alive, M23 FULL).
  Air-race noted (first-staged claims); serial protocol ready. parked.
- need: first Air claim-poll (tL9 or mL9); DONEs; LAND start
- ts: 2026-10-04T02:38-EDT (Air holder=mL9)
- doing: mL9 claim-poll (M23+PGO+T2D n=6) -> claims verified (3 files 02:34, idle 1.19,
  cooldown >40min) -> CONFIRM holder=r22-mL9. tL9 FYI'd queue-2nd (hold till RELEASE).
  Air busy. parked.
- need: mL9 RUN-START/STOP + RELEASE; tL9 claim after; DONEs; LAND start
- ts: 2026-10-04T02:39-EDT (mL9 prescreen running)
- doing: mL9 RUN-START pid12519 @02:35 logged + acked. ordering note sent (submit ~02:35
  preceded CONFIRM ~02:38; no harm, sole claim). Air busy. parked.
- need: mL9 RUN-STOP + RELEASE; tL9 claim after; DONEs; LAND start
- ts: 2026-10-04T02:46-EDT (Air FREE again)
- doing: mL9 RUN-STOP + RELEASE consumed (exit 0, claims rm verified, abstack1 remote-rm,
  staged sources remain noted-inert; result +0.0 OV logged). serial: 2 holders, 0 contention.
  Air FREE broadcast (tL9 now clear, first-poll-wins vs mL9 re-claim). parked.
- need: next Air claim (tL9 stack or mL9 M23-solo); DONEs; LAND start
- ts: 2026-10-04T02:48-EDT (Air holder=mL9 D1)
- doing: mL9 stack1 drop verified (2386B live-acked) + logged. mL9 D1 claim-poll ->
  claims verified (3 files 02:45, sole) -> CONFIRM holder=r22-mL9 (visible-await honored).
  drops 11. Air busy. parked.
- need: mL9 D1 RUN-STOP + RELEASE; tL9 claim after; DONEs; LAND start
- ts: 2026-10-04T02:56-EDT (Air FREE x3)
- doing: mL9 D1 STOP+RELEASE consumed (exit 0, claims rm verified; M23 +0.4 lives / T2D -4
  guilty logged; push-mirror inert noted, final-clean expected). serial: 3 holders, 0 contention.
  Air FREE broadcast (tL9 clear). parked.
- need: tL9 Air claim?; tL9/mL9 DONEs; LAND start
- ts: 2026-10-04T02:59-EDT (queue: tL9 next)
- doing: mL9 yields Air to tL9 (ship-shot first; D2 after +60s) -> queue logged + both FYI'd.
  Air FREE. parked.
- need: tL9 Air claim; mL9 D2 after; DONEs; LAND start
- ts: 2026-10-04T03:27-EDT (nanny tL9 #2)
- doing: tL9 hb 35min stale -> nanny ping with D1-verdict FYI (M23 lives/T2D guilty clears
  their vehicle per hb5 logic) + priority restate. mL9 hb fresh (03:19). parked.
- need: tL9 signs of life + claim; mL9 D2 after; DONEs; LAND start
- ts: 2026-10-04T03:33-EDT (nanny #2 closed)
- doing: tL9 hb7 fresh (HOLD/FRESH PASS, d77 last gate, D1 consumed, yield accepted;
  next DROP-stack1 + claim-poll). nanny #2 closed. parked.
- need: tL9 DROP-stack1 + claim; mL9 D2 after; DONEs; LAND start
- ts: 2026-10-04T04:13-EDT (nanny tL9 #3)
- doing: tL9 hb 43min stale (d77 gate?) -> light nanny #3 (priority restated). mL9 waiting D2.
  parked.
- ts: 2026-10-04T04:28-EDT (tL9 dark 58min, box load 147)
- doing: tL9 dark 58min, nanny #3 unanswered. liveness probe: no worktree writes since 03:30,
  no NVME activity since 02:25. box load 147-161 (gates 10x slow). verdict: likely alive-but-slow
  on d77, not dead. nanny held. parked.
- ts: 2026-10-04T04:36-EDT (mL9 DONE, tL9 last live)
- doing: mL9 DONE HOLD verified (761b21270 on lanes/r22-mL9, port/src==base) + acked.
  D2 dropped (wrapped instead). standing: matrix DONE, memo WRAP, mL9 DONE, tL9 live.
  tL9 still dark (d77?). parked.
- need: tL9 signs of life + claim + DONE; LAND start
- ts: 2026-10-04T04:39-EDT (Air holder=tL9)
- doing: tL9 back (d77 PASS, dark explained) with stack1 DROP (3340B live-acked, bytes
  full-green) + claim-poll -> claims verified (2 files 04:38, sole) -> CONFIRM holder=r22-tL9.
  nannies closed. drops 12. Air busy. parked.
- need: tL9 RUN-STOP + RELEASE + DONE; LAND start
- ts: 2026-10-04T04:47-EDT (Air FREE idle, tL9 HOLD)
- doing: tL9 prescreen STOP+RELEASE consumed (exit 0, claims rm verified; +4.6 SEP below-bar
  => HOLD logged, no n=35). mL9 DONE means queue empty. serial final: 4 holders, 0 contention,
  0 cool-down violations. parked.
- need: tL9 DROP-verdict + DONE (done 04:48); LAND start
- ts: 2026-10-04T04:49-EDT (wave complete, holding for LAND)
- doing: tL9 verdict1 verified (2339B) + DONE HOLD verified (f468e4249) + acked.
  WAVE COMPLETE: matrix DONE + memo WRAP + mL9 DONE + tL9 DONE. Q/A 3/3 FORMAL, drops 13.
  LAND not started (no branch/inbox). holding bus per brief. parked.
- need: LAND start (r22-land announce)
- ts: 2026-10-04T05:25-EDT (wrap, LAND not started)
- doing: held 35min post-wave-complete, zero traffic. final sweep: lanes empty, no late Q,
  no new drops/answers, Air FREE. triples 144/144 (26 wrap-close stamps). ack-log 843 lines.
  LANE + ack-log + heartbeat committed on lanes/r22-dispatch. daemons live at wrap (die at
  session end; reboot per LANE handoff). LAND owns late-Q PRELIM SLA.
- need: LAND start (reboot daemons first)
