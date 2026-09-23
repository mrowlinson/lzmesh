#!/usr/bin/env python3
"""R19 VIS v3: P0-conditional gate hunt (ARCH-VIS leg).
s36 (p8/n48) vs synthetic (p8/n48): same (p,n), split vs agree =>
gate = f(byte values). Mutate period TEMPLATE (keeps structure):
8 pos x 8 xor-values; map oracle take (8 vs 9) + port take; compute
h1 slots (C1, hb=10, 7B LE) + collision flags per variant. Same for
s45 (p4 x 8). Discriminator: separating feature for oracle-skip.
Out: r19work/vis3.log"""
import glob
import subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r19work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"
R18 = PORT + "/results/encbatt-r18"
C1 = 0x995D97CB4C1DB100


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None


def first_take(buf):
    if buf is None or buf[0] != 0x01:
        return ("RAW",)
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tokc = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    litc = int.from_bytes(f[6:8], "little")
    distc = int.from_bytes(f[8:10], "little")
    m = [(modes >> s) & 7 for s in (0, 3, 6, 9)]
    if any(mm == 2 for mm in m):
        return ("HUF",)
    cnt = [litc, tokc, lenc, distc]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = buf[9:bo]
    if sum(nb) != len(pay) or nb[1] == 0:
        return ("UNPARSE",)
    t0 = pay[nb[0]]
    v1 = (t0 >> 6) & 3
    if v1 == 3:
        if nb[0] + nb[1] >= len(pay):
            return ("UNPARSE",)
        return (pay[nb[0] + nb[1]] + 4, t0)
    return (v1 + 1, t0)


def h1(data, pos, hb):
    w = 0
    for i in range(7):
        w |= data[pos + i] << (8 * i)
    return ((w * C1) & 0xFFFFFFFFFFFFFFFF) >> (64 - hb)


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/vis3.log", "w")
    for cell, p in (("s36-n48-period", 8), ("s45-n27-period", 4)):
        f = glob.glob("%s/shard*/vectors/%s-0xe01.bin" % (R18, cell))[0]
        base = open(f, "rb").read()
        n = len(base)
        hb = min(18, (n + 1).bit_length() - 1 + 5)
        log.write("== %s p=%d n=%d hb=%d\n" % (cell, p, n, hb))
        tmpl = bytearray(base[:p])
        for pos in range(p):
            for xv in (1, 2, 4, 8, 0x10, 0x20, 0x40, 0x80):
                t = bytearray(tmpl)
                t[pos] ^= xv
                if t[pos] == 0:
                    continue
                data = bytes((bytes(t) * (n // p + 1))[:n])
                ot = first_take(enc(ORACLE, 1, data))
                pt = first_take(enc(PCLI, 1, data))
                op = ot[0] if isinstance(ot, tuple) and \
                    isinstance(ot[0], int) else ot[0]
                pp = pt[0] if isinstance(pt, tuple) and \
                    isinstance(pt[0], int) else pt[0]
                s8 = h1(data, p, hb)
                slots = [h1(data, i, hb) for i in range(p)]
                coll = [i for i in range(1, p) if slots[i] == s8]
                log.write("pos=%d xor=%02x o=%s p=%s slot=%d(0x%x) "
                          "bit0=%d coll=%s\n"
                          % (pos, xv, op, pp, s8, s8, s8 & 1, coll))
    log.close()
    print(open(WORK + "/vis3.log").read())


if __name__ == "__main__":
    main()
