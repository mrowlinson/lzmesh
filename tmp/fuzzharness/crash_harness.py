#!/usr/bin/env python3
"""Crash harness: single-case / batch child-proc prober.

Runs one CLI case per fresh child proc, classifies crash/timeout with
signal detail, appends findings.jsonl rows. Used standalone to repro a
recorded crasher, and by selftest to prove CRASH/TIMEOUT capture.

  crash_harness.py --cmd ./port_cli --op dec --selector e05 \
      --input seed.bin --decode-size 123 [--timeout 10] [--out dir]

Batch: --cases manifest.jsonl (rows: {op, selector, input(path),
decode_size}) — reruns recorded crashers.

Finding buckets: CRASH (signal/exit + stderr head) or TIMEOUT.
Prints one line per case: OK / REFUSED / CRASH <signame> / TIMEOUT.
Exit 0 all ok-or-refused; 1 any crash/timeout; 2 usage/spawn error.
"""

import argparse
import base64
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (DEFAULT_TIMEOUT, dump_summary, extract_dut_argvs,
                    run_case, sha, write_finding)

KNOWN_FLAGS = frozenset(("--cmd", "--op", "--selector", "--input",
                           "--decode-size", "--cases", "--timeout", "--out",
                           "-h", "--help"))


def probe_one(cmd, op, selector, data, dec_size, timeout):
    r = run_case(cmd, op, selector, data, dec_size, timeout)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cmd", nargs="+", help="DUT CLI argv")
    ap.add_argument("--op", choices=("enc", "dec"))
    ap.add_argument("--selector", default="e05")
    ap.add_argument("--input", help="input file path")
    ap.add_argument("--decode-size", type=int, default=0)
    ap.add_argument("--cases", help="batch manifest jsonl (overrides --input)")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument("--out", default="crash-out")
    stripped, stashed = extract_dut_argvs(
        sys.argv[1:], ("--cmd",), KNOWN_FLAGS)
    a = ap.parse_args(stripped)
    cmd = stashed.get("--cmd")
    if not cmd:
        ap.error("--cmd requires a DUT CLI argv")
    os.makedirs(a.out, exist_ok=True)

    cases = []
    if a.cases:
        base = os.path.dirname(os.path.abspath(a.cases))
        with open(a.cases) as fh:
            for line in fh:
                line = line.strip()
                if line:
                    row = json.loads(line)
                    p = row["input"]
                    if not os.path.isabs(p):
                        p = os.path.join(base, p)
                    with open(p, "rb") as f:
                        data = f.read()
                    cases.append((row.get("op", "dec"),
                                  int(row.get("selector", "e05"), 16),
                                  data, row.get("decode_size", 0),
                                  row.get("name", os.path.basename(p))))
    else:
        if not a.op or not a.input:
            ap.error("--op and --input required (or --cases)")
        with open(a.input, "rb") as f:
            data = f.read()
        cases.append((a.op, int(a.selector, 16), data, a.decode_size,
                      os.path.basename(a.input)))

    counts = {}
    vec_dir = os.path.join(a.out, "vectors")
    os.makedirs(vec_dir, exist_ok=True)
    with open(os.path.join(a.out, "findings.jsonl"), "w") as fh:
        for op, sel, data, ds, name in cases:
            r = probe_one(cmd, op, sel, data, ds, a.timeout)
            st = r["status"]
            counts[st] = counts.get(st, 0) + 1
            if st in ("crash", "timeout"):
                bucket = "CRASH" if st == "crash" else "TIMEOUT"
                f = {"check": "PROBE", "bucket": bucket, "input": name,
                     "size": len(data), "selector": hex(sel), "op": op,
                     "detail": r["detail"][:300], "in_sha": sha(data)}
                write_finding(fh, f)
                with open(os.path.join(vec_dir, name), "wb") as vf:
                    vf.write(data)
                print("%s %s %s" % (name, bucket, r["detail"][:120]))
            else:
                print("%s %s" % (name, st.upper()))
    bad = counts.get("crash", 0) + counts.get("timeout", 0)
    summary = {"cases": len(cases), "buckets": counts,
               "verdict": "FAIL" if bad else "PASS"}
    dump_summary(a.out, summary)
    print(json.dumps(summary))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
