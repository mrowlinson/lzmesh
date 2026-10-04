# LANE-R24-DISPATCH — wave dispatcher log (r24-dispatch, lanes/r24-dispatch)

Shift: 2026-10-04 10:18–13:41 EDT (LAND not started at wrap; 4/4 hunters closed).
Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r24-dispatch/dispatcher/r24-matrix/r24-memo/r24-mL9/r24-tL5d).
Daemons: `ackd.py --run-secs 28800 --no-backfill` + `dispatch.py --run-secs 28800`
(logs NVME waves/r24-dispatch/logs/; runtime-managed bg, die at session end).
Base: add6cd20d (lane-4 tip, R23 land). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP first.
Selftest: A/B/C PASS sub-1s, Part-D COMMS-NEW FAIL known-env (R15/R22/R23 same).

## Counts

- msgs (recv/ack/triage triple): **98/98** — hunter 71, dispatcher-originated 26
  (4 BUS-UP + 3 Air CONFIRM + 1 PMU CONFIRM + 4 announce ack-replies + 2 nanny + 1 status ping +
  2 Q-SLA/cohort forwards + 1 relay + 1 witness + 1 gap-note + 1 breach + misc 5), parent 1 (Q3 REALERT).
  Manual stamps 41 (race-won direct pops + 3 owner-popped closes). Daemon triples 57.
  ack-log.jsonl: base 981 + R24 119 appended = 1100 (APPEND, no clobber).
- Q: 4 (tL5d-1 1069B + tL5d-2 977B + tL5d-3 1315B + mL9-1 4873B). Answers filed 4
  (PRELIM x2 + FORMAL x2 for Q1/Q2, all in-SLA). Q/A 4/2: Q3 tL5d + Q1 mL9 OPEN for LAND (memo wrapped).
- Drops: 17, all verified + live-acked — memo 3 (deccensus-L5 3352, plateau1 2348, pgoclose3 2043),
  tL5d 7 (census1 2182, prof1 2262, stack1 1989, verdict1 1681, verdict2 2294, pivot1 2002,
  shipverdict 1892), matrix 2 (1-matrix 2777, 2-pgo 2510), mL9 5 (huf1 2760, prereg1 2488,
  prereg2 1435, pre1 2619, pre0 2646).
- Q-files written by dispatcher: 0. Nanny pings: 2 (mL9 dark, both consumed post-boot).

## Latency (e2e send→ack, id-epoch method; Q/D via mtime)

- 0–1s: 94 | 1–2s: 0 | 2–5s: 0 | 5–15s: 2 | 15s+: 2
- Live ack<15s: **94/94 = 100%** (all sub-1s). 4 slow = pre-BOOT wait only:
  memo pre-boot x2 (~85s) + matrix pre-boot x2 (~13s), all tripled at boot.
- Q/D: 21/21 sub-0.05s (3 negative mtime races, same as prior waves).

## Air serial (claim-poll + idle-check + 60s cool-down; RELEASE tracking)

1. matrix 10:20–10:36: poll + 3 claims + idle first-hand (1.29, 0 bench, 27.0.1, ncpu8) → CONFIRM.
   n=70 RUN 619s exit 0 (23SEP/1OV, tL9d tip 818.33) → gap >180s → pgo RUN 78s exit 0
   (7SEP/17OV 0-slower; tL9d +8.4 SEP, tL5d NEW SEP +8.4; SHIP-CONFIRM 894.46 in band) →
   RELEASE verified (claims rm'd) + Air FREE first-hand.
2. tL5d 10:59–12:59: poll (no claims on file) → CONFIRM CONDITIONAL (file pre-submit; justified:
   Air FREE verified, zero contention). claims filed 11:00. prescreen n=14 x2 (code 0SEP/24OV
   tL5d +1.9 OV; pgo 5SEP/19OV tL5d +6.2 OV) → gate n=35 (msg-gap 13s accepted on analysis-idle,
   record note sent; verdict2 HOLD +6.3 OV std / +6.0 SEP drop-1, 0 slower) → pgoonly n=35 x2
   (gap ~35min stated; 8SEP/16OV flagship +8.2 SEP margin 9.56, SHIP-PATH LIVE; pgoiso 0/24) →
   laypad n=35 x2 (gap ~25min; LAYPAD-PASS laystd 0/24 + laypgo +8.6 SEP margin 12.41) →
   RELEASE verified (claims rm x3) + DONE SHIP eafa50123.
3. mL9 12:59–13:05: poll (tiers ALL green) queued NEXT → CONFIRM on tL5d RELEASE (idle 1.11,
   earliest-submit 13:00 = RELEASE+60s). claims atomic at CONFIRM (defer protocol, mL9's catch).
   B1 V1 +3.1 SEP RED → gap 60s+ → B1b V0 +4.9 BUT mL0e -2.5 PRIMARY = RED (0-slower) → HOLD,
   no B2 → RELEASE verified (claims rm x3) + Air FREE first-hand (1.26).
- Holders 3, conflicts 0, all cool-downs honored/audited. Air FREE, 0 R24 claims on file.

## PMU serial

- tL5d xctrace x2 (<10min window): poll → idle first-hand (no xctrace) → CONFIRM 10:26 →
  RELEASE 10:29, PMU FREE verified first-hand. memo PMU-yield noted, no contention. PMU FREE.

## Verdicts (hunter-stated; rel-uplift pts primary, gap-share where stated)

- tL5d SHIP pure-PGO: flagship +8.2 SEP rel (margin 9.56), 8SEP/16OV 0-slower; laypad +8.6 rel
  (margin 12.41). gap-share not stated by hunter. HOLD B1P2 banked (+6.3 OV std / +6.0 SEP drop-1).
- mL9 HOLD: B1 +3.1 SEP RED rel; B1b V0 +4.9 BUT mL0e -2.5 PRIMARY veto rel. ruling OWED land.
- matrix RANKED: n=70 23SEP/1OV; PGO 7SEP/17OV 0-slower; SHIP-CONFIRM tL9d in-band; HOLD reconfirm mL9e.
- memo pgoclose3 dual-convention: tL5d +6.2 OV rel / gap ~+3.0; tL9d R23 shipped +23.8/+11.3.

## Routing actions (substance)

1. 4/4 announces ack-replied (memo + matrix pre-boot dups bounced home per [self] tag; tL5d direct
   after BUS-UP instruction; mL9 50min late via wrong-bus footgun, welcomed back).
2. Memo 4x DROP notices bounced home x2 rounds (self-tag) → warned → tag dropped, untagged
   broadcast verified delivering home. Recipients covered via drops/ sweep throughout.
3. tL5d Q1+Q2: PRELIMs in-SLA + FORMALs, diff 0 at memo WRAP. Q3 + mL9-Q1 filed post-WRAP:
   forwarded to memo (silent) + parent REALERT (silent) → askers told proceed-on-proofs +
   land-gate (Q3 BREACH 10:55 confirmed; mL9 prereg2 land-gate WITNESSED pre-data, sha d777f418).
4. mL9 wrong-bus: worked worktree bus ~50min (4 invisible sends), mirrored Q1 + 2 drops + hb on
   main bus after nanny-1. Nanny-2 answered by ANNOUNCE.
5. Protocol refinement (mL9's catch, adopted): queued hunters file claims atomically at
   CONFIRM-time, never pre-CONFIRM (shared CLAIM-air-slot.md clobber).
6. Matrix DONE prompted by status ping (last lane out, active not dark).

## Catches

- macOS no setsid + session-bound daemons: LAND/successor MUST reboot (cmds below).
- tL5d pack-verify CORRECTION owned (diff -r never ran; recovery via clean unpack, sizes match).
- mL9 hb stale re Air-FREE (tL5d held); harmless, queue protocol held.
- Matrix→mL9 anchor serve + tL5d→matrix FYI (first self-bounce, retry delivered): hunter-direct,
  daemon-tripled, no action.

## Finals (all verified first-hand: branch tips + commits)

- memo WRAP bc44b461c (Q/A 2/2 FORMAL, 3 drops, port-zero-diff, handoff hb4).
- tL5d DONE SHIP eafa50123 (pure-PGO + HOLD B1P2, 7 drops, Q/A 3/2).
- mL9 DONE HOLD 6283d0f97 (4 commits, mL0e veto, 5 drops, Q-1 OPEN land-gate).
- matrix DONE 32d21846b (848 files, RANKED+PGO+bytes, 2 drops).

## Handoff (LAND pending at wrap)

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` +
  `python3 tmp/comms/dispatch.py --run-secs N` (logs NVME waves/r24-dispatch/logs/).
- LAND owns: Q-r24-tL5d-3 + Q-r24-mL9-1 OPEN; mL0e/L0 rulings (mL9 veto + tL9d-flag extension);
  tL5d SHIP land (pure-PGO +8.2, laypad PASS, bytes per shipverdict).
- Serials FREE (Air + PMU), 0 R24 claims, inboxes drained except memo-4 (wrapped) + mL9-0/matrix-0/tL5d-0.
