#!/usr/bin/env python3
"""Blocking pop over tmp/comms/inbox/<lane>/.

Usage: waitmsg.py <lane> <timeout_secs>

A sender drops a JSON file into the lane inbox (see sendmsg.py); a parked
waitmsg call returns within 1s of arrival. Delivery = atomic claim (rename
out of the inbox, so exactly one parked receiver wins) + ack backfill in
tmp/comms/ack/<id>.json + message bytes on stdout.

Wake mechanism: kqueue NOTE_WRITE on the inbox dir (macOS/BSD) with a
0.2s poll fallback on any failure.

Exit codes: 0 = message delivered (JSON on stdout), 2 = timeout (silent),
3 = error.
"""
import json
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
INBOX = REPO / "tmp" / "comms" / "inbox"
ACKDIR = REPO / "tmp" / "comms" / "ack"
POLL_INTERVAL = 0.2


def try_pop(lane_dir: Path):
    """Claim the oldest *.json msg via atomic rename. Returns (text, name) or None."""
    try:
        names = sorted(p.name for p in lane_dir.iterdir()
                       if p.is_file() and p.suffix == ".json")
    except FileNotFoundError:
        return None
    claimed = lane_dir / ".claimed"
    claimed.mkdir(exist_ok=True)
    for name in names:
        src = lane_dir / name
        dst = claimed / (name + ".%d" % os.getpid())
        try:
            os.rename(src, dst)  # loser of a race gets FileNotFoundError
        except FileNotFoundError:
            continue
        try:
            text = dst.read_text()
        except OSError:
            continue
        try:
            dst.unlink()
        except OSError:
            pass
        return text, name
    return None


def write_ack(msg_id: str, kind: str, lane: str, sender: str):
    """Ensure ack/<id>.json exists with recv+ack timestamps (merge, don't clobber)."""
    now = time.time()
    base = {"id": msg_id, "kind": kind, "lane": lane, "sender": sender,
            "recv_ts": now, "ack_ts": now, "pop_ts": now}
    ACKDIR.mkdir(parents=True, exist_ok=True)
    path = ACKDIR / (msg_id + ".json")
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        try:
            old = json.loads(path.read_text())
        except (OSError, ValueError):
            old = {}
        old.setdefault("recv_ts", now)
        old["ack_ts"] = old.get("ack_ts", now)
        old["pop_ts"] = now
        old.setdefault("id", msg_id)
        old.setdefault("kind", kind)
        old.setdefault("lane", lane)
        tmp = path.with_suffix(".tmp.%d" % os.getpid())
        tmp.write_text(json.dumps(old, indent=1) + "\n")
        os.rename(tmp, path)
        return old
    else:
        with os.fdopen(fd, "w") as f:
            f.write(json.dumps(base, indent=1) + "\n")
        return base


def wait_kqueue(lane_dir: Path, deadline: float):
    """Scan-and-block on ONE persistent kqueue until a msg arrives.

    The kqueue must outlive the whole wait: a fresh kqueue per slice has a
    blind re-registration window, and a send's tmp-create event can fire one
    slice while its rename lands in the next slice's blind window (lost
    wakeup -> full-slice stall). Returns (text, name) or None on timeout.
    """
    import select
    kq = select.kqueue()
    fd = os.open(lane_dir, os.O_RDONLY)
    try:
        ev = select.kevent(fd, filter=select.KQ_FILTER_VNODE,
                           flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
                           fflags=select.KQ_NOTE_WRITE | select.KQ_NOTE_EXTEND)
        while True:
            got = try_pop(lane_dir)
            if got is not None:
                return got
            remaining = deadline - time.time()
            if remaining <= 0:
                return None
            kq.control([ev], 1, min(remaining, 5.0))
    finally:
        os.close(fd)
        kq.close()


def wait_poll(lane_dir: Path, deadline: float):
    """0.2s poll fallback. Returns (text, name) or None on timeout."""
    while True:
        got = try_pop(lane_dir)
        if got is not None:
            return got
        remaining = deadline - time.time()
        if remaining <= 0:
            return None
        time.sleep(min(POLL_INTERVAL, remaining))


def main(argv):
    if len(argv) != 3:
        print("usage: waitmsg.py <lane> <timeout_secs>", file=sys.stderr)
        return 3
    lane = argv[1]
    try:
        timeout = float(argv[2])
    except ValueError:
        print("bad timeout: %r" % argv[2], file=sys.stderr)
        return 3
    lane_dir = INBOX / lane
    lane_dir.mkdir(parents=True, exist_ok=True)
    deadline = time.time() + timeout if timeout > 0 else time.time()

    try:
        got = wait_kqueue(lane_dir, deadline)
    except Exception as e:
        print("waitmsg: kqueue unavailable (%s), poll fallback" % e,
              file=sys.stderr)
        got = wait_poll(lane_dir, deadline)
    if got is None:
        return 2
    text, name = got
    try:
        msg = json.loads(text)
    except ValueError:
        msg = {}
    msg_id = str(msg.get("id") or Path(name).stem)
    sender = str(msg.get("from") or msg.get("sender") or "")
    write_ack(msg_id, "msg", lane, sender)
    try:
        sent_ts = float(msg.get("sent_ts", 0) or 0)
        lat = time.time() - sent_ts if sent_ts > 0 else -1.0
    except (TypeError, ValueError):
        lat = -1.0
    print("WAITMSG-DELIVERED id=%s lane=%s latency=%.3f" % (msg_id, lane, lat),
          file=sys.stderr)
    sys.stdout.write(text if text.endswith("\n") else text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
