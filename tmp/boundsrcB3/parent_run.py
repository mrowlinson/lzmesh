#!/usr/bin/env python3
"""Parent-side boundsrc-B3: strict-< table edges, 6 cells. Predictions disk-first.
Reuses ff3aenc binary + ff3aparse (read-only) from sibling freshfrac3A.
Table: maxD=[0,0,0,4096,65536,1048576,0x80000000], TAKE <=> d < maxD[min(len,6)]."""
import os, subprocess, sys, time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
FF3A = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac3A"
sys.path.insert(0, FF3A)
import ff3aparse  # noqa: E402  (read-only; no bytecode write)

ENC = os.path.join(FF3A, "ff3aenc")
DYLIB = "/usr/lib/libcompression.dylib"
SEL = "0xE05"
LOG = os.path.join(HERE, "cells.log")

CELLS = [(3, 4095, "T"), (3, 4096, "S"), (4, 65535, "T"),
         (4, 65536, "S"), (5, 1048575, "T"), (5, 1048576, "S")]


def gen(L, d, flip=1):
    P = bytes(0xA0 + i for i in range(L))
    fill = b"\xCC" * (d - L)
    P2 = bytearray(P)
    for j in range(flip):
        P2[L - flip + j] = P[j % L]
    planted = P + fill + P + b"\xDD" * 200
    control = P + fill + bytes(P2) + b"\xDD" * 200
    return planted, control


def run_enc(path, encout):
    r = subprocess.run([ENC, path, DYLIB, SEL, encout],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        raise RuntimeError(f"harness fail {path}: {r.stderr.strip()}")
    kv = {}
    for tok in r.stdout.strip().split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            kv[k] = v
    return int(kv["enc"]), int(kv["dec"]), int(kv["match"]), int(kv["in"])


def foot(buf):
    blocks, status = ff3aparse.parse(buf)
    td = sum(b[8] for b in blocks if b[0] == "comp")
    return status, len(blocks), td


def cell(L, d):
    t0 = time.time()
    planted, control = gen(L, d)
    pp, cp = os.path.join(HERE, "p.bin"), os.path.join(HERE, "c.bin")
    pe_, ce_ = os.path.join(HERE, "p.enc"), os.path.join(HERE, "c.enc")
    with open(pp, "wb") as f:
        f.write(planted)
    with open(cp, "wb") as f:
        f.write(control)
    try:
        pe, pd, pm, pin = run_enc(pp, pe_)
        ce, cd, cm, cin = run_enc(cp, ce_)
        ps, pn, pdd = foot(open(pe_, "rb").read())
        cs, cn, cdd = foot(open(ce_, "rb").read())
    finally:
        for x in (pp, cp, pe_, ce_):
            if os.path.exists(x):
                os.unlink(x)
    if pdd >= 1 and cdd == 0:
        verdict = "T"
    elif pdd == 0 and cdd == 0:
        verdict = "S"
    else:
        verdict = f"AMBIG(pdd={pdd},cdd={cdd})"
    dt = time.time() - t0
    line = (f"L={L} d={d} in={pin} p:enc={pe} nb={pn} dist={pdd} {ps} m={pm} | "
            f"c:enc={ce} nb={cn} dist={cdd} {cs} m={cm} | diff={ce-pe:+d} -> "
            f"{verdict} ({dt:.1f}s)")
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")
    return verdict, pe, ce


def main():
    with open(os.path.join(HERE, "PREDICTED.md"), "w") as f:
        f.write("# PREDICTED (disk-first, pre-run)\n")
        for L, d, v in CELLS:
            f.write(f"L={L} d={d} pred={v}\n")
    print("PREDICTED.md committed.", flush=True)
    hits = 0
    rows = []
    for L, d, pred in CELLS:
        v, pe, ce = cell(L, d)
        ok = (v == pred)
        hits += ok
        rows.append((L, d, pred, v, pe, ce, ok))
    with open(os.path.join(HERE, "BOUNDSRC_B3P.md"), "w") as f:
        f.write("# BOUNDSRC_B3P — parent-measured strict-< edges (6 cells)\n\n")
        f.write("Method: ff3a recipe (planted-vs-control dist count), "
                "PREDICTED.md disk-first.\n\n")
        for L, d, pred, v, pe, ce, ok in rows:
            f.write(f"- L={L} d={d} pred={pred} meas={v} "
                    f"pe={pe} ce={ce} {'HIT' if ok else 'MISS'}\n")
        f.write(f"\nScore {hits}/6. Verdict: "
                f"{'TABLE-CONFIRMED' if hits == 6 else 'PARTLY/REFUTED'}.\n")
    print(f"Score {hits}/6", flush=True)


if __name__ == "__main__":
    main()
