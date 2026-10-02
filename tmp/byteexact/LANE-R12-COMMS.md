# LANE-R12-COMMS — wave comms bus (infra only, tmp/ ONLY, zero port/ diff)

Branch `lanes/r12-comms` from `lanes/lane-4`. Filesystem message bus so wave
agents stop polling `ls` and parked receivers wake in milliseconds.

## Files (all under tmp/, force-added; tmp/ is gitignored by default)

- `tmp/comms/waitmsg.py <lane> <timeout>` — blocking pop over
  `inbox/<lane>/`; parked call returns <1s after arrival (kqueue
  NOTE_WRITE, 0.2s poll fallback). Atomic rename claim (exactly one
  winner); stamps ack pair (recv_ts+ack_ts) on wake. Exit 0/2/3.
- `tmp/comms/sendmsg.py` — atomic drop (staged outside lane dir, single
  NOTE_WRITE per send). `--route` passthrough for dispatcher mode.
- `tmp/comms/ackd.py` — receipt-ack daemon: every Q/drop/msg gets
  `ack/<id>.json` with recv+ack unix ts <1s after arrival.
- `tmp/comms/triage.py` — appends triage_ts (+route/verdict) to an ack;
  completes the recv/ack/triage triple. Requires existing ack.
- `tmp/comms/dispatch.py` — wave dispatcher, parked on ALL inboxes:
  pops untriaged msgs, ensures ack pair, resolves route
  (msg.route > [lane] subject tag > home lane), stamps triage_ts,
  re-drops into route lane. Skips triaged files (no route loop).
- `tmp/comms/selftest.py` + `selftest.log` — two-end self-test + evidence.
- `tmp/comms/PROTOCOL.md` — send/recv/ack conventions, per-turn hunter
  check rule, dispatcher pattern, watcher integration.
- `tmp/comms/inbox/{dispatcher,h1,h2,h3}/` — per-lane inboxes (+.gitkeep).
- `tmp/hints/drops/` (new dir) — memo drop zone watched by ackd + watch.sh.
- `tmp/mailbox-watch/watch.sh` (extended) — also emits `MAILBOX-DROP <name>`
  for drops/ and `COMMS-NEW <lane>/<file>` for inbox arrivals (alert-once
  state, same pass1 semantics as MAILBOX-NEW).

## Measured latencies (selftest.log, PASS ×2 consecutive, 2026-10-02)

- Part A direct wake (parked waitmsg, 5 msgs): 0.006–0.010s (budget 1s)
- Part B msg ack (arrival→ack_ts, 5 msgs): 0.001–0.002s (budget 1s)
- Part B Q ack / drop ack: 0.002s / 0.003s (budget 1s)
- Part C dispatcher hop (sent→forward): 0.002s (budget 1s); sink e2e
  0.006–0.007s (budget 2s); triple present, route correct
- Part D watcher: COMMS-NEW + MAILBOX-DROP both emitted, syntax OK

## Bug found by self-test (fixed, code comments carry the lesson)

First run: 4/5 wakes stalled exactly one 5s kqueue slice. Root cause:
sendmsg's tmp-create fired the slice's kevent, try_pop ignored the .tmp
file, and the rename landed in the blind window while waitmsg built a
FRESH kqueue for the next slice (fresh kqueues have no memory of past
writes). Fix: one persistent kqueue for the whole wait (as ackd already
did) + stage tmp files in inbox/.staging/ so each send is a single
NOTE_WRITE. Repro + fix verified: PASS ×2, worst wake 0.010s.

## Modes

- Direct: sender → hunter lane; hunter `waitmsg.py <lane> 0`-drains per
  turn (see PROTOCOL.md per-turn check rule). Ack pair only.
- Dispatcher wave: `ackd.py --run-secs 86400 &` + `dispatch.py
  --run-secs 86400 &`; hunters address cross-lane traffic to the
  `dispatcher` lane with `--route`. Triple per routed msg.

## Verdict

SHIP (infra). Zero port/ changes (commit touches tmp/ paths only).
Watch.sh extension is additive (old alert paths byte-identical behavior).

ACK scope-add-A 2026-10-02: ack-stamp-on-wake + triage-ts-triple + per-lane
inboxes + dispatcher pattern + measured two-end log all landed above.

ACK STOP-SHIELD 2026-10-02: committed via temp-index + explicit pathspec
only (never -A/-a/clean/checkout); HEAD 83876bc1a lists ONLY the 17 bus
files, 0 port/ paths; all foreign staged/unstaged state left untouched.
Deviation noted: tmp/queries/QUESTION-SELFTEST-R12-COMMS.md NOT committed
by design — selftest creates, acks, then retires the test Q/drop inside
the run so the live hunter mailbox stays clean; latencies are evidenced
in committed tmp/comms/selftest.log instead.
