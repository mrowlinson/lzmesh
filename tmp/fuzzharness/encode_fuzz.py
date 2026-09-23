#!/usr/bin/env python3
"""Encode fuzzer: structured inputs -> Apple-vs-port encode byte-compare.

Differential over the battery CLI contract. Each cell: enc both sides,
byte-compare (ENC_DIFF / ENC_ZERO_ASYM), determinism re-encode (NONDET),
optional cross-decode of each side's bytes by both sides (DEC_DIFF /
CROSS_FAIL), crash/timeout capture per invocation.

STUB until the port encoder lands: runs today vs mock DUTs (selftest)
and vs oracle-vs-oracle sanity; differential evidence needs a real
port_cli. Missing --port binary is a hard error, never a silent pass.

Usage:
  encode_fuzz.py --oracle ./oracle_probe --port ./port_cli --out results/enc
  encode_fuzz.py --oracle CMD --port CMD --out DIR --seeds 20 --selectors e00,e01,e05,e09
  encode_fuzz.py --selfcheck --oracle ./oracle_probe   # oracle-vs-oracle sanity

Outputs per --out dir: findings.jsonl, summary.json, vectors/ (failing
inputs only). Same row shape as battery findings.
"""

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (DEFAULT_TIMEOUT, PATTERNS, Side, dump_summary,
                    extract_dut_argvs, sha, structured_inputs,
                    write_finding)

KNOWN_FLAGS = frozenset(("--oracle", "--port", "--selfcheck", "--out",
                           "--seeds", "--seed-offset", "--selectors",
                           "--sizes", "--no-cross", "--timeout",
                           "-h", "--help"))

SIZES_SMALL = list(range(0, 65))
SIZES_MID = [65, 100, 127, 128, 129, 255, 256, 257, 511, 512, 513,
             1000, 1024, 1025, 4095, 4096, 4097]
SIZES_LARGE = [9999, 16384, 32768, 65535, 65536, 65537, 100000, 262144]
SIZES_DEFAULT = SIZES_SMALL + SIZES_MID + SIZES_LARGE
SIZES_SMOKE = [0, 1, 2, 9, 21, 22, 64, 256, 4096]


def check_pair(tag, o_res, p_res, ctx, check):
    """Classify one encode/decode pair. Returns list of findings."""
    F = []
    (o_st, o_out, o_det), (p_st, p_out, p_det) = o_res, p_res
    for side, st, det in (("oracle", o_st, o_det), ("port", p_st, p_det)):
        if st == "timeout":
            F.append(ctx | {"check": check, "bucket": "TIMEOUT", "side": side})
        elif st == "crash":
            F.append(ctx | {"check": check, "bucket": "CRASH", "side": side,
                            "detail": det[:200]})
    if F:
        return F, None, None
    if o_st == "refused" and p_st == "refused":
        return F, None, None
    if (o_st == "refused") != (p_st == "refused"):
        bucket = "ENC_ZERO_ASYM" if check == "ENC" else "DEC_ZERO_ASYM"
        F.append(ctx | {"check": check, "bucket": bucket,
                        "oracle": o_st, "port": p_st})
        return F, None, None
    if sha(o_out) != sha(p_out):
        bucket = "ENC_DIFF" if check == "ENC" else "DEC_DIFF"
        F.append(ctx | {"check": check, "bucket": bucket,
                        "o_len": len(o_out), "p_len": len(p_out),
                        "o_sha": sha(o_out), "p_sha": sha(p_out)})
    return F, o_out, p_out


def run_cell(oracle, port, selector, input_id, data, cross=True):
    F = []
    ctx = {"input": input_id, "size": len(data), "selector": hex(selector)}
    o_enc = oracle.run("enc", selector, data)
    p_enc = port.run("enc", selector, data)
    f, o_blob, p_blob = check_pair("enc", o_enc, p_enc, ctx, "ENC")
    F += f
    if o_blob is None or p_blob is None:
        return F  # refusal/crash/timeout/asym: nothing further meaningful

    if cross:
        for label, blob in (("DEC_A", o_blob), ("DEC_P", p_blob)):
            o_dec = oracle.run("dec", selector, blob, dec_size=len(data))
            p_dec = port.run("dec", selector, blob, dec_size=len(data))
            f, o_out, p_out = check_pair("dec", o_dec, p_dec, ctx, label)
            F += f
            if o_out is None or p_out is None:
                continue
            if o_out != data and label == "DEC_A":
                F.append(ctx | {"check": label, "bucket": "ORACLE_BAD",
                                "got_len": len(o_out)})
            if p_out != data:
                F.append(ctx | {"check": label, "bucket": "CROSS_FAIL",
                                "side": "port", "got_len": len(p_out)})
            if o_out != data and label == "DEC_P":
                F.append(ctx | {"check": label, "bucket": "CROSS_FAIL",
                                "side": "oracle-on-port-bytes",
                                "got_len": len(o_out)})
        for tag, side, blob in (("oracle", oracle, o_blob), ("port", port, p_blob)):
            st, out, _ = side.run("dec", selector, blob, dec_size=len(data))
            if st == "ok" and out != data:
                F.append(ctx | {"check": "ROUND", "bucket":
                                "ORACLE_BAD" if tag == "oracle" else "ROUNDTRIP_FAIL",
                                "side": tag})

    o2 = oracle.run("enc", selector, data)
    p2 = port.run("enc", selector, data)
    if o2[0] == "ok" and o2[1] != o_blob:
        F.append(ctx | {"check": "DETERM", "bucket": "NONDET", "side": "oracle"})
    if p2[0] == "ok" and p2[1] != p_blob:
        F.append(ctx | {"check": "DETERM", "bucket": "NONDET", "side": "port"})
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oracle", nargs="+", help="oracle CLI argv")
    ap.add_argument("--port", nargs="+", help="port CLI argv")
    ap.add_argument("--selfcheck", action="store_true",
                    help="oracle-vs-oracle sanity (no port needed)")
    ap.add_argument("--out", default="results-enc")
    ap.add_argument("--seeds", type=int, default=77)
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--selectors", default="e05")
    ap.add_argument("--sizes", default="default",
                    help="default|smoke|comma list, e.g. 0,1,64,4096")
    ap.add_argument("--no-cross", action="store_true")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    stripped, stashed = extract_dut_argvs(
        sys.argv[1:], ("--oracle", "--port"), KNOWN_FLAGS)
    a = ap.parse_args(stripped)
    oracle_argv = stashed.get("--oracle")
    if not oracle_argv:
        ap.error("--oracle requires a CLI argv")
    if a.selfcheck:
        port_argv = oracle_argv
    elif not stashed.get("--port"):
        ap.error("--port requires a CLI argv (or --selfcheck)")
    else:
        port_argv = stashed["--port"]
    if a.sizes == "default":
        sizes = SIZES_DEFAULT
    elif a.sizes == "smoke":
        sizes = SIZES_SMOKE
    else:
        sizes = [int(x) for x in a.sizes.split(",")]
    selectors = [int(x, 16) for x in a.selectors.split(",")]
    seeds = list(range(a.seed_offset, a.seed_offset + a.seeds))

    oracle, port = Side(oracle_argv, a.timeout), Side(port_argv, a.timeout)
    os.makedirs(a.out, exist_ok=True)
    vec_dir = os.path.join(a.out, "vectors")
    os.makedirs(vec_dir, exist_ok=True)
    counts, cells = {}, 0
    t0 = time.time()
    with open(os.path.join(a.out, "findings.jsonl"), "w") as fh:
        for seed in seeds:
            for input_id, data in structured_inputs(seed, sizes):
                for sel in selectors:
                    cells += 1
                    for f in run_cell(oracle, port, sel, input_id, data,
                                      cross=not a.no_cross):
                        counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                        write_finding(fh, f)
                        with open(os.path.join(
                                vec_dir, "%s-%#x.bin" % (input_id, sel)),
                                "wb") as vf:
                            vf.write(data)
    summary = {"cells": cells, "buckets": counts,
               "seconds": round(time.time() - t0, 1),
               "seeds": [seeds[0], seeds[-1], len(seeds)],
               "selectors": [hex(s) for s in selectors],
               "mode": "selfcheck" if a.selfcheck else "differential",
               "verdict": "PASS" if not counts else "FAIL"}
    dump_summary(a.out, summary)
    print(json.dumps(summary, indent=2))
    return 0 if summary["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
