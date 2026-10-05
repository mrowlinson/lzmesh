# LANE-R26-DISPATCH — wave dispatcher log (r26-dispatch, lanes/r26-dispatch) [PRELIMINARY]

Shift: 2026-10-04 19:53– (OPEN at hb12 21:49; hunters mid-flight).
Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r26-dispatch/dispatcher/r26-matrix/r26-memo/r26-mL9/r26-tL5d/r26-land/r26-sidecar/r26-flex1..10).
Daemons: `ackd.py --run-secs 28800 --no-backfill` + `dispatch.py --run-secs 28800`
(logs NVME waves/r26-dispatch/logs/; runtime-managed bg, die at session end).
Base: 3acc740e6 (lane-4 tip, R25 land). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP first.
Selftest: A/B/C PASS sub-1s, Part-D COMMS-NEW FAIL known-env (R15/R22-R25 same).

## Counts (at hb12)

- msgs tripled: ~72, 0 slow (>15s). dispatcher-originated ~35 (6 BUS-UP + 4 late BUS-UP batches
  + 6 announce ack-replies + 1 CONFIRM + 1 QUEUED + 2 witnesses + 1 Q-SLA forward + 1 nanny + 1 NANNY-2
  + 1 BREACH x2 recipients + 2 REALERT + 2 matrix pings/nudges + 3 resends/relays + flex acks ~10).
  Race-won manual triples: 8 (mL9 announce, flex1 announce, mL9 Q-forward redrop, flex1 notice,
  mL9 queue-req, tL5d witness-req, flex9 done, +1). Daemon triples: rest.
- Q: 1 (mL9-1 2569B). Answers: PRELIM (7914B, sidecar, LATE +45min) + FORMAL (7468B, sidecar own-numbers).
  Q/A 1/1, CLOSED 21:49. BREACH stood.
- Drops: 18 verified + live-acked — memo 3 (tipfrozen1 1086, erratum1 1830, h3probe1 2119),
  mL9 4 (rsvoid1 1622, prereg1 1569, pre1 1671, scanbed1 1332), tL5d 4 (d1 2009, d3 1561,
  prereg1 1366, +1), flex1 2 (tipverify1 1971, cellweights1 2551), flex5 1 (v0s1 4664),
  flex6 1 (recomp1 2820), flex7 1 (recomp2 2972), flex8 1 (pgohold1 2755),
  flex9 1 (garnish1 6638), flex10 1 (replay1 5708).
- Witnesses: 2 (mL9-prereg1 643a6ac4, tL5d-prereg1 0d50ad8c, both prospective-only PASS).
- Nanny pings: 3 (PRELIM due-3min, NANNY-2 memo-dark, +BREACH pair). REALERTs to orch: 2.

## Latency (at hb12)

- All triples sub-1s except 2x ~1.3s (daemon scheduling). Live ack<15s: 100%.
- No pre-boot backlog (r26 inboxes empty at BOOT).

## Air serial (at hb12)

- matrix HOLDS since 20:01 (CONFIRM 20:01; idle first-hand 1.15/0bench/27.0.1/ncpu8; claim on file).
  RUN-START n=70 20:05 → DONE remote 20:08 (23 SEPARATED/1 OVERLAP per cmp tail) → UNREPORTED
  101min at hb12 (ping 20:26 + NUDGE 20:53 + ping-2 21:33, all undrained; matrix alive-locally,
  scratch bytes/ 21:13, bus-quiet 104min).
- QUEUE: mL9 B-pre 2nd (claim CLAIM-r26-mL9-Bpre.md verified; CONFIRM after RELEASE+60s+idle).
- tL5d prereg witnessed, will queue 3rd.

## Lanes (at hb12)

- 16 live: memo/mL9/tL5d/matrix/land/sidecar(filed+EXITED)/flex1-10 (flex6/7/8/9 wrapped/quiet).
- memo DARK 112min (hb 19:57, 9 undrained, scratch dead 19:56; REALERT-2, restart recommended).
  Sidecar covered Q-1 fully; memo proactive beds stalled.
- mL9 gated (pre1, scanbed1, Q-1 ANSWERED → A-vehicle gate satisfied). tL5d D1+D3+prereg.
- matrix + land DONEs pending (wave success needs matrix committed + both flagships gated).

## Routing actions (substance, at hb12)

1. 6/6 core announces ack-replied (tL5d/mL9/matrix/memo/flex1 + land-hb; flex2-5/6/7/8/9/10/sidecar late-logged).
2. Matrix resend (BUS-UP truncation footgun) + tL5d resend x2 (same footgun); memo ordered to resend
   Re:hello-memo (pending, memo dark).
3. mL9 Q-forward routed to memo + SLA notice; PRELIM BREACH 20:17 declared (proceed-on-proofs);
   sidecar PRELIM recovery + FORMAL → Q-1 CLOSED 21:49.
4. flex1→flex3 overlap relay (cellweights1 vs claim part-2).
5. mL9 re-task-flex1 suggestion logged (flex1 already self-pivoted; no order sent).
6. Matrix oversight: remote DONE detected first-hand, 3 nudges; mL9 QUEUED 2nd.

## Catches (at hb12)

- macOS no setsid + session-bound daemons: LAND/successor MUST reboot (cmds in Handoff).
- Truncation footgun x2 (matrix, tL5d: `head` on waitmsg drain) — both owned + fixed.
- Memo dark whole wave after 19:57 (cause unknown; parent owns restart).
- Matrix alive-locally but bus-quiet 104min with done Air results (blocks mL9/tL5d burns).

## Handoff (if shift ends before wave end)

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` +
  `python3 tmp/comms/dispatch.py --run-secs N` (logs NVME waves/r26-dispatch/logs/).
- Air: matrix HOLDS (claim tmp/CLAIM-air-slot.md); mL9 QUEUED 2nd (CLAIM-r26-mL9-Bpre.md).
- Q-1 CLOSED (sidecar PRELIM+FORMAL). No LAND-GATED-SILENT entries needed yet.
- [FINALIZE at wrap: totals, finals, ack-log append]
