#!/usr/bin/env python3
"""run_matrix.py — drive encnull_probe over selectors x inputs x modes.
Own code. Writes results.csv + per-case outputs under out/. No external reads.
"""
import csv, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "encnull_probe")
OUTDIR = os.path.join(HERE, "out")
CSV = os.path.join(HERE, "results.csv")

SELECTORS = [0xE00, 0xE01, 0xE05, 0xE09]
INPUTS = list(range(12))
ENC_MODES = ["enc-null", "enc-zero", "enc-poison-aa", "enc-poison-55",
             "enc-half", "enc-double", "enc-onebyte", "enc-zeromalloc"]
DEC_MODES = ["dec-null", "dec-zero", "dec-poison-aa",
             "dec-half", "dec-double", "dec-onebyte"]
DEC_SELECTORS = [0xE05]  # decode bonus; encode matrix carries 4-selector requirement

TIMEOUT = 120

def run_case(sel, iid, mode):
    tag = "s%03X_i%02d_%s" % (sel, iid, mode)
    out_path = os.path.join(OUTDIR, tag + ".bin")
    cmd = [PROBE, "0x%X" % sel, str(iid), mode, out_path]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
        rc = p.returncode
        line = (p.stdout or "").strip().splitlines()
        line = line[-1] if line else ""
        err = (p.stderr or "").strip()[:300]
        sig = ""
        if rc < 0:
            sig = "SIG%s" % (-rc)
    except subprocess.TimeoutExpired:
        rc, line, err, sig = "TIMEOUT", "", "", "TIMEOUT"
    # file size on disk (0 if crash before write)
    try:
        fsize = os.path.getsize(out_path)
    except OSError:
        fsize = -1
    return {"tag": tag, "sel": "0x%X" % sel, "iid": iid, "mode": mode,
            "rc": rc, "sig": sig, "fsize": fsize, "line": line, "err": err}

def main():
    os.makedirs(OUTDIR, exist_ok=True)
    cases = []
    for s in SELECTORS:
        for i in INPUTS:
            for m in ENC_MODES:
                cases.append((s, i, m))
    for s in DEC_SELECTORS:
        for i in INPUTS:
            for m in DEC_MODES:
                cases.append((s, i, m))
    print("total cases: %d" % len(cases), flush=True)
    rows = []
    for n, (s, i, m) in enumerate(cases):
        r = run_case(s, i, m)
        rows.append(r)
        if (n + 1) % 40 == 0 or n + 1 == len(cases):
            print("  %d/%d done" % (n + 1, len(cases)), flush=True)
    with open(CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["tag", "sel", "iid", "mode", "rc", "sig", "fsize", "line", "err"])
        w.writeheader()
        w.writerows(rows)
    # quick tally
    bad = [r for r in rows if str(r["rc"]) != "0"]
    print("nonzero-rc: %d" % len(bad))
    for r in bad[:60]:
        print("  %s rc=%s sig=%s fsize=%s err=%s" % (r["tag"], r["rc"], r["sig"], r["fsize"], r["err"]))
        if r["line"]:
            print("    %s" % r["line"][:220])

if __name__ == "__main__":
    sys.exit(main())
