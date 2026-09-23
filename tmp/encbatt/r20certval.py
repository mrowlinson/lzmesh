#!/usr/bin/env python3
"""R20 CERTVAL: cert-copy vs oracle + real port on synthetic cells.
Regress scent = real-agree but copy-diff. Out: r20work/certval.log"""
import random
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r20work"
EB = ROOT + "/tmp/encbatt"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=120)
    return p.stdout if p.returncode == 0 else None


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/certval.log", "w")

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
            d = open(WORK + "/" + name + ".bin", "rb").read()
        else:
            k, n, s = spec
            rng = random.Random(1000000 + k * 10000 + n * 10 + s)
            mx = k if k <= 255 else 255
            d = bytes(rng.randint(1, mx) for _ in range(n))
        tf = WORK + "/certval.bin"
        open(tf, "wb").write(d)
        ob = enc(ORACLE, 1, d)
        pb = enc(PCLI, 1, d)
        r = subprocess.run([WORK + "/r20cert", tf, WORK + "/certval.lzm"],
                           capture_output=True, text=True, timeout=300)
        first = r.stdout.strip()
        if "emit=0" in first:
            beff = pb
        else:
            beff = open(WORK + "/certval.lzm", "rb").read()
            os.remove(WORK + "/certval.lzm")
        ra = "A" if ob == pb else "D"
        ba = "A" if ob == beff else "D"
        if ra == "D" and ba == "A":
            cls = "FIX"
            nfix += 1
        elif ra == "A" and ba == "D":
            cls = "REGRESS?"
            nreg += 1
        else:
            cls = "neutral"
            nneu += 1
        w("%s real=%s copy=%s %s [%s]" % (name, ra, ba, cls, first))
    w("FIX=%d REGRESS?=%d neutral=%d" % (nfix, nreg, nneu))
    log.close()


if __name__ == "__main__":
    main()
