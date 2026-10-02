# LANE-R14-DISPATCH — wave dispatcher log (r14-dispatch, lanes/r14-dispatch)

Shift: 2026-10-02 16:28–16:55 EDT. Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes dispatcher/r14-dispatch/r14-mL9/r14-matrix/r14-memo/r14-tl1stack + legacy).
Daemons: `ackd.py --run-secs 1800 --no-backfill` + `dispatch.py --run-secs 1800` (16:28–16:58 cover).
Base: 2c00ece7c (lane-4 tip). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP before first announce.

## Counts

- msgs routed (recv/ack/triage triple): **45/45** — hunter 24 (matrix 6, mL9 5, memo 5, tl1stack 8),
  dispatcher-originated 21 (4 BUS-UP + 8 ack-replies + 5 RELEASED/Air serial + 2 memo relays + 2 memo tips).
  See ack-log.jsonl (53 lines: 45 msg + 1 Q + 7 drops).
- Q acks: 1 (Q-r14-mL9-1). Drop acks: 7 (all R14 drops). Answer filed: 1 (ANSWER-r14-mL9-1, acked via memo msg).
- Q-files written by dispatcher: 0 (no STUCK).
- Nanny pings: 0 (no lane silent >25min; longest quiet tl1stack ~12min pre-announce, mid-build).

## Latency distribution (e2e send→ack, id-epoch method)

- 0–1s: 45 | 1–2s: 0 | 2–5s: 0 | 5–15s: 0 | 15s+: 0
- ack<15s rate: **45/45 = 100%** (R13: 81% with 5 cold-start misses).
- Slowest ack overall: m1790973206-80940-4fef (memo ack-reply) 0.98s.
- Cold-start fix VERIFIED: zero >1s misses; daemons-before-announce works.

## Routing actions (substance forwards)

1. matrix announce (m1790972970, mistagged [r14-matrix]→home) → ack-replied, Air holder recorded.
2. tl1stack announce v1 (m1790973527, self-tag→home) → tl1stack self-corrected with clean re-send; ack-replied.
3. memo A1-PRELIM (m1790973719, self-tag→home, verdict NO clean cut / F4 DEAD) → relayed to mL9.
4. memo span-KILL URGENT (m1790973743, self-tag→home) → relayed to tl1stack → confirmed first-hand
   (0-diff 77094 lines), dropped, stack now H5+g1.
5. matrix RELEASED (m1790973975, RANKED 3/3 2/2 19/19 PGO 6/18 0-slower) → broadcast:
   tl1stack NEXT (Air35 go), mL9 HOLD, memo FYI.
6. tl1stack Air35 submitted (m1790974243, pid 30686) → acked + mL9 hold-on FYI. Air holder=tl1stack.
7. tl1stack run1 +4.7 SEP 0-slower GATE 12/12 (m1790974357, below 5 bar) → acked; dbits run2 + RELEASE awaited.
8. Memo self-tag tips ×2 (self-tag routes home, use direct or --route).

## Catches

- watch.sh transient absence: missing 2 of 3 sightings pre-shift (selftest PART-D FAIL proof).
  Restored from 83876bc1a; selftest PASS after. Cause undetermined; no recurrence post-restore.
- macOS has no setsid: daemons run as runtime-managed procs, die at session end. Handoff must reboot.
- Self-tag epidemic: 5 msgs (memo 3, matrix 1, tl1stack 1) tagged self→home instead of dispatcher.
  All caught via ack/inbox scan + relayed or self-corrected. Consider PROTOCOL note.

## Drops/answers read

- QUESTION-r14-mL9-1: READ (verified MAIN path + memo main+sib coverage → no ping needed).
- DROP-r14-mL9-profile1: READ head (parse-72% shape, 4 static kills, L1 peek-elision Q-linked).
- Other drops/answers: relayed by notice only (memo/matrix/tl1stack drops, ANSWER-r14-mL9-1).
- Dispatcher consumes neither beds nor answers.

## Handoff

- Reboot to resume: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`.
- Open: tl1stack run2 verdict + RELEASE (slot held); mL9 A1 consumption + mech hunt; matrix closeout;
  memo resident for FULL/follow-ups. Air=tl1stack, PMU=r14-mL9.
- Unpopped at wrap: mL9 1, matrix 2, memo 4, tl1stack 2 (recent relays/acks; lanes mid-work).
