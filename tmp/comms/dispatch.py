#!/usr/bin/env python3
"""Wave dispatcher: one process parked on ALL inboxes, ack+route everything.

Watches tmp/comms/inbox/<lane>/*.json across every lane. For each UNTRIAGED
msg it: pops it, ensures the ack pair (recv_ts+ack_ts), resolves a route,
stamps triage_ts (completing the recv/ack/triage triple), and re-drops the
msg into the route lane. Already-triaged files are left for the lane owner's
waitmsg (this also makes re-drops stable: no re-route loop).

Route resolution (first hit wins):
  1. msg["route"] field (sendmsg --route)
  2. subject tag "[<lane>]" naming an existing lane inbox
  3. msg["to"] (the lane it was sent to = home; re-drop there)
  4. "none" if --sink is given and none of the above hit (consumed locally)

Usage: dispatch.py [--run-secs N] [--sink] [--poll]
  --run-secs N  exit after N seconds (0 = forever; default 0)
  --sink        consume unroutable msgs instead of re-dropping home
  --poll        force 0.2s poll loop instead of kqueue

Stdout: one DISPATCH line per routed msg (sparse).
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import waitmsg as W  # noqa: E402

REPO = W.REPO
INBOX = W.INBOX
ACKDIR = W.ACKDIR
POLL_INTERVAL = 0.2


def ack_triaged(msg_id: str) -> bool:
    try:
        ack = json.loads((ACKDIR / (msg_id + ".json")).read_text())
        return "triage_ts" in ack
    except (OSError, ValueError):
        return False


def pop_named(lane_dir: Path, name: str):
    """Claim one specific file. Returns (text, msg) or None if lost/raced."""
    src = lane_dir / name
    claimed = lane_dir / ".claimed"
    claimed.mkdir(exist_ok=True)
    dst = claimed / (name + ".%d" % os.getpid())
    try:
        os.rename(src, dst)
    except (FileNotFoundError, OSError):
        return None
    try:
        text = dst.read_text()
    except OSError:
        return None
    try:
        dst.unlink()
    except OSError:
        pass
    try:
        msg = json.loads(text)
        if not isinstance(msg, dict):
            msg = {}
    except ValueError:
        msg = {}
    return text, msg


def resolve_route(msg: dict, from_lane: str, sink: bool) -> str:
    r = msg.get("route")
    if isinstance(r, str) and r and r != from_lane and "/" not in r:
        return r
    subj = msg.get("subject") or ""
    if subj.startswith("["):
        end = subj.find("]")
        if 1 < end < 32:
            tag = subj[1:end]
            if (INBOX / tag).is_dir() and tag != from_lane:
                return tag
    home = msg.get("to") or from_lane
    if isinstance(home, str) and home and "/" not in home and not sink:
        return home
    return "none"


def stamp_triage(msg_id: str, route: str, by: str = "dispatch") -> None:
    now = time.time()
    ACKDIR.mkdir(parents=True, exist_ok=True)
    path = ACKDIR / (msg_id + ".json")
    try:
        ack = json.loads(path.read_text())
    except (OSError, ValueError):
        ack = {"id": msg_id}
    ack.setdefault("recv_ts", now)
    ack.setdefault("ack_ts", now)
    ack["triage_ts"] = now
    ack["route"] = route
    ack["triage_by"] = by
    tmp = path.with_suffix(".tmp.%d" % os.getpid())
    tmp.write_text(json.dumps(ack, indent=1) + "\n")
    os.rename(tmp, path)


def forward(route: str, msg_id: str, text: str) -> None:
    lane_dir = INBOX / route
    lane_dir.mkdir(parents=True, exist_ok=True)
    try:
        msg = json.loads(text)
    except ValueError:
        msg = {"id": msg_id, "raw": text}
    msg["_via"] = "dispatch"
    staging = INBOX / ".staging"
    staging.mkdir(parents=True, exist_ok=True)
    tmp = staging / (".tmp.%d" % os.getpid())
    tmp.write_text(json.dumps(msg, indent=1) + "\n")
    os.rename(tmp, lane_dir / (msg_id + ".json"))


def dispatch_once(from_lane: str, name: str, sink: bool) -> bool:
    lane_dir = INBOX / from_lane
    got = pop_named(lane_dir, name)
    if got is None:
        return False
    text, msg = got
    msg_id = str(msg.get("id") or Path(name).stem)
    sender = str(msg.get("from") or msg.get("sender") or "")
    W.write_ack(msg_id, "msg", from_lane, sender)
    route = resolve_route(msg, from_lane, sink)
    stamp_triage(msg_id, route)
    if route != "none":
        forward(route, msg_id, text)
    try:
        sent_ts = float(msg.get("sent_ts", 0) or 0)
        e2e = time.time() - sent_ts if sent_ts > 0 else -1.0
    except (TypeError, ValueError):
        e2e = -1.0
    print("DISPATCH id=%s from=%s route=%s e2e=%.3f" % (msg_id, from_lane, route, e2e),
          flush=True)
    return True


def scan(sink: bool) -> int:
    """Route every untriaged msg in every lane. Returns count routed."""
    n = 0
    try:
        lanes = sorted(INBOX.iterdir())
    except OSError:
        return 0
    for lane_dir in lanes:
        if not lane_dir.is_dir() or lane_dir.name.startswith("."):
            continue
        try:
            names = sorted(p.name for p in lane_dir.iterdir()
                           if p.is_file() and p.suffix == ".json")
        except OSError:
            continue
        for name in names:
            src = lane_dir / name
            try:
                probe = json.loads(src.read_text())
                mid = str(probe.get("id") or Path(name).stem)
            except (OSError, ValueError):
                mid = Path(name).stem
            if ack_triaged(mid):
                continue
            if dispatch_once(lane_dir.name, name, sink):
                n += 1
    return n


def watch_dirs():
    dirs = [INBOX]
    try:
        for lane_dir in INBOX.iterdir():
            if lane_dir.is_dir() and not lane_dir.name.startswith("."):
                dirs.append(lane_dir)
    except OSError:
        pass
    return [d for d in dirs if d.is_dir()]


def run_kqueue(run_until: float, sink: bool) -> None:
    import select
    scan(sink)
    kq = select.kqueue()
    try:
        fds = {}
        last_rescan = 0.0
        while run_until == 0 or time.time() < run_until:
            now = time.time()
            if now - last_rescan > 2.0:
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
                if evs:
                    kq.control(evs, 16, timeout)
                else:
                    time.sleep(POLL_INTERVAL)
            except OSError:
                time.sleep(POLL_INTERVAL)
                continue
            scan(sink)
    finally:
        try:
            kq.close()
        except Exception:
            pass


def run_poll(run_until: float, sink: bool) -> None:
    while run_until == 0 or time.time() < run_until:
        scan(sink)
        time.sleep(POLL_INTERVAL)


def main(argv):
    run_secs = 0.0
    sink = False
    force_poll = False
    i = 0
    args = argv[1:]
    while i < len(args):
        a = args[i]
        if a == "--run-secs" and i + 1 < len(args):
            run_secs = float(args[i + 1]); i += 2
        elif a == "--sink":
            sink = True; i += 1
        elif a == "--poll":
            force_poll = True; i += 1
        else:
            print("bad arg: %r" % a, file=sys.stderr)
            return 3
    run_until = time.time() + run_secs if run_secs > 0 else 0
    if not force_poll:
        try:
            run_kqueue(run_until, sink)
            return 0
        except Exception as e:
            print("dispatch: kqueue unavailable (%s), poll fallback" % e,
                  file=sys.stderr)
    run_poll(run_until, sink)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
