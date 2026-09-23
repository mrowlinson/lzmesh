#!/usr/bin/env python3
"""Decode fuzzer: mutate valid Apple streams -> Apple-vs-port decode compare.

Phase 1 (pool build): structured inputs x selectors, encoded by the ORACLE
to yield valid streams. Pool rows: input_id, selector, raw_len, raw_sha,
stream bytes. Save/load via --pool-save/--pool-load (streams are fuzz
inputs, reproducible by re-run; authoritative evidence stays live).

Phase 2 (mutate + compare): each stream x --muts mutations (layered raw
byte ops, see mutators.py). Both sides decode the mutant with
dec_size=<original raw len> (honest unknown-length choice; documented):
  both refused            agree, next
  refused asymmetry       DEC_ZERO_ASYM
  both ok, bytes differ   DEC_DIFF
  crash / timeout         CRASH / TIMEOUT vs that side
Valid (unmutated) streams also decode-compared; oracle failing its own
bytes is ORACLE_BAD (invalidates pool, not port). Determinism: each side
decodes each mutant twice (NONDET on drift).

Builds vs the port DECODER path (dec op only after pool build) and is
stub-tolerant: runs today vs mock DUTs and --oracle-only selfcheck;
differential evidence needs a real port_cli. Missing --port binary is a
hard error, never a silent pass.

Usage:
  decode_fuzz.py --oracle ./oracle_probe --port ./port_cli --out results/dec
  decode_fuzz.py --oracle CMD --port CMD --out DIR --seeds 20 --muts 50 \
      --selectors e05 --pool-save pool.jsonl
  decode_fuzz.py --oracle CMD --port CMD --pool-load pool.jsonl --out DIR2
  decode_fuzz.py --selfcheck --oracle ./oracle_probe --out DIR

Outputs per --out dir: findings.jsonl, summary.json, vectors/ (failing
mutant bytes + .meta sidecar with stream provenance).
"""

import argparse
import base64
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (DEFAULT_TIMEOUT, Side, dump_summary,
                    extract_dut_argvs, sha, structured_inputs,
                    write_finding)
from mutators import mutate_layered

KNOWN_FLAGS = frozenset(("--oracle", "--port", "--selfcheck", "--out",
                           "--seeds", "--seed-offset", "--selectors",
                           "--muts", "--layers", "--pool-save", "--pool-load",
                           "--timeout", "-h", "--help"))

SIZES_POOL = ([0, 1, 2, 3, 5, 8, 9, 16, 21, 22, 31, 32, 33, 63, 64, 65,
               100, 127, 128, 129, 255, 256, 257, 511, 512, 513, 1000,
               1024, 1025, 4095, 4096, 4097, 9999, 16384, 65536])


def build_pool(oracle, seeds, selectors, sizes):
    """Encode structured inputs via oracle. Returns (pool, oracle_bad)."""
    pool, bad = [], 0
    for seed in seeds:
        for input_id, data in structured_inputs(seed, sizes):
            for sel in selectors:
                st, out, det = oracle.run("enc", sel, data)
                if st != "ok":
                    bad += 1
                    continue
                pool.append({"input": input_id, "selector": sel,
                             "raw_len": len(data), "raw_sha": sha(data),
                             "stream": out})
    return pool, bad


def save_pool(path, pool):
    with open(path, "w") as fh:
        for row in pool:
            fh.write(json.dumps({
                "input": row["input"], "selector": hex(row["selector"]),
                "raw_len": row["raw_len"], "raw_sha": row["raw_sha"],
                "stream_b64": base64.b64encode(row["stream"]).decode()}) + "\n")


def load_pool(path):
    pool = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            pool.append({"input": r["input"],
                         "selector": int(r["selector"], 16),
                         "raw_len": r["raw_len"], "raw_sha": r["raw_sha"],
                         "stream": base64.b64decode(r["stream_b64"])})
    return pool


def compare_dec(oracle, port, sel, mutant, raw_len, ctx, check):
    """Decode-compare one mutant on both sides. Returns findings."""
    F = []
    o_st, o_out, o_det = oracle.run("dec", sel, mutant, dec_size=raw_len)
    p_st, p_out, p_det = port.run("dec", sel, mutant, dec_size=raw_len)
    for side, st, det in (("oracle", o_st, o_det), ("port", p_st, p_det)):
        if st == "timeout":
            F.append(ctx | {"check": check, "bucket": "TIMEOUT", "side": side})
        elif st == "crash":
            F.append(ctx | {"check": check, "bucket": "CRASH", "side": side,
                            "detail": det[:200]})
    if F:
        return F
    if o_st == "refused" and p_st == "refused":
        return F
    if (o_st == "refused") != (p_st == "refused"):
        F.append(ctx | {"check": check, "bucket": "DEC_ZERO_ASYM",
                        "oracle": o_st, "port": p_st})
        return F
    if sha(o_out) != sha(p_out):
        F.append(ctx | {"check": check, "bucket": "DEC_DIFF",
                        "o_len": len(o_out), "p_len": len(p_out),
                        "o_sha": sha(o_out), "p_sha": sha(p_out)})
    else:
        # Agreement is not proof of stability: re-decode, must be identical.
        o2 = oracle.run("dec", sel, mutant, dec_size=raw_len)
        p2 = port.run("dec", sel, mutant, dec_size=raw_len)
        if o2[0] == "ok" and o2[1] != o_out:
            F.append(ctx | {"check": check, "bucket": "NONDET", "side": "oracle"})
        if p2[0] == "ok" and p2[1] != p_out:
            F.append(ctx | {"check": check, "bucket": "NONDET", "side": "port"})
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oracle", nargs="+", help="oracle CLI argv")
    ap.add_argument("--port", nargs="+", help="port CLI argv")
    ap.add_argument("--selfcheck", action="store_true",
                    help="oracle-vs-oracle sanity (no port needed)")
    ap.add_argument("--out", default="results-dec")
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--selectors", default="e05")
    ap.add_argument("--muts", type=int, default=50,
                    help="mutations per pool stream")
    ap.add_argument("--layers", type=int, default=1,
                    help="stacked mutations per mutant (1=single op)")
    ap.add_argument("--pool-save", help="write pool jsonl here")
    ap.add_argument("--pool-load", help="read pool jsonl (skips phase 1)")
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
    selectors = [int(x, 16) for x in a.selectors.split(",")]
    seeds = list(range(a.seed_offset, a.seed_offset + a.seeds))

    oracle, port = Side(oracle_argv, a.timeout), Side(port_argv, a.timeout)
    os.makedirs(a.out, exist_ok=True)
    vec_dir = os.path.join(a.out, "vectors")
    os.makedirs(vec_dir, exist_ok=True)

    if a.pool_load:
        pool = load_pool(a.pool_load)
        pool_bad = 0
        seeds = []  # pool defines the corpus; --seeds ignored in load mode
    else:
        pool, pool_bad = build_pool(oracle, seeds, selectors, SIZES_POOL)
        if a.pool_save:
            save_pool(a.pool_save, pool)

    counts, mutants = {}, 0
    t0 = time.time()
    with open(os.path.join(a.out, "findings.jsonl"), "w") as fh:
        for row in pool:
            sel = row["selector"]
            base = {"input": row["input"], "selector": hex(sel),
                    "raw_len": row["raw_len"], "raw_sha": row["raw_sha"],
                    "stream_len": len(row["stream"]),
                    "stream_sha": sha(row["stream"])}
            # Valid-stream sanity first (unmutated).
            vf = compare_dec(oracle, port, sel, row["stream"], row["raw_len"],
                             base | {"mut": "valid"}, "DEC_VALID")
            for f in vf:
                # Oracle failing its own valid bytes invalidates the pool row.
                if f["bucket"] in ("DEC_ZERO_ASYM", "DEC_DIFF") and \
                        f.get("oracle") == "refused":
                    f = dict(f, bucket="ORACLE_BAD")
                counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                write_finding(fh, f)
            rng = random.Random(hash((row["input"], sel)) & 0xFFFFFFFF)
            for m in range(a.muts):
                mname, mutant = mutate_layered(rng, row["stream"], m, a.layers)
                mutants += 1
                ctx = base | {"mut": mname, "mut_idx": m,
                              "mut_len": len(mutant), "mut_sha": sha(mutant)}
                for f in compare_dec(oracle, port, sel, mutant,
                                     row["raw_len"], ctx, "DEC_MUT"):
                    counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                    write_finding(fh, f)
                    vname = "%s-%s-m%d.bin" % (row["input"], hex(sel), m)
                    with open(os.path.join(vec_dir, vname), "wb") as vf2:
                        vf2.write(mutant)
                    with open(os.path.join(vec_dir, vname + ".meta"),
                              "w") as mf:
                        json.dump(ctx, mf)
    summary = {"pool_streams": len(pool), "pool_oracle_bad": pool_bad,
               "mutants": mutants, "buckets": counts,
               "seconds": round(time.time() - t0, 1),
               "seeds": [seeds[0], seeds[-1], len(seeds)] if seeds else [],
               "selectors": [hex(s) for s in selectors],
               "mode": "selfcheck" if a.selfcheck else "differential",
               "verdict": "PASS" if not counts else "FAIL"}
    dump_summary(a.out, summary)
    print(json.dumps(summary, indent=2))
    return 0 if summary["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
