#!/usr/bin/env python3
"""fullrun — FULL 77-seed divergence battery (Apple-vs-port, both directions).

Corpus: batterycorpus (14,938 enc inputs, 77 seeds) x selectors e00,e01,e05,e09
        = 59,752 cells + 45 adversarial x 4 selectors = 180 adv cells.
Oracle enc bytes: oraclecache zips (validated per-cell by input sha256 +
        live spot re-encodes per seed per selector through oracle_probe CLI).
All decode/cross/roundtrip/determinism checks: LIVE via CLI contract
        (oracle_probe built from scaffold oracle_probe.c, port_cli under test).
Cell logic mirrors scaffold battery.run_cell exactly (ENC/DEC_A/DEC_P/ROUND/
DETERM, same taxonomy buckets); only oracle_enc byte production is cached.

Checkpoint: per-seed state file, findings flushed per row, resume supported.
Outputs (OUT dir): findings.jsonl, summary.json, vectors/, adv_findings.jsonl,
        checkpoints/, cache_audit.json, run.log.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
import zipfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp"
BATTERY_PY = CLEAN + "/portrepo/tests/battery/battery.py"
CORPUS_DIR = CLEAN + "/batterycorpus"
CACHE_DIR = CLEAN + "/oraclecache"
sys.path.insert(0, CORPUS_DIR)
import corpus_adapter as ca  # noqa: E402

FAIL_BUCKETS = {"ENC_DIFF", "ENC_ZERO_ASYM", "DEC_DIFF", "DEC_ZERO_ASYM",
                "CROSS_FAIL", "ROUNDTRIP_FAIL", "ORACLE_BAD", "NONDET",
                "CRASH", "TIMEOUT"}


def load_battery():
    spec = importlib.util.spec_from_file_location("scaf_battery", BATTERY_PY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


class CacheOracle:
    """Oracle enc from cache zips; dec + spot-enc live via CLI argv."""

    def __init__(self, cli_argv, cache, zips, timeout=60):
        self.cli = cli_argv
        self.cache = cache  # (input_id, level) -> cell record
        self.zips = zips
        self.timeout = timeout
        self.live_enc = 0

    def _cli_run(self, op, selector, data, dec_size=None):
        import os as _os
        cmd = self.cli + [op, format(selector, "x")]
        env = None
        if op == "dec":
            env = dict(_os.environ, DECODE_SIZE=str((dec_size or 0) + 1024))
        try:
            p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, timeout=self.timeout,
                               env=env)
        except subprocess.TimeoutExpired:
            return ("timeout", b"")
        if p.returncode == 0:
            return ("ok", p.stdout)
        if p.returncode == 10:
            return ("refused", b"")
        return ("crash", p.stderr[:512])

    def enc_cached(self, input_id, level, data):
        """(status, blob) with per-cell input-sha validation. status ok/refused/cache-miss."""
        cell = self.cache.get((input_id, level))
        if cell is None:
            return ("cache-miss", b"")
        if cell["input_sha"] != sha(data):
            return ("cache-miss", b"")
        if cell["output_sha"] is None:
            return ("refused", b"")
        blob = self.zips[level].read("%s.%s.bin" % (input_id, level))
        if sha(blob) != cell["output_sha"]:
            return ("cache-miss", b"")
        return ("ok", blob)

    def live_enc_check(self, selector, data):
        self.live_enc += 1
        return self._cli_run("enc", selector, data)

    def dec_live(self, selector, blob, dec_size):
        return self._cli_run("dec", selector, blob, dec_size=dec_size)


def run_cell_cached(bat, oracle, port, selector, level, input_id, data):
    """Mirror of scaffold run_cell with oracle_enc from validated cache.

    Checks executed live: port enc, DEC_A (both live), DEC_P (both live),
    ROUND (both live), DETERM port live. Oracle enc bytes cached (audited);
    oracle DETERM covered by cache audit (live re-encodes equal cache bytes).
    Returns list of finding dicts (same schema as scaffold).
    """
    F = []
    ctx = {"input": input_id, "size": len(data), "selector": hex(selector)}

    o_st, o_blob = oracle.enc_cached(input_id, level, data)
    if o_st == "cache-miss":
        F.append(ctx | {"check": "ENC", "bucket": "CRASH", "side": "oracle-cache",
                        "detail": "cache miss/sha-mismatch — campaign INVALID"})
        return F
    o_enc = (o_st, o_blob)
    p_enc = port.run("enc", selector, data)

    for tag, res in (("port", p_enc),):
        if res[0] == "timeout":
            F.append(ctx | {"check": "ENC", "bucket": "TIMEOUT", "side": tag})
        elif res[0] == "crash":
            F.append(ctx | {"check": "ENC", "bucket": "CRASH", "side": tag,
                            "detail": res[1][:200].decode("utf8", "replace")})
    if F and any(f["bucket"] in ("CRASH", "TIMEOUT") for f in F):
        return F

    if o_enc[0] == "refused" and p_enc[0] == "refused":
        return F
    if (o_enc[0] == "refused") != (p_enc[0] == "refused"):
        F.append(ctx | {"check": "ENC", "bucket": "ENC_ZERO_ASYM",
                        "oracle": o_enc[0], "port": p_enc[0]})
        return F
    if sha16(o_enc[1]) != sha16(p_enc[1]):
        F.append(ctx | {"check": "ENC", "bucket": "ENC_DIFF",
                        "o_len": len(o_enc[1]), "p_len": len(p_enc[1]),
                        "o_sha": sha16(o_enc[1]), "p_sha": sha16(p_enc[1])})

    for label, blob in (("DEC_A", o_enc[1]), ("DEC_P", p_enc[1])):
        o_dec = oracle.dec_live(selector, blob, len(data))
        p_dec = port.run("dec", selector, blob, dec_size=len(data))
        for tag, res in (("oracle", o_dec), ("port", p_dec)):
            if res[0] == "timeout":
                F.append(ctx | {"check": label, "bucket": "TIMEOUT", "side": tag})
            elif res[0] == "crash":
                F.append(ctx | {"check": label, "bucket": "CRASH", "side": tag})
        if any(f.get("check") == label and f["bucket"] in ("CRASH", "TIMEOUT")
               for f in F):
            continue
        if (o_dec[0] == "refused") != (p_dec[0] == "refused"):
            F.append(ctx | {"check": label, "bucket": "DEC_ZERO_ASYM",
                            "oracle": o_dec[0], "port": p_dec[0]})
            continue
        if o_dec[0] == "refused":
            continue
        if sha16(o_dec[1]) != sha16(p_dec[1]):
            F.append(ctx | {"check": label, "bucket": "DEC_DIFF",
                            "o_len": len(o_dec[1]), "p_len": len(p_dec[1]),
                            "o_sha": sha16(o_dec[1]), "p_sha": sha16(p_dec[1])})
        if o_dec[1] != data and label == "DEC_A":
            F.append(ctx | {"check": label, "bucket": "ORACLE_BAD",
                            "got_len": len(o_dec[1])})
        if p_dec[1] != data:
            F.append(ctx | {"check": label, "bucket": "CROSS_FAIL",
                            "side": "port", "got_len": len(p_dec[1])})
        if o_dec[1] != data and label == "DEC_P":
            F.append(ctx | {"check": label, "bucket": "CROSS_FAIL",
                            "side": "oracle-on-port-bytes",
                            "got_len": len(o_dec[1])})

    for tag, enc in (("oracle", o_enc), ("port", p_enc)):
        if tag == "oracle":
            dec = oracle.dec_live(selector, enc[1], len(data))
        else:
            dec = port.run("dec", selector, enc[1], dec_size=len(data))
        if dec[0] == "ok" and dec[1] != data:
            F.append(ctx | {"check": "ROUND", "bucket":
                            "ORACLE_BAD" if tag == "oracle" else "ROUNDTRIP_FAIL",
                            "side": tag})

    p_enc2 = port.run("enc", selector, data)
    if p_enc2[0] == "ok" and p_enc2[1] != p_enc[1]:
        F.append(ctx | {"check": "DETERM", "bucket": "NONDET", "side": "port"})

    return F


def run_adv_cell(oracle_cli, port, bat, selector, level, aid, blob, expect):
    """Decode-only adversarial cell. DECODE_SIZE slack covers 16MiB control."""
    F = []
    ctx = {"input": aid, "size": len(blob), "selector": hex(selector),
           "tier": "adv", "expect": expect}
    # control output size: s313 -> 16MiB; others unknown -> 16MiB slack cap
    cap = 16777216
    o_dec = oracle_cli._cli_run("dec", selector, blob, dec_size=cap)
    p_dec = port.run("dec", selector, blob, dec_size=cap)
    for tag, res in (("oracle", o_dec), ("port", p_dec)):
        if res[0] == "timeout":
            F.append(ctx | {"check": "ADV", "bucket": "TIMEOUT", "side": tag})
        elif res[0] == "crash":
            F.append(ctx | {"check": "ADV", "bucket": "CRASH", "side": tag})
    if any(f["bucket"] in ("CRASH", "TIMEOUT") for f in F):
        return F
    if (o_dec[0] == "refused") != (p_dec[0] == "refused"):
        F.append(ctx | {"check": "ADV", "bucket": "DEC_ZERO_ASYM",
                        "oracle": o_dec[0], "port": p_dec[0]})
        return F
    if o_dec[0] == "refused":
        return F
    if sha16(o_dec[1]) != sha16(p_dec[1]):
        F.append(ctx | {"check": "ADV", "bucket": "DEC_DIFF",
                        "o_len": len(o_dec[1]), "p_len": len(p_dec[1]),
                        "o_sha": sha16(o_dec[1]), "p_sha": sha16(p_dec[1])})
    if aid == "dec-s313-control":
        want = b"A" * 16777216
        if o_dec[1] != want:
            F.append(ctx | {"check": "ADV", "bucket": "ORACLE_BAD",
                            "got_len": len(o_dec[1])})
        if p_dec[1] != want:
            F.append(ctx | {"check": "ADV", "bucket": "CROSS_FAIL",
                            "side": "port", "got_len": len(p_dec[1])})
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oracle", required=True)
    ap.add_argument("--port", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--selectors", default="e00,e01,e05,e09")
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--seeds", default="0-76")
    a = ap.parse_args()
    lo, hi = [int(x) for x in a.seeds.split("-")]
    seeds = list(range(lo, hi + 1))
    selectors = [int(x, 16) for x in a.selectors.split(",")]
    lvname = {0xe00: "e00", 0xe01: "e01", 0xe05: "e05", 0xe09: "e09"}

    bat = load_battery()
    man = ca.load_manifest(os.path.join(CORPUS_DIR, "manifest.json"))
    assert man["version"] == "batterycorpus-v1"

    # cache index: (input_id, level) -> record
    cache = {}
    with open(os.path.join(CACHE_DIR, "manifest.json")) as f:
        oc = json.load(f)
    assert oc["version"] == "oraclecache-v1"
    for iid, lv, ish, osh, osz, ok, note in oc["cells"]:
        cache[(iid, lv)] = {"input_sha": ish, "output_sha": osh,
                            "out_size": osz, "dec_ok": ok}
    zips = {lv: zipfile.ZipFile(os.path.join(CACHE_DIR, lv + ".zip"))
            for lv in ("e00", "e01", "e05", "e09")}

    out = a.out
    os.makedirs(out, exist_ok=True)
    vec_dir = os.path.join(out, "vectors")
    ckpt_dir = os.path.join(out, "checkpoints")
    os.makedirs(vec_dir, exist_ok=True)
    os.makedirs(ckpt_dir, exist_ok=True)
    log = open(os.path.join(out, "run.log"), "a" if a.resume else "w")

    def say(s):
        s = "[%s] %s" % (time.strftime("%H:%M:%S"), s)
        print(s, flush=True)
        log.write(s + "\n")
        log.flush()

    port = bat.Side([a.port], a.timeout)
    oracle = CacheOracle([a.oracle], cache, zips, a.timeout)

    # --- Gate A: cache audit (live oracle re-encodes vs cache bytes) ---
    if not (a.resume and os.path.exists(os.path.join(out, "cache_audit.json"))):
        say("cache-audit: live spot re-encodes per seed per selector...")
        audit_ok = audit_n = 0
        audit_fail = []
        for seed in seeds:
            recs = [r for r in man["inputs"] if r["seed"] == seed]
            picks = [recs[0], recs[len(recs) // 2], recs[-1]]
            for rec in picks:
                data = ca.regen(rec)
                for sel in selectors:
                    lv = lvname[sel]
                    st, blob = oracle.live_enc_check(sel, data)
                    audit_n += 1
                    cst, cblob = oracle.enc_cached(rec["id"], lv, data)
                    if st == "ok" and cst == "ok" and blob == cblob:
                        audit_ok += 1
                    else:
                        audit_fail.append([rec["id"], lv, st, cst])
        # determinism half: re-run first pick per seed, must equal cache again
        for seed in seeds:
            rec = [r for r in man["inputs"] if r["seed"] == seed][0]
            data = ca.regen(rec)
            for sel in selectors:
                lv = lvname[sel]
                st, blob = oracle.live_enc_check(sel, data)
                audit_n += 1
                cst, cblob = oracle.enc_cached(rec["id"], lv, data)
                if st == "ok" and cst == "ok" and blob == cblob:
                    audit_ok += 1
                else:
                    audit_fail.append([rec["id"] + "#re", lv, st, cst])
        audit = {"live_enc": audit_n, "match": audit_ok,
                 "fail": audit_fail[:20], "n_fail": len(audit_fail)}
        json.dump(audit, open(os.path.join(out, "cache_audit.json"), "w"), indent=1)
        say("cache-audit: %d/%d live==cache" % (audit_ok, audit_n))
        if audit_fail:
            say("CACHE AUDIT FAILED — campaign INVALID, stopping")
            return 2
    else:
        say("cache-audit: reused existing (resume)")

    # --- Tier full: enc corpus ---
    done_seeds = set()
    if a.resume:
        for fn in os.listdir(ckpt_dir):
            if fn.startswith("seed-") and fn.endswith(".json"):
                done_seeds.add(int(fn[5:-5]))
        say("resume: %d seeds already done" % len(done_seeds))
    counts = {}
    if a.resume and os.path.exists(os.path.join(out, "counts.json")):
        counts = json.load(open(os.path.join(out, "counts.json")))
    cells = 0
    if a.resume and os.path.exists(os.path.join(out, "counts.json")):
        cells = sum(1 for _ in [])  # recomputed below from checkpoints
        cells = 0
        for fn in os.listdir(ckpt_dir):
            if fn.startswith("seed-"):
                d = json.load(open(os.path.join(ckpt_dir, fn)))
                cells += d.get("cells", 0)
    fh = open(os.path.join(out, "findings.jsonl"), "a" if a.resume else "w")
    t0 = time.time()
    # expected cells per seed (for coverage gate)
    per_seed_inputs = {}
    for seed in seeds:
        per_seed_inputs[seed] = sum(1 for r in man["inputs"] if r["seed"] == seed)
    for seed in seeds:
        if seed in done_seeds:
            continue
        s_cells = 0
        s_find = 0
        for rec in man["inputs"]:
            if rec["seed"] != seed:
                continue
            data = ca.regen(rec)
            for sel in selectors:
                lv = lvname[sel]
                cells += 1
                s_cells += 1
                found = run_cell_cached(bat, oracle, port, sel, lv, rec["id"], data)
                for f in found:
                    f["seed"] = seed
                    counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                    fh.write(json.dumps(f) + "\n")
                    s_find += 1
                    with open(os.path.join(
                            vec_dir, "%s-%s.bin" % (rec["id"], lv)), "wb") as vf:
                        vf.write(data)
                fh.flush()
        json.dump({"seed": seed, "cells": s_cells, "findings": s_find,
                   "elapsed": round(time.time() - t0, 1)},
                  open(os.path.join(ckpt_dir, "seed-%02d.json" % seed), "w"))
        json.dump(counts, open(os.path.join(out, "counts.json"), "w"), indent=1)
        say("seed %02d done cells=%d findings=%d buckets=%s elapsed=%.0fs"
            % (seed, s_cells, s_find, counts, time.time() - t0))

    # --- Tier adv: 45 forged vectors x selectors ---
    adv_cells = 0
    adv_fh = open(os.path.join(out, "adv_findings.jsonl"),
                  "a" if a.resume and os.path.exists(os.path.join(out, "adv_done.json")) else "w")
    adv_already = a.resume and os.path.exists(os.path.join(out, "adv_done.json"))
    if not adv_already:
        for rec in man["adversarial"]:
            blob = ca.load_adv(rec, CORPUS_DIR)
            for sel in selectors:
                lv = lvname[sel]
                adv_cells += 1
                found = run_adv_cell(oracle, port, bat, sel, lv, rec["id"],
                                     blob, rec["expect"])
                for f in found:
                    counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                    fh.write(json.dumps(f) + "\n")
                    adv_fh.write(json.dumps(f) + "\n")
                    with open(os.path.join(
                            vec_dir, "%s-%s.bin" % (rec["id"], lv)), "wb") as vf:
                        vf.write(blob)
                fh.flush()
                adv_fh.flush()
        json.dump({"adv_cells": adv_cells},
                  open(os.path.join(out, "adv_done.json"), "w"))
        say("adv done cells=%d" % adv_cells)
    else:
        adv_cells = json.load(open(os.path.join(out, "adv_done.json")))["adv_cells"]
        say("adv reused (resume) cells=%d" % adv_cells)

    fh.close()
    adv_fh.close()
    fails = sum(n for b, n in counts.items() if b in FAIL_BUCKETS)
    expected = sum(per_seed_inputs[s] for s in seeds) * len(selectors)
    summary = {"cells": cells, "expected_cells": expected,
               "adv_cells": adv_cells, "expected_adv": 45 * len(selectors),
               "fail_rows": fails, "buckets": counts,
               "seconds": round(time.time() - t0, 1),
               "tier": "full-batterycorpus", "seeds": [seeds[0], seeds[-1], len(seeds)],
               "selectors": [hex(s) for s in selectors],
               "skipped": expected - cells,
               "verdict": "PASS" if fails == 0 and expected == cells else "FAIL"}
    json.dump(summary, open(os.path.join(out, "summary.json"), "w"), indent=2)
    say("SUMMARY " + json.dumps(summary))
    return 0 if summary["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
