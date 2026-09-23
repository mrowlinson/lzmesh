#!/usr/bin/env python3
"""decbattery — DECODER-ONLY Stage-6 cross-test (Apple-encodes → port-decodes).

Reuses the FROZEN scaffold framework (Side adapter, taxonomy buckets) without
editing it, and the batterycorpus manifest inputs. Encoder lane still building,
so no port encode exists: oracle encodes, BOTH sides decode oracle bytes.

Cell per (seed, input, selector):
    A      = oracle_enc(input)                      # Apple dlopen encode
    DEC_A  = oracle_dec(A) vs port_dec(A)           # decode Apple bytes
    CROSS  = port_dec(A) == input                   # correctness vs original
Refusal asymmetry / byte diffs / cross failures classify per scaffold
taxonomy (DEC_DIFF, DEC_ZERO_ASYM, CROSS_FAIL, ORACLE_BAD, CRASH, TIMEOUT).
ENC_* buckets are N/A by design (no port encoder); oracle-side encode
refusals count as agreed-skip info, never as port findings.

Adv tier: 45 forged kind=dec vectors fed to both decoders, accept/reject
compared (same buckets, check DEC_ADV). Corpus `expect` recorded as info.

Usage:
    python3 decbattery.py --tier enc --seed-offset 0 --seeds 8 --out ch0
    python3 decbattery.py --tier adv --out adv
    python3 decbattery.py --merge ch0 ch1 ... --out results
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time

sys.dont_write_bytecode = True

SCAFFOLD_BATTERY = ("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6scaf"
                     "/battery/battery.py")
CORPUS_DIR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus"
MANIFEST = os.path.join(CORPUS_DIR, "manifest.json")
HERE = os.path.dirname(os.path.abspath(__file__))
ORACLE_CLI = os.path.join(HERE, "oracle_probe")
PORT_CLI = os.path.join(HERE, "port_cli")

ADV_DEC_SIZE = 16777216  # S3.13 control decodes to 16 MiB; uniform budget

sys.path.insert(0, CORPUS_DIR)
import corpus_adapter as ca  # noqa: E402


def load_scaffold():
    spec = importlib.util.spec_from_file_location("stage6_battery",
                                                  SCAFFOLD_BATTERY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bat = load_scaffold()


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def run_dec_cell(oracle, port, selector, input_id, data):
    """Decode-only cell. Returns (findings, info)."""
    F = []
    info = {"input": input_id, "size": len(data),
            "selector": hex(selector)}
    ctx = dict(info)
    o_enc = oracle.run("enc", selector, data)
    if o_enc[0] == "timeout":
        F.append(ctx | {"check": "ENC", "bucket": "TIMEOUT", "side": "oracle"})
        return F, info
    if o_enc[0] == "crash":
        F.append(ctx | {"check": "ENC", "bucket": "CRASH", "side": "oracle",
                        "detail": o_enc[1][:200].decode("utf8", "replace")})
        return F, info
    if o_enc[0] == "refused":
        info["oracle_enc"] = "refused"
        return F, info  # agreed skip: no Apple bytes to decode
    A = o_enc[1]
    info["oracle_enc"] = "ok"
    info["apple_len"] = len(A)
    info["apple_tag"] = f"{A[0]:#04x}" if len(A) else "empty"

    o_dec = oracle.run("dec", selector, A, dec_size=len(data))
    p_dec = port.run("dec", selector, A, dec_size=len(data))
    for tag, res in (("oracle", o_dec), ("port", p_dec)):
        if res[0] == "timeout":
            F.append(ctx | {"check": "DEC_A", "bucket": "TIMEOUT",
                            "side": tag, "apple_len": len(A)})
        elif res[0] == "crash":
            F.append(ctx | {"check": "DEC_A", "bucket": "CRASH", "side": tag,
                            "apple_len": len(A),
                            "detail": res[1][:200].decode("utf8", "replace")})
    if any(f.get("check") == "DEC_A" and
           f["bucket"] in ("CRASH", "TIMEOUT") for f in F):
        return F, info
    if (o_dec[0] == "refused") != (p_dec[0] == "refused"):
        F.append(ctx | {"check": "DEC_A", "bucket": "DEC_ZERO_ASYM",
                        "oracle": o_dec[0], "port": p_dec[0],
                        "apple_len": len(A),
                        "apple_tag": info["apple_tag"],
                        "apple_sha": sha(A)})
        return F, info
    if o_dec[0] == "refused":
        info["agree"] = "both-refused"
        return F, info
    if sha(o_dec[1]) != sha(p_dec[1]):
        F.append(ctx | {"check": "DEC_A", "bucket": "DEC_DIFF",
                        "o_len": len(o_dec[1]), "p_len": len(p_dec[1]),
                        "o_sha": sha(o_dec[1]), "p_sha": sha(p_dec[1]),
                        "apple_len": len(A), "apple_tag": info["apple_tag"]})
    if o_dec[1] != data:
        F.append(ctx | {"check": "DEC_A", "bucket": "ORACLE_BAD",
                        "got_len": len(o_dec[1]), "apple_len": len(A)})
    if p_dec[1] != data:
        F.append(ctx | {"check": "DEC_A", "bucket": "CROSS_FAIL",
                        "side": "port", "got_len": len(p_dec[1]),
                        "apple_len": len(A), "apple_tag": info["apple_tag"]})
    if not F:
        info["agree"] = "identical"
    return F, info


def run_adv_cell(oracle, port, selector, rec, blob):
    """One forged vector through both decoders. Returns (findings, info)."""
    F = []
    ctx = {"input": rec["id"], "size": len(blob), "selector": hex(selector),
           "expect": rec["expect"]}
    info = dict(ctx)
    o_dec = oracle.run("dec", selector, blob, dec_size=ADV_DEC_SIZE)
    p_dec = port.run("dec", selector, blob, dec_size=ADV_DEC_SIZE)
    info["oracle"] = o_dec[0]
    info["port"] = p_dec[0]
    for tag, res in (("oracle", o_dec), ("port", p_dec)):
        if res[0] == "timeout":
            F.append(ctx | {"check": "DEC_ADV", "bucket": "TIMEOUT",
                            "side": tag})
        elif res[0] == "crash":
            F.append(ctx | {"check": "DEC_ADV", "bucket": "CRASH", "side": tag,
                            "detail": res[1][:200].decode("utf8", "replace")})
    if F:
        return F, info
    if (o_dec[0] == "refused") != (p_dec[0] == "refused"):
        F.append(ctx | {"check": "DEC_ADV", "bucket": "DEC_ZERO_ASYM",
                        "oracle": o_dec[0], "port": p_dec[0]})
        if o_dec[0] == "ok":
            F[-1]["o_len"] = len(o_dec[1])
            F[-1]["o_sha"] = sha(o_dec[1])
        else:
            F[-1]["p_len"] = len(p_dec[1])
            F[-1]["p_sha"] = sha(p_dec[1])
        return F, info
    if o_dec[0] == "refused":
        info["agree"] = "both-refused"
        return F, info
    info["o_len"] = len(o_dec[1])
    info["p_len"] = len(p_dec[1])
    if sha(o_dec[1]) != sha(p_dec[1]):
        F.append(ctx | {"check": "DEC_ADV", "bucket": "DEC_DIFF",
                        "o_len": len(o_dec[1]), "p_len": len(p_dec[1]),
                        "o_sha": sha(o_dec[1]), "p_sha": sha(p_dec[1])})
    else:
        info["agree"] = "identical"
    return F, info


def tier_enc(a):
    man = ca.load_manifest(a.manifest)
    oracle = bat.Side([a.oracle], a.timeout)
    port = bat.Side(a.port, a.timeout)
    os.makedirs(a.out, exist_ok=True)
    vec_dir = os.path.join(a.out, "vectors")
    os.makedirs(vec_dir, exist_ok=True)
    counts, cells, skipped = {}, 0, 0
    tag_hist, asym_by_tag, agree = {}, {}, 0
    seeds = list(range(a.seed_offset, a.seed_offset + a.seeds))
    t0 = time.time()
    with open(os.path.join(a.out, "findings.jsonl"), "w") as fh:
        for seed in seeds:
            st0 = time.time()
            for input_id, data in ca.iter_seed(man, seed):
                for sel in a.selectors:
                    cells += 1
                    found, info = run_dec_cell(oracle, port, sel,
                                               input_id, data)
                    if info.get("oracle_enc") == "refused":
                        skipped += 1
                    if info.get("apple_tag"):
                        tag_hist[info["apple_tag"]] = \
                            tag_hist.get(info["apple_tag"], 0) + 1
                    if info.get("agree"):
                        agree += 1
                    for f in found:
                        counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                        fh.write(json.dumps(f) + "\n")
                        if f["bucket"] == "DEC_ZERO_ASYM":
                            t = f.get("apple_tag", "?")
                            asym_by_tag[t] = asym_by_tag.get(t, 0) + 1
                    if found:
                        for sel2 in {f["selector"] for f in found}:
                            with open(os.path.join(
                                    vec_dir,
                                    f"{input_id}-{sel2}.bin"), "wb") as vf:
                                vf.write(data)
            fh.flush()
            el = time.time() - st0
            print(f"seed {seed}: {el:.1f}s cells={cells} "
                  f"findings={sum(counts.values())} agree={agree} "
                  f"skipped={skipped} buckets={counts}", flush=True)
    fails = sum(n for b, n in counts.items() if b in bat.FAIL_BUCKETS)
    summary = {"cells": cells, "fail_findings": fails, "buckets": counts,
               "agree_cells": agree, "oracle_enc_refused": skipped,
               "apple_tag_hist": tag_hist, "asym_by_apple_tag": asym_by_tag,
               "seconds": round(time.time() - t0, 1), "tier": "dec-enc",
               "seeds": [seeds[0], seeds[-1], len(seeds)],
               "selectors": [hex(s) for s in a.selectors],
               "verdict": "PASS" if fails == 0 else "FAIL"}
    with open(os.path.join(a.out, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps(summary, indent=2))
    return summary


def tier_adv(a):
    man = ca.load_manifest(a.manifest)
    oracle = bat.Side([a.oracle], a.timeout)
    port = bat.Side(a.port, a.timeout)
    os.makedirs(a.out, exist_ok=True)
    counts, cells = {}, 0
    rows = []
    t0 = time.time()
    with open(os.path.join(a.out, "findings.jsonl"), "w") as fh:
        for rec in man["adversarial"]:
            blob = ca.load_adv(rec)
            for sel in a.selectors:
                cells += 1
                found, info = run_adv_cell(oracle, port, sel, rec, blob)
                rows.append(info | {"nfind": len(found)})
                for f in found:
                    counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                    fh.write(json.dumps(f) + "\n")
                print(f"{rec['id']} {hex(sel)}: oracle={info['oracle']} "
                      f"port={info['port']} expect={rec['expect']} "
                      f"findings={len(found)}", flush=True)
    fails = sum(n for b, n in counts.items() if b in bat.FAIL_BUCKETS)
    summary = {"cells": cells, "fail_findings": fails, "buckets": counts,
               "seconds": round(time.time() - t0, 1), "tier": "dec-adv",
               "selectors": [hex(s) for s in a.selectors],
               "verdict": "PASS" if fails == 0 else "FAIL", "cells_info": rows}
    with open(os.path.join(a.out, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps({k: v for k, v in summary.items()
                      if k != "cells_info"}, indent=2))
    return summary


def tier_merge(a):
    counts, cells, agree, skipped = {}, 0, 0, 0
    tag_hist, asym_by_tag = {}, {}
    secs, details = 0.0, []
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "findings.jsonl"), "w") as out:
        for d in a.dirs:
            with open(os.path.join(d, "summary.json")) as fh:
                s = json.load(fh)
            details.append({d: s["buckets"]})
            cells += s["cells"]
            agree += s.get("agree_cells", 0)
            skipped += s.get("oracle_enc_refused", 0)
            secs += s.get("seconds", 0)
            for k, v in s["buckets"].items():
                counts[k] = counts.get(k, 0) + v
            for k, v in s.get("apple_tag_hist", {}).items():
                tag_hist[k] = tag_hist.get(k, 0) + v
            for k, v in s.get("asym_by_apple_tag", {}).items():
                asym_by_tag[k] = asym_by_tag.get(k, 0) + v
            with open(os.path.join(d, "findings.jsonl")) as fh:
                out.write(fh.read())
    fails = sum(n for b, n in counts.items() if b in bat.FAIL_BUCKETS)
    summary = {"cells": cells, "fail_findings": fails, "buckets": counts,
               "agree_cells": agree, "oracle_enc_refused": skipped,
               "apple_tag_hist": tag_hist, "asym_by_apple_tag": asym_by_tag,
               "seconds": round(secs, 1), "tier": "dec-enc-merged",
               "parts": details,
               "verdict": "PASS" if fails == 0 else "FAIL"}
    with open(os.path.join(a.out, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps(summary, indent=2))
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", required=True,
                    choices=("enc", "adv", "merge"))
    ap.add_argument("--oracle", default=ORACLE_CLI)
    ap.add_argument("--port", nargs="+", default=[PORT_CLI])
    ap.add_argument("--out", default="results")
    ap.add_argument("--manifest", default=MANIFEST)
    ap.add_argument("--seeds", type=int, default=77)
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--selectors", default="e00,e01,e05,e09")
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("dirs", nargs="*", help="chunk dirs for --tier merge")
    a = ap.parse_args()
    a.selectors = [int(x, 16) for x in a.selectors.split(",")]
    if a.tier == "enc":
        s = tier_enc(a)
    elif a.tier == "adv":
        s = tier_adv(a)
    else:
        s = tier_merge(a)
    return 0 if s["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())