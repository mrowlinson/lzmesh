# Wave comms bus — protocol (R12-comms, infra only)

Filesystem bus under `tmp/comms/`. Zero `port/` impact. All writers drop
atomically (write-tmp + rename); all readers tolerate partial scans.

## Layout

- `inbox/<lane>/<id>.json` — one dir per lane (`dispatcher h1 h2 h3 …`;
  senders/receivers `mkdir -p` on demand). A msg file present = undelivered.
- `ack/<id>.json` — receipt ack per Q/drop/msg (see ids below).
- `waitmsg.py <lane> <timeout>` — blocking pop. Parked call returns within
  1s of arrival (kqueue NOTE_WRITE, 0.2s poll fallback). Claim is an atomic
  rename, so exactly one parked receiver wins. Exit 0 + msg JSON on stdout,
  2 = timeout, 3 = error. On wake it stamps the ack pair (recv_ts+ack_ts).
- `sendmsg.py <lane> --from … --subject … --body … [--id …] [--route …]` —
  atomic drop. Prints the msg id. `sent_ts` is stamped at send time.
- `ackd.py` — receipt-ack daemon. Acks every QUESTION, every drop, every
  inbox msg within 1s of arrival with `{recv_ts, ack_ts}` (unix seconds).
  Run one per wave: `ackd.py --run-secs 86400 &`.
- `triage.py <id> --route <lane|none> [--verdict …]` — appends `triage_ts`
  (+ route/verdict) to an existing ack, completing the recv/ack/triage
  triple. Fails if no ack exists (ack precedes triage).
- `dispatch.py` — wave dispatcher (pattern below).
- `selftest.py` — two-end self-test; evidence in `selftest.log`.

## Message schema

```json
{"id":"m…","from":"<sender>","to":"<lane>","subject":"…","body":"…",
 "sent_ts":1759…,"route":"<lane, optional>"}
```

## Ack ids

- msg → `<msg id>` (kind `msg`)
- `tmp/queries/QUESTION-<stem>.md` → `Q-<stem>` (kind `q`)
- `tmp/hints/drops/<name>` → `D-<name>` (kind `drop`)

Ack body: `{id, kind, lane, path?, recv_ts, ack_ts, pop_ts?, triage_ts?,
route?, verdict?}`. Rule: **ack file < 2s after arrival, always** (1s budget
for the daemon/receiver wake, 1s slack for scheduling).

## Conventions

- send: `sendmsg.py <lane> …`; never hand-write inbox files (atomicity).
- recv: park `waitmsg.py <lane> <timeout>`; do not poll `ls` in a loop.
- broadcast: send one copy per lane (no fan-out primitive — explicit beats
  magic; the dispatcher can relay, see below).
- replies: new msg back to the sender's lane, subject `Re: …`, body quotes
  the triggering id.
- Q/drop acks are informational (watch.sh still owns unanswered-Q alerts);
  msg acks prove delivery.

## Per-turn check rule (hunters, every turn)

1. Drain your inbox first: `waitmsg.py <lane> 0` in a loop until exit 2
   (timeout = empty). Act on dispatcher verdicts before starting new work.
2. Check answers: `ls tmp/hints/answers/ANSWER-<your-Qs>` — never re-ask
   an answered question.
3. Check drops: `ls -t tmp/hints/drops/ | head` — new beds may obsolete
   your current attack.
4. Only then run your cell/model. File a `QUESTION-` before giving up on
   any cell (mailbox rule stands).

## Wave-dispatcher pattern

One dispatcher process, parked on ALL inboxes, acks + routes everything:

```sh
python3 tmp/comms/ackd.py --run-secs 86400 &      # receipt acks
python3 tmp/comms/dispatch.py --run-secs 86400 &  # route everything
```

- Hunters address ambiguous/cross-lane traffic to the `dispatcher` lane
  with `--route <lane>` (or a `[<lane>]` subject tag); the dispatcher pops,
  stamps the recv/ack/triage triple, and re-drops into the route lane —
  typically within milliseconds of arrival.
- Direct lane-to-lane sends still work (direct mode): they get the ack
  pair from ackd/waitmsg; the triple applies to dispatcher-routed msgs.
  If the dispatcher intercepts a direct send first, it triages and re-drops
  it home — the hunter still receives it, triple intact.
- Already-triaged files are never re-popped (no route loop).
- `--sink` consumes unroutable msgs locally instead of re-dropping home.
- Exactly one dispatcher per wave (two would split pops harmlessly — claim
  is atomic — but logs get confusing).

## Watcher integration

`tmp/mailbox-watch/watch.sh` alerts once per new arrival:

- `MAILBOX-NEW <qid>` / `MAILBOX-REALERT …` — unanswered questions (old)
- `MAILBOX-DROP <name>` — new file in `tmp/hints/drops/` (R12)
- `COMMS-NEW <lane>/<file>` — new msg in any lane inbox (R12)
