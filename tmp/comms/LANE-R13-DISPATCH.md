# LANE-R13-DISPATCH — wave dispatcher log (r13-dispatch, lanes/r13-dispatch)

Shift: 2026-10-02 13:37–13:55 EDT. Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes matrix/l0res/tl1/memo/land/r13-dispatch/dispatcher).
Daemons: `ackd.py --run-secs 900 --no-backfill` + `dispatch.py --run-secs 900` (~13:38–13:54).

## Counts

- msgs routed (recv/ack/triage triple): **27/27** — hunter 12, dispatcher-originated 15
  (5 announce + 1 bus-up + 4 relays + 1 Q1-ping + 4 PMU-mutex). See ack-log.jsonl.
- Q acks: 1 (Q-r13-tl1-1). Drop acks: 0 (0 drops filed wave-wide this shift).
- Q-files written by dispatcher: 0 (no STUCK; tl1 ruling is parent-scope, not memo Q).
- Nanny pings: 0 (no lane silent >25min; land silent 17min at shift end, under bar).
- ack latency (arrival→ack file): <0.01s all. Triage lag (ack→triage): <0.01s all.

## Latency distribution (e2e send→ack, id-epoch method)

- 0–1s: 22 | 1–2s: 0 | 2–5s: 0 | 5–15s: 0 | 15s+: 5
- ack<15s rate: **22/27 = 81%**. All 5 misses = cold-start announces (16.7s, daemons
  still booting). Steady-state: **22/22 sub-1s (slowest 0.98s)**.
- Slowest ack overall: m1790962682-50927-1e58 (matrix announce) 16.72s.

## Routing actions (substance forwards)

1. matrix Air-HOLD broadcast (m1790962797) → relayed to memo + land (tl1/l0res had directs).
2. tl1 RULING request (m1790962910-52958, mistagged [tl1]→home) → relayed to land inbox
   + ack-reply to tl1. RULING STILL PENDING at shift end (land lane not live; needs parent):
   Q1 flagship base union-tip-incremental vs R12-base-combined; Q2 PGO-stack SHIPpable vs priced-HOLD.
3. Memo escalation (m1790963453-57342, xctrace corrupts counts + shared NVME dir) →
   **PMU-MUTEX ruled + broadcast** to l0res/memo/tl1/matrix: order l0res→memo→tl1,
   holder drops main `tmp/CLAIM-pmu-<lane>.md`, releases via bus PMU-DONE; l0res moves
   future runs to /Volumes/NVME/r13pmu-l0res.
4. tl1 Q1-notice (m1790962910-52959, route=memo) → routed to memo inbox (unread at end).

## Catches

- 13:36 bus wipe: staged bus files cleaned by concurrent setup `reset --hard`
  (sibling worktree-add storm). Re-pulled 13:38; notified memo (bus-UP msg).
- Memo Q-blindness: memo hb claimed "Q/A diff 0" while QUESTION-r13-tl1-1 sat in MAIN
  queries/ since 13:41 → pinged memo (likely reading worktree-local queries/).
- tl1/memo PMU collision pre-coordination: tl1 yielded xctrace (m1790963358) before mutex.

## Drops/answers read

- Drops read: none (0 filed). Answers read: none (0 new this shift; dispatcher consumes neither).
- QUESTION-r13-tl1-1: READ (used: verified memo miss → Q1-ping to memo). No other Q traffic.

## Handoff

- Daemons expired ~13:54. To resume: `ackd.py --run-secs N --no-backfill` + `dispatch.py --run-secs N`.
- Open: parent RULING for tl1; memo A1 for Q-r13-tl1-1; land lane bring-up (3 msgs waiting);
  PMU mutex awaiting l0res PMU-DONE; matrix Air hold (~12min from 13:40).
