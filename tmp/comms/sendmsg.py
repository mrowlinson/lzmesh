#!/usr/bin/env python3
"""Send a JSON message to a lane inbox (atomic drop).

Usage: sendmsg.py <lane> --from <sender> --subject <s> --body <text> [--id <id>]
                    [--route <lane>]

Writes tmp/comms/inbox/<lane>/<id>.json via write-tmp + rename, so a parked
waitmsg receiver (or ackd) never observes a partial file. Prints the msg id.
"""
import json
import os
import random
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
INBOX = REPO / "tmp" / "comms" / "inbox"


def main(argv):
    if len(argv) < 2 or argv[1].startswith("-"):
        print("usage: sendmsg.py <lane> --from <sender> --subject <s> "
              "--body <text> [--id <id>] [--route <lane>]", file=sys.stderr)
        return 3
    lane = argv[1]
    args = argv[2:]
    sender = subject = body = msg_id = route = None
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--from" and i + 1 < len(args):
            sender = args[i + 1]; i += 2
        elif a == "--subject" and i + 1 < len(args):
            subject = args[i + 1]; i += 2
        elif a == "--body" and i + 1 < len(args):
            body = args[i + 1]; i += 2
        elif a == "--id" and i + 1 < len(args):
            msg_id = args[i + 1]; i += 2
        elif a == "--route" and i + 1 < len(args):
            route = args[i + 1]; i += 2
        else:
            print("bad arg: %r" % a, file=sys.stderr)
            return 3
    if sender is None or subject is None or body is None:
        print("sendmsg.py: --from, --subject and --body are all required",
              file=sys.stderr)
        return 3
    if msg_id is None:
        msg_id = "m%d-%d-%04x" % (int(time.time()), os.getpid(),
                                  random.randrange(0x10000))
    if "/" in msg_id or msg_id in (".", ".."):
        print("bad id: %r" % msg_id, file=sys.stderr)
        return 3
    lane_dir = INBOX / lane
    if "/" in lane or lane in (".", ".."):
        print("bad lane: %r" % lane, file=sys.stderr)
        return 3
    lane_dir.mkdir(parents=True, exist_ok=True)
    msg = {"id": msg_id, "from": sender, "to": lane, "subject": subject,
           "body": body, "sent_ts": time.time()}
    if route:
        msg["route"] = route
    # Stage outside the lane dir: watchers see exactly one NOTE_WRITE (the
    # rename), never a tmp-create/tmp-unlink pair.
    staging = INBOX / ".staging"
    staging.mkdir(parents=True, exist_ok=True)
    tmp = staging / (".tmp.%d.%04x" % (os.getpid(), random.randrange(0x10000)))
    tmp.write_text(json.dumps(msg, indent=1) + "\n")
    os.rename(tmp, lane_dir / (msg_id + ".json"))
    print(msg_id)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
