#!/usr/bin/env python3
# SPDX-License-Identifier: 0BSD
"""webarchive-raw size-bound gate + whole-vs-windows invariant (1.0.3).

Black-box, enc-only: compares encoded SIZES (oracle vs port), never bytes.
Byte diffs are allowed; only the size bound gates.

Size gate (default mode): PASS iff EVERY cell satisfies
    port_len <= oracle_len * 1.01  OR  port_len <= oracle_len + 512
(e00 included). Both-refused = agreed SKIP. Port-refused/oracle-ok,
crash, timeout = FAIL. Oracle-refused/port-ok = SKIP (no baseline).

Invariant mode (--invariant): for each tier vector (input x selector),
    port_whole <= sum(port 64 KiB windows) * 1.01
i.e. whole-file encode must be no worse than the sum of window encodes
(+1% slack). Prints per-vector table; any VIOL/ERROR fails the gate.
MUST fail on the stock port (proves capture) and pass on the fix tip.

Timeout: default 120s per enc invocation (covers the 10/12 MiB WA104
tier vectors with wide margin; the battery default of 60s was kept for
small tiers, raised here for the 8 MiB addendum case and kept for the
larger WA104 shapes). Override with --timeout.

Usage:
    gate_waraw.py --oracle ./oracle_probe --port ./port_cli
    gate_waraw.py --oracle ./oracle_probe --port ./port_cli --invariant
    gate_waraw.py --oracle ./oracle_probe --port ./port_cli --seeds 8 \
        --selectors e00,e01,e05,e09 --timeout 120
"""

import argparse
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import battery  # noqa: E402 -- corpus only (corpus_for_seed, timeouts)

EXIT_REFUSED = 10
DEFAULT_TIMEOUT = 120  # raised from battery 60s: 8-12 MiB tier vectors
WINDOW = 65536


def enc(cli, selector, data, timeout):
    """Returns (status, out_bytes). status in {ok, refused, crash, timeout}."""
    cmd = cli + ["enc", format(selector, "x")]
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=timeout)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0:
        return ("ok", p.stdout)
    if p.returncode == EXIT_REFUSED:
        return ("refused", b"")
    return ("crash", p.stderr[:200])


def size_ok(o_len, p_len):
    return p_len <= o_len * 1.01 or p_len <= o_len + 512


def run_size_gate(oracle, port, seeds, selectors, timeout, out_rows=None):
    rows = []
    t0 = time.time()
    for seed in seeds:
        for input_id, data in battery.corpus_for_seed(seed, "webarchive-raw"):
            for sel in selectors:
                o_st, o_out = enc(oracle, sel, data, timeout)
                p_st, p_out = enc(port, sel, data, timeout)
                cell = {"input": input_id, "size": len(data),
                        "selector": hex(sel),
                        "oracle": o_st, "port": p_st,
                        "o_len": len(o_out) if o_st == "ok" else None,
                        "p_len": len(p_out) if p_st == "ok" else None}
                if o_st == "ok" and p_st == "ok":
                    cell["excess"] = len(p_out) - len(o_out)
                    cell["ratio"] = (len(p_out) / len(o_out)
                                     if len(o_out) else float("inf"))
                    cell["verdict"] = ("PASS" if size_ok(len(o_out), len(p_out))
                                       else "FAIL")
                elif o_st == "refused" and p_st == "refused":
                    cell["excess"] = 0
                    cell["ratio"] = 1.0
                    cell["verdict"] = "SKIP"
                elif o_st == "refused" and p_st == "ok":
                    cell["excess"] = None
                    cell["ratio"] = None
                    cell["verdict"] = "SKIP"
                else:
                    cell["excess"] = None
                    cell["ratio"] = None
                    cell["verdict"] = "FAIL"
                rows.append(cell)
    fails = [r for r in rows if r["verdict"] == "FAIL"]
    skips = [r for r in rows if r["verdict"] == "SKIP"]
    if out_rows:
        with open(out_rows, "w") as fh:
            for r in rows:
                fh.write(json.dumps(r) + "\n")
    ranked = sorted(
        (r for r in rows if r["excess"] is not None),
        key=lambda r: r["excess"], reverse=True)
    print("worst-5 by excess bytes (port - oracle):")
    print(f"  {'input':22s} {'sel':6s} {'plain':>9s} "
          f"{'oracle':>9s} {'port':>9s} {'excess':>8s} {'ratio':>8s}  verdict")
    for r in ranked[:5]:
        print(f"  {r['input']:22s} {r['selector']:6s} {r['size']:>9d} "
              f"{r['o_len']:>9d} {r['p_len']:>9d} {r['excess']:>+8d} "
              f"{r['ratio']:>7.3f}x  {r['verdict']}")
    summary = {"mode": "size-gate", "cells": len(rows),
               "fails": len(fails), "skips": len(skips),
               "worst": [{k: r[k] for k in
                           ("input", "selector", "size", "o_len", "p_len",
                            "excess", "ratio", "verdict")}
                          for r in ranked[:5]],
               "seconds": round(time.time() - t0, 1),
               "verdict": "PASS" if not fails else "FAIL"}
    print(json.dumps(summary, indent=2))
    return summary


def run_invariant(oracle, port, seeds, selectors, timeout, out_rows=None):
    del oracle  # invariant is port-only (whole vs sum-of-windows)
    rows = []
    t0 = time.time()
    for seed in seeds:
        for input_id, data in battery.corpus_for_seed(seed, "webarchive-raw"):
            for sel in selectors:
                w_st, w_out = enc(port, sel, data, timeout)
                winsum = 0
                win_err = None
                if w_st == "ok":
                    for off in range(0, len(data), WINDOW):
                        s_st, s_out = enc(port, sel, data[off:off + WINDOW],
                                          timeout)
                        if s_st != "ok":
                            win_err = f"{s_st}@+{off}"
                            break
                        winsum += len(s_out)
                row = {"input": input_id, "size": len(data),
                       "selector": hex(sel), "whole": w_st,
                       "whole_len": len(w_out) if w_st == "ok" else None,
                       "winsum": winsum if w_st == "ok" and not win_err else None}
                if w_st != "ok":
                    row["verdict"] = "ERROR"
                    row["detail"] = f"whole-{w_st}"
                elif win_err:
                    row["verdict"] = "ERROR"
                    row["detail"] = f"window-{win_err}"
                else:
                    row["ratio"] = (len(w_out) / winsum if winsum
                                    else float("inf"))
                    row["verdict"] = ("OK" if len(w_out) <= winsum * 1.01
                                      else "VIOL")
                rows.append(row)
    bad = [r for r in rows if r["verdict"] != "OK"]
    if out_rows:
        with open(out_rows, "w") as fh:
            for r in rows:
                fh.write(json.dumps(r) + "\n")
    print("invariant: port_whole <= sum(port 64KiB windows) * 1.01")
    print(f"  {'input':22s} {'sel':6s} {'plain':>9s} "
          f"{'whole':>9s} {'winsum':>9s} {'ratio':>8s}  verdict")
    for r in rows:
        wl = r["whole_len"] if r["whole_len"] is not None else -1
        ws = r["winsum"] if r["winsum"] is not None else -1
        ra = ("%.3fx" % r["ratio"]) if "ratio" in r else "      --"
        print(f"  {r['input']:22s} {r['selector']:6s} {r['size']:>9d} "
              f"{wl:>9d} {ws:>9d} {ra:>8s}  {r['verdict']}")
    summary = {"mode": "invariant", "vectors": len(rows),
               "violations": len(bad),
               "seconds": round(time.time() - t0, 1),
               "verdict": "PASS" if not bad else "FAIL"}
    print(json.dumps(summary, indent=2))
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oracle", nargs="+", required=True)
    ap.add_argument("--port", nargs="+", required=True)
    ap.add_argument("--seeds", type=int, default=8)
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--selectors", default="e00,e01,e05,e09")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument("--invariant", action="store_true",
                    help="whole-vs-windows invariant instead of size gate")
    ap.add_argument("--out-rows", default=None,
                    help="write per-cell rows as JSONL (triage)")
    a = ap.parse_args()
    seeds = list(range(a.seed_offset, a.seed_offset + a.seeds))
    selectors = [int(x, 16) for x in a.selectors.split(",")]
    if a.invariant:
        summary = run_invariant(a.oracle, a.port, seeds, selectors, a.timeout,
                                a.out_rows)
    else:
        summary = run_size_gate(a.oracle, a.port, seeds, selectors, a.timeout,
                                a.out_rows)
    return 0 if summary["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
