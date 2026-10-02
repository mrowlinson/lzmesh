#!/usr/bin/env python3
"""Append a route-time triage stamp to an ack file.

Usage: triage.py <id> --route <lane|none> [--verdict <text>] [--by <who>]

Adds triage_ts (unix seconds) + route/verdict to tmp/comms/ack/<id>.json,
completing the recv/ack/triage triple per msg. Requires the ack to exist
(ack precedes triage); fails exit 1 otherwise.
"""
import json
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ACKDIR = REPO / "tmp" / "comms" / "ack"


def main(argv):
    if len(argv) < 4 or argv[1].startswith("-"):
        print("usage: triage.py <id> --route <lane|none> [--verdict <text>] "
              "[--by <who>]", file=sys.stderr)
        return 3
    msg_id = argv[1]
    route = verdict = by = None
    i = 2
    args = argv[2:]
    while i - 2 < len(args):
        a = args[i - 2]
        if a == "--route" and i - 1 < len(args):
            route = args[i - 1]; i += 2
        elif a == "--verdict" and i - 1 < len(args):
            verdict = args[i - 1]; i += 2
        elif a == "--by" and i - 1 < len(args):
            by = args[i - 1]; i += 2
        else:
            print("bad arg: %r" % a, file=sys.stderr)
            return 3
    if route is None:
        print("triage.py: --route is required", file=sys.stderr)
        return 3
    path = ACKDIR / (msg_id + ".json")
    try:
        ack = json.loads(path.read_text())
    except (OSError, ValueError):
        print("triage.py: no such ack: %s" % msg_id, file=sys.stderr)
        return 1
    ack["triage_ts"] = time.time()
    ack["route"] = route
    if verdict is not None:
        ack["verdict"] = verdict
    if by is not None:
        ack["triage_by"] = by
    tmp = path.with_suffix(".tmp.%d" % os.getpid())
    tmp.write_text(json.dumps(ack, indent=1) + "\n")
    os.rename(tmp, path)
    print("TRIAGE id=%s route=%s" % (msg_id, route))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
