# LANE-R23-DISPATCH — wave dispatcher log (r23-dispatch, lanes/r23-dispatch)

Shift: 2026-10-04 05:49–08:32 EDT (LAND not started at wrap; 4/4 hunters DONE).
Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r23-dispatch/dispatcher/r23-matrix/r23-memo/r23-mL9/r23-tL9d).
Daemons: monitor-hosted `ackd.py --run-secs 28800 --no-backfill` + `dispatch.py --run-secs 28800`
(logs NVME waves/r23-dispatch/logs/; `&` bg rejected on this host, monitors used instead).
Base: 9a4c6fc0c (lane-4 tip). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP first.

## Counts

- msgs routed (recv/ack/triage triple): **113/113** — hunter 87, dispatcher-originated 23
  (4 BUS-UP + 4 announce ack-replies + 7 Air CONFIRMs + 1 PMU CONFIRM + 3 resend/rig answers +
  1 queue answer + 1 SLA nudge + 2 BREACH notices), parent 3 (web-auth x2 + REALERT).
  See ack-log.jsonl (130 lines: 113 msg + 2 Q + 15 drop).
- Q acks: 2 (both live). Drop acks: 15 (all live). Answers filed: 1 (memo PRELIM+FORMAL+ADD1
  for Q-mL9-1, in-SLA). Q/A 2/1: Q-r23-tL9d-1 OPEN (memo session ended; parent REALERT owns).
- Q-files written by dispatcher: 0. Nanny pings: 1 (tL9d PRELIM SLA nudge, then BREACH).
- Manual triage stamps: 23 (14 race-won direct pops + 9 owner-popped outbound closes).

## Latency (e2e send→ack, id-epoch method; Q/D via mtime)

- 0–1s: 128 | 1–2s: 2 | 2–5s: 0 | 5–15s: 0 | 15s+: 0
- ack<15s rate: **130/130 = 100%**. Slowest: m1791107384-35193 BUS-UP tL9d 1.01s.

## Air serial (claim-poll + idle-check + 60s cool-down; RELEASE tracking)

1. matrix n=70: claim-poll msg + 3 claim files + idle first-hand (1.29, 0 procs) → CONFIRM.
   RUN-START/STOP 619s exit 0 (23 SEP/1 OV) → PGO after >180s gap → RUN-STOP 78s
   (6 SEP/18 OV, 0 slower; drop-1 8/16) → RELEASE verified (claims rm'd).
2. mL9 pre1 n=6: claims filed, no poll msg → CONFIRM on filed claims (gap noted).
   SHORT +3.7 OV → RELEASE. pre2 n=6: claims sat 21min (no poll msg + my sweep gap,
   apology sent; fix: claims check every park) → CONFIRM → M2 KILLED +6.3 SEP → RELEASE.
   gate n=35: textbook poll → CONFIRM → HOLD double-short +4.4/+4.3 → RELEASE.
   T3 n=14: textbook poll → CONFIRM → KILLED (+4.5 OV, L5 collapse) → RELEASE.
3. tL9d prescreen n=14: textbook poll → CONFIRM → +21.2% SEP → continuous hold →
   gate n=35 poll → CONFIRM → +23.8% SEP → continuous hold → laypad n=35 poll →
   CONFIRM → 0/24 PASS → RELEASE verified + idle first-hand. Air FREE.
- Holders: 3 (matrix → mL9 x4 burns → tL9d x3 runs), 0 conflicts, all cool-downs honored.
- PMU: tL9d xctrace window CONFIRM (idle: no xctrace) → RELEASE. PMU FREE.

## Routing actions (substance)

1. 4/4 announces ack-replied (memo pre-boot x2 dup bounced home per subject-tag route;
   mL9 flagship; matrix A+B missions; tL9d blind — owner popped before read).
2. matrix resend-reqs x2 answered from dispatcher reads (climb1 FYI no-action; rig-align MOOT).
3. memo drop notices x3 (climb1/deccensus1/pgoclose2) + FORMAL notices: hunter-direct tripled.
4. mL9↔matrix battery-venue thread (base-vs-tree RESOLVED) tripled, no relay.
5. Q-r23-mL9-1 (2924B): memo PRELIM in-SLA + FORMAL + ADD1, diff 0. Q-r23-tL9d-1 (2563B):
   SLA breach (memo ended at WRAP, nudge unanswered) → asker told proceed-on-proofs +
   land-gate; parent REALERT seconded. OPEN for LAND.
6. Finals: memo WRAP 64a7d1907, mL9 DONE HOLD 5bdbf8301, tL9d DONE SHIP 9b2759b38
   (+23.8% SEP, laypad 0/24, bytes green), matrix DONE ceee553b1. 4/4.

## Catches

- `&` bg rejected (host policy) + macOS no setsid: daemons as monitors, die at session end.
  Handoff must reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` +
  `python3 tmp/comms/dispatch.py --run-secs N`.
- Heartbeat clock skew: wrote 02:xx EDT, real 05:xx/06:xx; fixed mid-shift, values stood.
  Early msgs quoted EDT numbers with Z suffix (harmless, noted, not respammed).
- mL9 claim-polls w/o msg x2 (pre1 + pre2-21min-sit): CONFIRMed on filed claims both times;
  poll-msg rule re-stated; later polls textbook.
- Selftest Part-D COMMS-NEW FAIL = known-env (R15/R22 same). A/B/C PASS sub-1s.
- Memo session ended at WRAP; late-Q handoff named successor/LAND poll, none staffed →
  Q-tL9d-1 OPEN. Parent REALERT owns memo side.

## Drops/answers read (dispatcher consumes none)

- Notices only: verdicts logged, beds never consumed. Drop bodies unread (hunter property).
- QUESTION-r23-mL9-1: READ (headers only, pre-reg+garnish). QUESTION-r23-tL9d-1: READ
  (headers only, D1/P4 concur + fresh families).

## Handoff (LAND)

- Reboot daemons (cmd above) to resume bus. Open: Q-r23-tL9d-1 (land-grade, asker
  proceeding solo); mL9 gate1 mL0e methodology flag; tL9d SHIP accept; d77 supplement
  iff mL9 filed pre-land. Air FREE, PMU FREE, 0 claims live (stale Oct-2 M1Y only).
- Unpopped at wrap: r23-memo 11 (dark since WRAP; LAND sweeps), all other R23 lanes 0.
- Wrap: 30min quiet post-4/4-DONE, no LAND branch/inbox. Bus handed off dark (monitors die
  at session end); LAND reboots daemons per cmd above.
