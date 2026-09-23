#!/usr/bin/env python3
"""ff3a driver: (L,d) fresh-match cells, planted-vs-control size differential. E05."""
import os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "ff3aenc")
LOG = os.path.join(HERE, "cells.log")
DYLIB = os.environ.get("FF3A_DYLIB", "/usr/lib/libcompression.dylib")
SEL = "0xE05"

def gen(L, d, flip=1):
    P = bytes(0xA0 + i for i in range(L))
    fill = b"\xCC" * (d - L)
    P2 = bytearray(P)
    if isinstance(flip, bytes):  # explicit tail bytes for last len(flip) of P2
        P2[L - len(flip):] = flip
    elif flip >= 0:
        for j in range(flip):  # flip last `flip` bytes to P[0..], no new symbols
            P2[L - flip + j] = P[j % L]
    else:
        for j in range(-flip):  # negative: flip to 0xCC (filler byte)
            P2[L + flip + j] = 0xCC
    ctrl_P2 = bytes(P2)
    planted = P + fill + P + b"\xDD" * 200
    control = P + fill + ctrl_P2 + b"\xDD" * 200
    return planted, control

import ff3aparse

def run_enc(path, encout):
    r = subprocess.run([ENC, path, DYLIB, SEL, encout], capture_output=True, text=True, timeout=900)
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
    tl = sum(b[7] for b in blocks if b[0] == "comp")
    tt = sum(b[5] for b in blocks if b[0] == "comp")
    return status, len(blocks), tt, tl, td

def cell(L, d, flip=1, thresh=2):
    t0 = time.time()
    planted, control = gen(L, d, flip)
    pp, cp = os.path.join(HERE, "p.bin"), os.path.join(HERE, "c.bin")
    pe_, ce_ = os.path.join(HERE, "p.enc"), os.path.join(HERE, "c.enc")
    with open(pp, "wb") as f: f.write(planted)
    with open(cp, "wb") as f: f.write(control)
    try:
        pe, pd, pm, pin = run_enc(pp, pe_)
        ce, cd, cm, cin = run_enc(cp, ce_)
        ps, pn, pt, pl, pdd = foot(open(pe_, "rb").read())
        cs, cn, ct, cl, cdd = foot(open(ce_, "rb").read())
    finally:
        for x in (pp, cp, pe_, ce_):
            if os.path.exists(x): os.unlink(x)
    diff = ce - pe
    # primary: planted dist count (1=MATCH, 0=LIT); control dist must be 0
    if pdd >= 1 and cdd == 0:
        verdict = "MATCH"
    elif pdd == 0 and cdd == 0:
        verdict = "LIT"
    else:
        verdict = f"AMBIG(pdd={pdd},cdd={cdd})"
    dt = time.time() - t0
    line = (f"{time.strftime('%H:%M:%S')} L={L} d={d} flip={flip} in={pin} "
            f"p:enc={pe} nb={pn} tok={pt} lit={pl} dist={pdd} {ps} m={pm} | "
            f"c:enc={ce} nb={cn} tok={ct} lit={cl} dist={cdd} {cs} m={cm} | "
            f"diff={diff:+d} -> {verdict} ({dt:.1f}s)")
    print(line, flush=True)
    with open(LOG, "a") as f: f.write(line + "\n")
    return verdict, diff, pe, ce

if __name__ == "__main__":
    # argv: L,d[,flip] ... ; thresh via FF3A_THRESH
    thresh = int(os.environ.get("FF3A_THRESH", "2"))
    cells = []
    for a in sys.argv[1:]:
        p = a.split(",")
        f = p[2] if len(p) > 2 else "1"
        flip = bytes.fromhex(f[1:]) if f.startswith("t") else int(f)
        cells.append((int(p[0]), int(p[1]), flip))
    for (L, d, flip) in cells:
        cell(L, d, flip, thresh)
