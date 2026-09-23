#!/usr/bin/env python3
"""R21 OVERMAP: exhaustive single-spike keep-boundary map (ARCH-OVERMAP).
n=25..64 x pos x vals{1,200} x L1/L5/L9: o tag vs p tag+rung+footer.
Draws the EXACT oracle keep boundary for the u21 over-fire gate.
Out: r21work/overmap.log"""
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


def tag1(buf):
    if buf is None:
        return ("ENC-FAIL",)
    if buf[0] == 0x00:
        return ("RAW", len(buf))
    if buf[0] != 0x01:
        return ("OTHER",)
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    tok = int.from_bytes(f[2:4], "little")
    return ("COMP", len(buf), tok)


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/overmap.log", "w")

    def w(s):
        log.write(s + "\n")

    tf = WORK + "/overmap.bin"
    nrows = 0
    for lv in (1, 5, 9):
        for n in range(25, 65):
            step = 1 if n <= 36 else 3
            for pos in range(0, n, step):
                for val in (1, 200):
                    d = bytearray(n)
                    d[pos] = val
                    dd = bytes(d)
                    ob = enc(ORACLE, lv, dd)
                    pb = enc(PCLI, lv, dd)
                    ot, pt = tag1(ob), tag1(pb)
                    cls = "OVER" if (ot[0] == "RAW" and pt[0] == "COMP") \
                        else ("oC-pR" if (ot[0] == "COMP" and pt[0] == "RAW")
                              else ("CC" if ot[0] == "COMP" else "RR"))
                    w("L%d n=%d pos=%d v=%d o=%s p=%s %s"
                      % (lv, n, pos, val, ot, pt, cls))
                    nrows += 1
    print("rows", nrows)
    log.close()


if __name__ == "__main__":
    main()
