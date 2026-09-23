#!/usr/bin/env python3
"""Fuzzharness selftest: all harnesses vs mock DUTs, zero Apple/codec.

Matrix (each row asserts an expected verdict + bucket):
  E1 encode mock vs mock                 PASS, no findings
  E2 encode mock vs mock+enc-diff        FAIL, ENC_DIFF
  E3 encode mock vs mock+refuse-enc      FAIL, ENC_ZERO_ASYM
  D1 decode mock vs mock                 PASS, no findings (+ pool save/load)
  D2 decode mock vs mock+dec-diff        FAIL, DEC_DIFF
  C1 crash probe vs mock+segv + CRASH    FAIL, CRASH/SIGSEGV finding
  C2 crash probe vs mock+timeout + SLOW  FAIL, TIMEOUT finding
  C3 crash probe vs clean mock           PASS

Plus oracle smoke when libcompression dlopens (recorded, non-blocking):
  O1 build oracle_probe copy, enc+dec one input, expect round-trip.

Writes selftest.log in this dir. Exit 0 all green, 1 any red.
Stdlib only.
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOCK = [sys.executable, os.path.join(HERE, "mock_dut.py")]
LOG = None


def log(msg):
    print(msg, flush=True)
    LOG.write(msg + "\n")
    LOG.flush()


def run(cmd, **kw):
    return subprocess.run(cmd, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, timeout=300, **kw)


def summary_of(out_dir):
    with open(os.path.join(out_dir, "summary.json")) as fh:
        return json.load(fh)


def buckets_of(out_dir):
    counts = {}
    with open(os.path.join(out_dir, "findings.jsonl")) as fh:
        for line in fh:
            line = line.strip()
            if line:
                b = json.loads(line)["bucket"]
                counts[b] = counts.get(b, 0) + 1
    return counts


def fresh(d):
    p = os.path.join(HERE, d)
    shutil.rmtree(p, ignore_errors=True)
    return p


PASS = True


def check(name, cond, detail=""):
    global PASS
    log("  [%s] %s %s" % ("ok" if cond else "RED", name, detail))
    if not cond:
        PASS = False


def t_encode():
    log("E1: encode mock vs mock (expect PASS)...")
    out = fresh("tmp-st-enc-pass")
    r = run([sys.executable, "encode_fuzz.py",
             "--oracle"] + MOCK + ["--port"] + MOCK +
            ["--out", out, "--seeds", "2", "--sizes", "smoke",
             "--selectors", "e05"], cwd=HERE)
    s = summary_of(out)
    check("E1 verdict PASS", s["verdict"] == "PASS", str(s))

    log("E2: encode mock vs enc-diff (expect FAIL/ENC_DIFF)...")
    out = fresh("tmp-st-enc-diff")
    bad = MOCK + ["--sabotage", "enc-diff"]
    r = run([sys.executable, "encode_fuzz.py",
             "--oracle"] + MOCK + ["--port"] + bad +
            ["--out", out, "--seeds", "2", "--sizes", "smoke",
             "--selectors", "e05"], cwd=HERE)
    s = summary_of(out)
    check("E2 verdict FAIL", s["verdict"] == "FAIL", str(s.get("buckets")))
    check("E2 has ENC_DIFF", s.get("buckets", {}).get("ENC_DIFF", 0) > 0)

    log("E3: encode mock vs refuse-enc (expect FAIL/ENC_ZERO_ASYM)...")
    out = fresh("tmp-st-enc-ref")
    bad = MOCK + ["--sabotage", "refuse-enc"]
    r = run([sys.executable, "encode_fuzz.py",
             "--oracle"] + MOCK + ["--port"] + bad +
            ["--out", out, "--seeds", "1", "--sizes", "smoke",
             "--selectors", "e05", "--no-cross"], cwd=HERE)
    s = summary_of(out)
    check("E3 verdict FAIL", s["verdict"] == "FAIL", str(s.get("buckets")))
    check("E3 has ENC_ZERO_ASYM",
          s.get("buckets", {}).get("ENC_ZERO_ASYM", 0) > 0)


def t_decode():
    log("D1: decode mock vs mock (expect PASS) + pool save/load...")
    out = fresh("tmp-st-dec-pass")
    pool = os.path.join(HERE, "tmp-st-pool.jsonl")
    if os.path.exists(pool):
        os.remove(pool)
    r = run([sys.executable, "decode_fuzz.py",
             "--oracle"] + MOCK + ["--port"] + MOCK +
            ["--out", out, "--seeds", "2", "--muts", "20",
             "--selectors", "e05", "--pool-save", pool], cwd=HERE)
    s = summary_of(out)
    check("D1 verdict PASS", s["verdict"] == "PASS", str(s))
    check("D1 pool nonempty", s.get("pool_streams", 0) > 0)
    out2 = fresh("tmp-st-dec-reload")
    r = run([sys.executable, "decode_fuzz.py",
             "--oracle"] + MOCK + ["--port"] + MOCK +
            ["--out", out2, "--muts", "5", "--pool-load", pool], cwd=HERE)
    s2 = summary_of(out2)
    check("D1 reload PASS", s2["verdict"] == "PASS", str(s2))

    log("D2: decode mock vs dec-diff (expect FAIL/DEC_DIFF)...")
    out = fresh("tmp-st-dec-diff")
    bad = MOCK + ["--sabotage", "dec-diff"]
    r = run([sys.executable, "decode_fuzz.py",
             "--oracle"] + MOCK + ["--port"] + bad +
            ["--out", out, "--seeds", "1", "--muts", "20",
             "--selectors", "e05"], cwd=HERE)
    s = summary_of(out)
    check("D2 verdict FAIL", s["verdict"] == "FAIL", str(s.get("buckets")))
    check("D2 has DEC_DIFF", s.get("buckets", {}).get("DEC_DIFF", 0) > 0)


def t_crash():
    log("C1: crash probe vs segv mock + CRASH bytes (expect CRASH/SIGSEGV)...")
    out = fresh("tmp-st-crash-segv")
    seed = os.path.join(HERE, "tmp-st-crash.bin")
    with open(seed, "wb") as fh:
        fh.write(b"xxCRASHxx")
    bad = MOCK + ["--sabotage", "segv"]
    r = run([sys.executable, "crash_harness.py", "--cmd"] + bad +
            ["--op", "enc", "--selector", "e05", "--input", seed,
             "--out", out], cwd=HERE)
    s = summary_of(out)
    b = buckets_of(out)
    check("C1 verdict FAIL", s["verdict"] == "FAIL", str(b))
    with open(os.path.join(out, "findings.jsonl")) as fh:
        det = fh.read()
    check("C1 names SIGSEGV", "SIGSEGV" in det, det[:160])

    log("C2: crash probe vs timeout mock + SLOW bytes (expect TIMEOUT)...")
    out = fresh("tmp-st-crash-to")
    seed = os.path.join(HERE, "tmp-st-slow.bin")
    with open(seed, "wb") as fh:
        fh.write(b"xxSLOWxx")
    bad = MOCK + ["--sabotage", "timeout"]
    r = run([sys.executable, "crash_harness.py", "--cmd"] + bad +
            ["--op", "enc", "--selector", "e05", "--input", seed,
             "--timeout", "2", "--out", out], cwd=HERE)
    s = summary_of(out)
    b = buckets_of(out)
    check("C2 verdict FAIL", s["verdict"] == "FAIL", str(b))
    check("C2 has TIMEOUT", b.get("TIMEOUT", 0) > 0)

    log("C3: crash probe vs clean mock (expect PASS)...")
    out = fresh("tmp-st-crash-ok")
    seed = os.path.join(HERE, "tmp-st-clean.bin")
    with open(seed, "wb") as fh:
        fh.write(b"hello-clean-input")
    r = run([sys.executable, "crash_harness.py", "--cmd"] + MOCK +
            ["--op", "enc", "--selector", "e05", "--input", seed,
             "--out", out], cwd=HERE)
    s = summary_of(out)
    check("C3 verdict PASS", s["verdict"] == "PASS", str(s))


def t_oracle():
    log("O1: oracle smoke (non-blocking, recorded only)...")
    src = os.path.join(HERE, "oracle_probe.c")
    exe = os.path.join(HERE, "oracle_probe")
    if not os.path.exists(src):
        log("  [skip] no oracle_probe.c vendored copy; run procedure covers it")
        return
    r = run(["cc", "-O2", "-o", exe, src])
    if r.returncode != 0 or not os.path.exists(exe):
        log("  [skip] oracle_probe build failed: %s" % r.stdout[:200])
        return
    inp = b"oracle-smoke-payload-12345" * 4
    e = subprocess.run([exe, "enc", "e05"], input=inp,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=30)
    if e.returncode != 0:
        log("  [unavailable] oracle enc refused/failed rc=%d (build without "
            "LZMESH?); fuzzers still run vs mocks" % e.returncode)
        return
    env = dict(os.environ, DECODE_SIZE=str(len(inp) + 1024))
    d = subprocess.run([exe, "dec", "e05"], input=e.stdout,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=30, env=env)
    if d.returncode == 0 and d.stdout == inp:
        log("  [ok] oracle round-trip %d -> %d bytes" % (len(inp), len(e.stdout)))
    else:
        log("  [unavailable] oracle round-trip mismatch rc=%d" % d.returncode)


def main():
    global LOG
    with open(os.path.join(HERE, "selftest.log"), "w") as fh:
        LOG = fh
        log("fuzzharness selftest — mock DUTs, zero Apple/codec")
        t_encode()
        t_decode()
        t_crash()
        t_oracle()
        log("SELFTEST %s" % ("GREEN" if PASS else "RED"))
    for d in ("tmp-st-enc-pass", "tmp-st-enc-diff", "tmp-st-enc-ref",
              "tmp-st-dec-pass", "tmp-st-dec-reload", "tmp-st-dec-diff",
              "tmp-st-crash-segv", "tmp-st-crash-to", "tmp-st-crash-ok"):
        shutil.rmtree(os.path.join(HERE, d), ignore_errors=True)
    for f in ("tmp-st-pool.jsonl", "tmp-st-crash.bin", "tmp-st-slow.bin",
              "tmp-st-clean.bin"):
        try:
            os.remove(os.path.join(HERE, f))
        except OSError:
            pass
    return 0 if PASS else 1


if __name__ == "__main__":
    sys.exit(main())
