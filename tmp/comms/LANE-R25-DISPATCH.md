# LANE-R25-DISPATCH — wave dispatcher log (r25-dispatch, lanes/r25-dispatch)

Shift: 2026-10-04 15:03–17:5x EDT (LAND not started at wrap; 4/4 hunters closed).
Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r25-dispatch/dispatcher/r25-matrix/r25-memo/r25-mL9/r25-tL5d/r25-sidecar/orch).
Daemons: `ackd.py --run-secs 28800 --no-backfill` + `dispatch.py --run-secs 28800`
(logs NVME waves/r25-dispatch/logs/; runtime-managed bg, die at session end).
Base: 7b4e78291 (lane-4 tip, R24 land). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP first.
Selftest: A/B/C PASS sub-1s, Part-D watch.sh FAIL known-env (COMMS-NEW + MAILBOX-DROP, R15/R22-R24 same family).

## Counts

- msgs (recv/ack/triage triple): **144/144** — hunter 75, dispatcher-originated 63
  (4 BUS-UP + 3 CONFIRM + 8 witness/hold + 48 replies/pings/forwards), orch 1 (SILENCE directive), pre-wave r24-land 5 (prior-wave tail, consumed).
  Daemon triples 101, manual stamps 43 (30 dispatcher-consumed + 8 owner-race + 5 late-consumed; delivery verified first-hand for all).
  ack-log.jsonl: base 1105 + R25 176 appended = 1281 (APPEND, no clobber; 144 msg + 3 q + 29 drop; SELFTEST excluded per R24).
- Q: 3 (mL9-1 1653B, mL9-2 1762B land-gated, tL5d-1 1206B). Answers 8 (mL9-1 PRELIM 78s + FORMAL + ADD1 + ADD2; mL9-2 MEMO-OPINION; tL5d-1 sidecar FORMAL; r23-tL9d-1 LATE-FORMAL).
  Q/A closes: mL9-1 CLOSED, tL5d-1 CLOSED (via sidecar after memo PRELIM BREACH, proceed-on-proofs ruled). Q-mL9-2 OPEN-by-design, LAND-GATED-SILENT (record tmp/mailbox-watch/LAND-GATED-SILENT).
- Drops: **29**, all verified + live-acked — memo 9 (sep1 2984, mL0e1 2511, pgoclose4 1923, h3micro1 2043, r1mrig1 2558, p1valid1 1288, symspill1 1606, p2valid1 1291, buildmemset1 1826),
  mL9 12 (prereg1 1168, knob1 710, prereg2 1079, layS1 2272, dietS1 2028, prereg3 1217, pert1 1869, prereg4 885, pert2 1644, b1reg 2247, pre1 1753, pre2 1929),
  tL5d 6 (sym1 2441, scout1 1967, r1m1 1748, prereg1 1209, prereg2 1238, verdict1 1930),
  matrix 2 (1-matrix 2642, 2-pgo 2549).
- Witnesses (pre-data unless noted): mL9 prereg2 f2acae1b, v3 67c02ed7/a5cb065f, v4 16fd6ea2/397a7582, tL5d prereg1 601d2929 (all Air-bytes-zero first-hand);
  tL5d prereg2 761f2e77 + full-text f7fd900d + v2.1 5a82671c (pre-GATE/pre-laypad; post-P1 selection disclosed in-file L22/L5, accepted; full-text pre-submit margin 24s, accepted).
- Q-files written by dispatcher: 0. Nanny pings: 3 (memo PRELIM-SLA 1, matrix/tL5d status 2).

## Latency (e2e send→ack, id-epoch method; Q/D via mtime)

- 0–1s: 141 | 1–2s: 2 (1.005, 1.007) | 2–15s: 0 | 15s+: 1
- Live ack<15s: **143/143 = 100%**. 1 slow = pre-BOOT wait only (tL5d announce 79.6s, acked at first drain).
- Q/D: 32/32 within ±0.4s except 2 post-ack touches (prereg3 -37s, verdict1 -68s): prereg3 byte-identical to witness (1217B sha 67c02ed7, rewrite-same-bytes, harmless); verdict1 non-prereg drop, content as-filed, noted.

## Air serial (claim-poll + idle-check + 60s cool-down; RELEASE tracking)

1. matrix 15:37–15:58: GO (after own-bounce resend fix) → poll 0 claims + idle first-hand (1.10, 0 jobs, 27.0.1, ncpu8) → CONFIRM m1791142643 → claims x3 (3rd tmp/air-slot-r25-matrix.md located) →
   n=70 RUN 619s exit 0 (23SEP/1OV) → gap 302s → PGO RUN 78s exit 0 (6SEP/18OV 0-slower) → RELEASE verified (claims rm, Air 1.04/0jobs).
2. tL5d 16:05–16:30 continuous hold: GO → poll 0 + idle (1.32, 0 jobs, 27.0.1) → CONFIRM m1791144309 → P1 6-arm n=14 exit 0 (NEW +2.7 OV RED; B1 +8.0 uniform) →
   prereg2 witnessed pre-gate → G1 4-arm n=35 exit 0 (code +2.0 OV 0SEP / stack +3.3 OV 1SEP-nonflag → HOLD, no laypad; gap 327s + pre-submit filing 75s/24s verified first-hand; v2.1 laypad-shape locked, never used) → RELEASE verified (1.72/0jobs).
3. mL9 16:32–16:49 last: GO → poll 0 + idle (1.18, 0 jobs, 27.0.1) → CONFIRM m1791145980 → B1reg V0 n=35 exit 0 DOUBLE-RED → P1 n=14 exit 0 RED (KILLED) → P2a n=14 exit 0 RED (KILLED) → HOLD → RELEASE verified (1.01/0jobs).
   Gaps demanded exact-ts x2 (coarse "~20:39" refused) → ruled PASS 354s/233s (margins 5.9x/3.9x; fast-burn 25-53s lesson). Script-md5 rotation disclosed (LAND judges).
- Holders 3, conflicts 0, all cool-downs honored/audited. Air FREE, 0 R25 claims on file, queue EMPTY.

## PMU serial

- None requested, none held. Memo PMU-yield standing. PMU FREE (no contention all wave).

## Verdicts (hunter-stated; BOTH pp conventions quoted where stated)

- tL5d HOLD (G1 n=35): stack +3.3 rel-pts OV / gap-share +1.8pp; code +2.0 rel-pts OV / gap-share +1.1pp. 0 slower. Bar missed (need >=5 SEP flagship). P1: NEW +2.7 OV RED (gap-share not stated).
- mL9 HOLD (3 burns): B1reg mL9e +4.7 rel-pts SEP / gap-share +1.8pp (R25 anchor 296.91) DOUBLE-RED (vetos mL0e -2.8 + tL0e -1.5 SEP); P1 RED (KILLED); P2a RED 0/24 null (KILLED).
- matrix RANKED + PGO: n=70 23SEP/1OV, DIV 5d68b09c; SHIP-CONFIRM tL5d rel +0.2% / gap-share +0.1pp in-band; HOLD B1P2 +0.2%/+0.1pp UNMOVED; mL9 mixed +0.4%/+0.2pp RECONFIRM. PGO 6SEP/18OV 0-slower (16th straight); mL9e SEP→OV +4.2 on 0.04 noise; tL0e -1.1 SEP-slower flagged NOT-veto.
- memo levers: sep1/mL0e1/pgoclose4 + 6 beds (pp n/a, beds not verdicts).

## Routing actions (substance)

1. 4/4 announces + sidecar welcome ack-replied. BUS-UP x4 all tripled sub-1s.
2. Matrix GO own-bounced x2 → resend-to-lane fix (first-slot race protocol set: first GO takes slot; tL5d yielded cleanly).
3. Memo Q-tL5d-1 PRELIM BREACH 15:49 (memo dark since 15:32, nanny unanswered) → proceed-on-proofs ruled, Q land-gated → sidecar FORMAL closed it (breach resolved, memo/LAND debt cleared).
4. Orch SILENCE directive: Q-mL9-2 3rd REALERT = stale-noise → LAND-GATED-SILENT record + convention (state-count pin, no watch.sh edit: tracked + watcher pid 24297 long-lived) → confirmed m1791144427.
5. mL9/tL5d missing DROP notices (4 files) → discipline pinged; both complied after.
6. Matrix head-truncate footgun → full body resent.
7. Status pings to matrix/tL5d (30min quiet): matrix replied (ETA met), tL5d ping unanswered but active first-hand (tiers.log 17:35), no re-nudge.

## Catches

- macOS no setsid + session-bound daemons: LAND/successor MUST reboot (cmds below).
- wt empty-index scare = mid-checkout transient (all 5 wt fine, no action).
- mL9 coarse gap ts ("~20:39") forced exact-ts demand x2 → PASS 354s/233s.
- prereg3 post-ack touch (-37s): byte-identical rewrite, witness intact.
- tL5d/mL9/memo R25 drops mailbox-resident only (paths git-ignored); matrix drops on branch. LAND collects mailbox set with -f.
- mL9 B1reg script-md5 rotation (OUT-fix vs prereg pins, disclosed, pinned-at-burn): LAND judges prereg-compliance.

## Finals (all verified first-hand: branch tips + commits)

- memo WRAPPED 7e924de59 (4 commits, 9 drops, Q/A mL9-1 closed x4 + Q2 open-for-land by design; no DONE msg, dark since 15:32 — wrap posture accepted).
- tL5d DONE-HOLD a59e3b0c7 (4 commits, LANE + HOLD evidence + tiers x8 + units/smoke x2, 6 drops mailbox).
- mL9 DONE-HOLD f38d2ceeb (4 commits, LANE + Air evidence + bench.c reverted; d77 x6 + scalar tiers supplement PENDING, non-gating; gaps ruled PASS).
- matrix DONE 5ab4f3f04 (1 commit, 853 files, RANKED+PGO+bytes+LANE+2 drops).
- sidecar LANDED (ANSWER-r25-tL5d-1-FORMAL 1382B, R1m KEEP 48/48; no branch, memo top-up).

## Handoff (LAND pending at wrap)

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N` (logs NVME waves/r25-dispatch/logs/).
- LAND owns: Q-r25-mL9-2 OPEN (land-gated, silent, MEMO-OPINION on file); mL9 d77 supplement (re-check branch); mailbox drop set (29, -f collect; matrix 2 already on matrix branch — dedupe); mL9 script-rotation + tL5d v2 post-P1-selection calls; all-HOLD wave (tL5d/mL9 HOLD, matrix RANKED, memo beds).
- Serials FREE (Air + PMU), 0 R25 claims, inboxes drained, queue EMPTY.
