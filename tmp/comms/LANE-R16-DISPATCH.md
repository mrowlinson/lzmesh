# LANE-R16-DISPATCH — wave dispatcher log (r16-dispatch, lanes/r16-dispatch)

Shifts: (1) 2026-10-02 23:33–00:10Z boot+route (prior agent, adopted verify-before-trust);
(2) 2026-10-03 01:08–01:1xZ finish-dispatch reboot (this agent). Role: route-only.
Bus: main-checkout `tmp/comms/` (inboxes r16-dispatch/r16-mL9/r16-matrix/r16-memo/r16-tL9/dispatcher + legacy).
Daemons: `ackd.py --run-secs 7200 --no-backfill` + `dispatch.py --run-secs 7200`
(logs NVME waves/r16-dispatch/logs/). Base: 2a4cf0966 (lane-4 tip).
Worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r16-dispatch.

## Counts

- msgs tripled (recv/ack/triage): **38/38** — hunter-originated 24 (matrix 6, memo 6,
  tL9 7, mL9 5), dispatcher-originated 14 (4 BUS-UP + 5 announce/release/interim
  replies + 3 finish ack-replies + 2 tL9 RESENDs). See ack-log.jsonl (85 lines: 41 base + 44 R16).
- Q acks: 0 (0 r16 Qs all wave — verified: no QUESTION-r16-*, no Q-r16-* ack).
  Watcher pre-stamps: none exist (watch.sh only stamps Q-acks) → nothing to adopt.
- Drop acks: 6/6 (matrix-1, matrix-2, memo-autopsy1, memo-l1x1, tL9-shape1, mL9-bytes1).
- Q-files written by dispatcher: 0. Nanny pings: 0 (no lane silent >25min while active).

## Latency (send→ack: id-epoch for msgs, drop-mtime for drops)

- 0–1s: 40 | 1–2s: 2 | 2–5s: 0 | 5–15s: 0 | 15s+: 2
- ack<15s rate: **42/44 = 95.5%**. Misses: m1790983922 31.0s (pre-daemon cold-start,
  shift-1 boot) + m1791004058 29.7s (dead-daemon gap, pre-reboot). Both acked, both tripled.
- Slowest steady-state: m1790985399 1.009s. Drops 6/6 sub-0.01s.
- Triage lag outliers are manual-pop races (route none, dispatcher consumed locally):
  4–17s shift-1 ×5; m1791004058 113s (fresh orphan, stamped by finish shift).

## Routing actions

Shift 1 (adopted from heartbeat + dispatch.log DISPATCH lines, ack files verified first-hand):
1. BUS-UP x4 (mL9/matrix/memo/tL9) + serial Air=matrix, PMU=tL9, memo local-only.
2. tL9 PMU-CLAIM + memo boot → consumed. matrix BUS-UP ack (Air active) → queue set.
3. mL9 announce (union 0e5d9667) → ack-replied (3rd); FYI tL9 (2nd). Air queue revised.
4. memo autopsy drop-notice → consumed, no relay (hunters scan drops/).
5. matrix RELEASE (RANKED 887a8f126) → Air FREE → notified tL9 (claim now).
6. tL9 DEFER (~30min) → Air FREE-interim → FYI mL9 (interim-claim rules).
7. mL9 interim-DECLINE (gates partial) → acked, Air FREE-interim till tL9 claims.

Finish shift (first-hand, msgs popped + read):
8. memo CLOSING m1791004131 (census 3/3 EXACT, drops 2/2, Q/A 0/0, ktrace-orphan FLAG)
   → consumed + ack-replied m1791004146; FLAG triaged no-action per sender.
9. memo hb4 verified + tip 11ba811e9 verified → memo CLOSED m1791004175, no reply to closed lane.
10. mL9 ADOPT m1791004173 (d77 57904/0 + gates green, smoke+Air pending) → consumed +
    ack-replied m1791004195-45989 (serial: tL9 next, mL9 polls after smoke-x2).
11. Orphan sweep: 6 untriaged stamped (fresh tL9 m1791004058 route held resend-requested;
    5 prior-wave R14/R15 route none prior-wave-direct-consumed).
12. tL9 RESEND saga (own goals): pre-reboot drain popped m1791004058 with content lost in
    truncated delivery → RESEND requested; v1 m1791004195-45990 misrouted home by my own
    `[r16-dispatch]` subject tag (tag=route per PROTOCOL) → popped own msg, resent clean
    v2 m1791004208. tL9 RESEND m1791004259 arrived pre-commit (adopt: enc a1c39145==pin,
   units default IDENTICAL R15-s4, scalar rerun in flight, PMU+Air next) → consumed +
   ack-replied; inbox empty at commit.

## Catches

- Daemons die at session end (macOS, no setsid): shift-1 daemons dead on arrival;
  reboot + selftest PASS before routing. Handoff must reboot again.
- waitmsg retains no .claimed copy after delivery: pre-reboot drain pop + truncated
  delivery = content unrecoverable except via sender resend (case #12).
- Subject `[<lane>]` tags STEER routing (resolve_route rule 2): never tag own lane
  in outbound subjects (case #12 v1).
- Stale R14/R15 orphans (5, popped-by-owner direct mode, never triaged): stamped route
  none; stable, dispatch skips triaged. dispatcher-lane leftover m1790979222 (r15-memo
  wave-done) already tripled, dead lane, no reply.

## Drops/answers read

- Drops acked, not read (hunter property): all 6 r16 drops sub-0.01s.
- Heartbeats read (all 5 r16 lanes, incl memo hb4 + mL9/tL9/matrix finals).
- Q/A: 0/0 — nothing to route all wave.

## Handoff

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`
  from main checkout, logs to NVME waves/r16-dispatch/logs/.
- Pending at commit: tL9 RESEND received + acked (gap closed); tL9 Air claim +
  mL9 smoke/Air still open per their heartbeats.
