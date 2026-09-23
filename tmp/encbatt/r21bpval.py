#!/usr/bin/env python3
"""R21 BPVAL: validate (b'') copy vs oracle + real port (ARCH-U35 leg).
Cells: tracesplits + anchorB2 control + full sweep regen (k16+k256).
Classes: real-vs-oracle, bprime-vs-oracle. Regress scent = real-agree
but bprime-diff. Out: r21work/bpval.log"""
import random
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r21work"
EB = ROOT + "/tmp/encbatt"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=120)
    return p.stdout if p.returncode == 0 else None


def bp(path, out):
    p = subprocess.run([WORK + "/r21bprime", path, out],
                       capture_output=True, timeout=180, text=True)
    first = p.stdout.strip().split("\n")[0] if p.stdout.strip() else "?"
    decl = [l for l in p.stderr.split("\n") if l.startswith("DECL")]
    return first, decl[0] if decl else "nodecl"


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/bpval.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    cells = [("tracesplit-16-100-0", None), ("tracesplit-16-130-4", None),
             ("anchorB2", None)]
    for k in (16, 256):
        for n in (60, 100, 130, 256, 512, 1024):
            for s in range(6):
                cells.append(("sweep-k%d-n%d-s%d" % (k, n, s), (k, n, s)))
    nfix = nreg = nneu = 0
    for name, spec in cells:
        if spec is None:
            d = open(EB + "/r20work/" + name + ".bin", "rb").read()
        else:
            k, n, s = spec
            rng = random.Random(1000000 + k * 10000 + n * 10 + s)
            mx = k if k <= 255 else 255
            d = bytes(rng.randint(1, mx) for _ in range(n))
        tf = WORK + "/bpval.bin"
        open(tf, "wb").write(d)
        ob = enc(ORACLE, 1, d)
        pb = enc(PCLI, 1, d)
        first, decl = bp(tf, WORK + "/bpval.lzm")
        try:
            bb = open(WORK + "/bpval.lzm", "rb").read()
        except OSError:
            bb = None
        # bprime output stale check: emit=0 means no write; remove stale
        if "emit=0" in first:
            bb = None
        else:
            bb = open(WORK + "/bpval.lzm", "rb").read()
        ra = "A" if ob == pb else "D"
        # bprime models u35 only: emit=0 -> port falls back to real RAW (pb)
        beff = bb if bb is not None else pb
        ba = "A" if ob == beff else "D"
        if ra == "D" and ba == "A":
            cls = "FIX"
            nfix += 1
        elif ra == "A" and ba != "A":
            cls = "REGRESS?"
            nreg += 1
        else:
            cls = "neutral"
            nneu += 1
        w("%s real=%s bp=%s %s [%s] %s" % (name, ra, ba, cls, first, decl))
        try:
            os.remove(WORK + "/bpval.lzm")
        except OSError:
            pass
    w("FIX=%d REGRESS?=%d neutral=%d" % (nfix, nreg, nneu))
    log.close()


if __name__ == "__main__":
    main()
