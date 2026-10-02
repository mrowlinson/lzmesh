#!/usr/bin/env python3
"""Receipt-ack daemon: every Q/drop/msg gets tmp/comms/ack/<id>.json.

Watches:
  tmp/queries/QUESTION-*.md        -> ack id Q-<stem>, kind "q"
  tmp/hints/drops/*                -> ack id D-<name>, kind "drop"
  tmp/comms/inbox/<lane>/*.json    -> ack id <msg id>, kind "msg"

Each ack carries recv_ts + ack_ts (unix seconds) written within 1s of the
file's arrival (arrival ~= mtime; all writers drop atomically via rename).
Stdout is sparse: one ACK line per newly acked file.

Usage: ackd.py [--run-secs N] [--poll] [--once] [--no-backfill]
  --run-secs N  exit after N seconds (0 = forever; default 0)
  --poll        force 0.2s poll loop instead of kqueue
  --once        single scan then exit (still prints ACK lines)
  --no-backfill skip files whose mtime predates daemon start

Backfill policy (default): pre-existing files are acked on first sight too
(a parked daemon finds them within one scan); only files already acked are
skipped. --no-backfill restricts acks to new arrivals (used by selftest so
a test run does not mass-ack mailbox history).
"""
import json
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
QUERIES = REPO / "tmp" / "queries"
DROPS = REPO / "tmp" / "hints" / "drops"
INBOX = REPO / "tmp" / "comms" / "inbox"
ACKDIR = REPO / "tmp" / "comms" / "ack"
POLL_INTERVAL = 0.2
START_TS = 0.0  # set in main; --no-backfill skips files with mtime < START_TS


def ack_id_for(kind: str, path: Path, lane: str = "") -> str:
    if kind == "q":
        stem = path.name[len("QUESTION-"):-len(".md")]
        return "Q-" + stem
    if kind == "drop":
        return "D-" + path.name
    try:
        msg = json.loads(path.read_text())
        if isinstance(msg, dict) and msg.get("id"):
            return str(msg["id"])
    except (OSError, ValueError):
        pass
    return path.stem


def ack_one(kind: str, path: Path, lane: str = "") -> bool:
    """Write ack file if missing. Returns True if newly acked."""
    now = time.time()
    try:
        arrival = path.stat().st_mtime
    except OSError:
        return False
    if START_TS and arrival < START_TS:
        return False
    msg_id = ack_id_for(kind, path, lane)
    ack = {"id": msg_id, "kind": kind, "lane": lane,
           "path": str(path.relative_to(REPO)),
           "recv_ts": now, "ack_ts": now}
    ACKDIR.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(ACKDIR / (msg_id + ".json"),
                     os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    with os.fdopen(fd, "w") as f:
        f.write(json.dumps(ack, indent=1) + "\n")
    print("ACK id=%s kind=%s latency=%.3f" % (msg_id, kind, now - arrival),
          flush=True)
    return True


def scan() -> None:
    try:
        qs = sorted(QUERIES.glob("QUESTION-*.md"))
    except OSError:
        qs = []
    for q in qs:
        if q.is_file():
            ack_one("q", q)
    try:
        ds = sorted(DROPS.iterdir())
    except OSError:
        ds = []
    for d in ds:
        if d.is_file() and d.name != ".gitkeep":
            ack_one("drop", d)
    try:
        lanes = sorted(INBOX.iterdir())
    except OSError:
        lanes = []
    for lane_dir in lanes:
        if not lane_dir.is_dir() or lane_dir.name.startswith("."):
            continue
        try:
            msgs = sorted(lane_dir.glob("*.json"))
        except OSError:
            continue
        for m in msgs:
            if m.is_file():
                ack_one("msg", m, lane_dir.name)


def watch_dirs():
    dirs = [QUERIES, DROPS, INBOX]
    try:
        for lane_dir in INBOX.iterdir():
            if lane_dir.is_dir() and not lane_dir.name.startswith("."):
                dirs.append(lane_dir)
    except OSError:
        pass
    return [d for d in dirs if d.is_dir()]


def run_kqueue(run_until: float) -> None:
    import select
    scan()
    kq = select.kqueue()
    try:
        fds = {}
        last_rescan = 0.0
        while run_until == 0 or time.time() < run_until:
            now = time.time()
            if now - last_rescan > 2.0:  # pick up new lane subdirs
                for d in watch_dirs():
                    if str(d) not in fds:
                        try:
                            fds[str(d)] = os.open(d, os.O_RDONLY)
                        except OSError:
                            pass
                last_rescan = now
            evs = [select.kevent(fd, filter=select.KQ_FILTER_VNODE,
                                 flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
                                 fflags=select.KQ_NOTE_WRITE | select.KQ_NOTE_EXTEND)
                   for fd in fds.values()]
            timeout = 2.0
            if run_until:
                timeout = max(0.1, min(2.0, run_until - time.time()))
            try:
                events = kq.control(evs, 16, timeout) if evs else []
            except OSError:
                time.sleep(POLL_INTERVAL)
                continue
            scan()
    finally:
        try:
            kq.close()
        except Exception:
            pass


def run_poll(run_until: float) -> None:
    while run_until == 0 or time.time() < run_until:
        scan()
        time.sleep(POLL_INTERVAL)


def main(argv):
    global START_TS
    run_secs = 0.0
    force_poll = False
    once = False
    i = 0
    args = argv[1:]
    while i < len(args):
        a = args[i]
        if a == "--run-secs" and i + 1 < len(args):
            run_secs = float(args[i + 1]); i += 2
        elif a == "--poll":
            force_poll = True; i += 1
        elif a == "--once":
            once = True; i += 1
        elif a == "--no-backfill":
            START_TS = time.time(); i += 1
        else:
            print("bad arg: %r" % a, file=sys.stderr)
            return 3
    if once:
        scan()
        return 0
    run_until = time.time() + run_secs if run_secs > 0 else 0
    if not force_poll:
        try:
            run_kqueue(run_until)
            return 0
        except Exception as e:
            print("ackd: kqueue unavailable (%s), poll fallback" % e,
                  file=sys.stderr)
    run_poll(run_until)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
