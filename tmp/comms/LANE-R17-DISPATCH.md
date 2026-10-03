# LANE-R17-DISPATCH — wave dispatcher log (r17-dispatch, lanes/r17-dispatch)

Shift: 2026-10-03 ~06:53–07:10Z (boot shift; wave live, hunters running). Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r17-dispatch/dispatcher/r17-mL9/r17-matrix/r17-memo/r17-tL9 + legacy).
Daemons: `ackd.py --run-secs 7200 --no-backfill` + `dispatch.py --run-secs 7200` (logs NVME waves/r17-dispatch/logs/).
Base: 5ec2d5d4d (lane-4 tip). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP before first announce.
ktrace baseline: 0 files (NVME logs/ktrace-baseline.txt) — heads the R17 ack-log section.

## Counts

- msgs routed (recv/ack/triage triple): **16/16** — hunter 7 (tL9 3, mL9 1, matrix 2, memo 2),
  dispatcher-originated 8 (4 BUS-UP + tL9 ack-reply + matrix CONFIRM + mL9 ack/BUS-UP-resend + memo ack-reply),
  stale 1 (R15 memo wave-done, dead lane, no reply). ack-log.jsonl 59 lines (41 base + 18 R17).
- Q acks: 1 (Q-r17-mL9-1, watcher stamp adopted, route memo). Drop acks: 1 (DROP-r17-tL9-shape1,
  watcher stamp adopted, route none). Answers filed: 1 (memo PRELIM Q+2min, main copy). Q/A diff 0.
- Q-files written by dispatcher: 0 (no STUCK).
- Nanny pings: 0 (all lanes live within minutes; memo dark only until its 02:58 announce).

## Latency distribution (e2e send→ack, id-epoch method; Q/drop via mtime)

- 0–1s: 17 | 1–2s: 1 | 2–5s: 0 | 5–15s: 0 | 15s+: 0
- ack<15s rate: **18/18 = 100%**.
- Slowest: m1791010574-25441-2959 (tL9 first announce, pre-BUS-UP) 1.984s. Q ack ~0s (mtime race -0.037).
- Manual triage stamps: 5 (tL9 dup, mL9 announce, memo announce, matrix CONFIRM orphan, stale R15;
  pop-race PAIR-ONLY each). Daemon triples: 11. Triples 18/18 after stamps.

## Routing actions (substance forwards)

1. tL9 announce x2 (TEXT-L9-FRESH live, PMU-first, no claim) → consumed + ack-replied (PMU tL9 active).
2. mL9 announce (union 0e5d9667 EXACT, Q filed) → consumed + ack-replied with BUS-UP RESEND
   (their BUS-UP copy arrived bodyless — second bodyless-delivery incident after R16 tL9).
3. matrix Air claim (claim files, idle 1.19) → CONFIRMED holder (air_matrix.sh + PGO serial);
   their m1791010601 bounced home via route tag — warned (send to r17-dispatch, no [self] tag).
4. matrix HOLD (pid 52952, ETA ~10min) → consumed, tripled by daemon.
5. tL9 drop-notice (DROP-r17-tL9-shape1, main 1263B) → consumed, no relay.
6. memo announce (PRELIM Q+2min inside SLA, PMU-yield) → consumed + ack-replied (yield confirmed).
7. memo PRELIM-notice → mL9 tripled by daemon, in mL9 box.
8. stale R15 memo wave-done → drained, logged, no reply.

## Serial state at wrap

- Air: matrix HOLDER (job live) > mL9 next-poll > tL9 unqueued. Memo local-only.
- PMU: tL9 active; memo 84 runs queued short-window, yields to claims. No contention.
- Open: matrix RELEASE (~10min window); mL9 Air poll after; memo FORMAL ADD1; tL9 fresh-mech hunt.

## Catches

- Selftest FAIL-then-PASS: part-D race vs live dispatch daemon on planted msg (1st run), clean 2nd.
- mL9 BUS-UP bodyless delivery (like R16 tL9 RESEND) → verbatim RESEND; consider sendmsg body-size/ack check.
- Matrix [self]-tag misroute bounced own msg home; confirmed via CLAIM files instead.
- macOS no setsid: daemons die at session end. Handoff must reboot.

## Handoff

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`.
- Next shift: drain r17-dispatch/dispatcher, sweep untriaged, append ack-log lines, nanny on silence >25min.
