#!/usr/bin/env python3
"""R19 VIS v2: P0-conditional hunt (ARCH-VIS leg).
v1 killed P0-unconditional (clean-period p=19..24: BOTH take at p,
source-0). o-later-5 (p=4/8/16, POW2) vs agree (p=19..24) => two live
theories: POW2 (split iff p in {2,4,8,16,32}) vs 3P (split iff n>=3p).
(A) p-sweep n=64 p=1..24; (B) p=16 x n=40..60 (3p edge at 48);
(C) seed-variation (p8/n48, p20/n48 x3 seeds: rule vs content);
(D) L5/L9 capped-ml7 n=64 rows. Out: r19work/vis.log (append v2)."""
import subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r19work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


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


def period_data(p, n, seed=0):
    base = bytes((i * 37 + 11 + seed * 101) % 251 + 1 for i in range(p))
    return bytes((base * (n // p + 1))[:n])


def split_kind(ot, pt, p):
    if not (isinstance(ot, tuple) and isinstance(ot[0], int)
            and isinstance(pt, tuple) and isinstance(pt[0], int)):
        return "NOCOMP(%s/%s)" % (ot[0], pt[0])
    if pt[0] == p and ot[0] == p + 1:
        return "SPLIT"
    if ot[0] == pt[0]:
        return "agree@%d" % ot[0]
    return "OTHER(o=%s,p=%s)" % (ot[0], pt[0])


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/vis.log", "a")
    log.write("=== v2 ===\n")
    # (A) p-sweep n=64
    for p in range(1, 25):
        data = period_data(p, 64)
        ot = first_take(enc(ORACLE, 1, data))
        pt = first_take(enc(PCLI, 1, data))
        k = split_kind(ot, pt, p)
        pow2 = p in (2, 4, 8, 16)
        log.write("A L1 p=%2d n=64: o=%s p=%s %s pow2=%s\n"
                  % (p, ot, pt, k, pow2))
    # (B) p=16 x n (3p edge at n=48)
    for n in range(40, 62, 2):
        data = period_data(16, n)
        ot = first_take(enc(ORACLE, 1, data))
        pt = first_take(enc(PCLI, 1, data))
        k = split_kind(ot, pt, 16)
        log.write("B L1 p=16 n=%2d (n>=48:%s): o=%s p=%s %s\n"
                  % (n, n >= 48, ot, pt, k))
    # (C) seed variation
    for (p, n) in ((8, 48), (20, 48)):
        for seed in range(3):
            data = period_data(p, n, seed)
            ot = first_take(enc(ORACLE, 1, data))
            pt = first_take(enc(PCLI, 1, data))
            k = split_kind(ot, pt, p)
            log.write("C L1 p=%2d n=%2d seed=%d: o=%s p=%s %s\n"
                      % (p, n, seed, ot, pt, k))
    # (D) L5/L9 capped ml7 n=64
    for lv in (5, 9):
        for p in (4, 8, 12, 16):
            data = bytearray(period_data(p, 64))
            v = data[p + 7] ^ 0xFF
            if v == 0 or v == data[(p + 7) % p]:
                v = (v % 255) + 1
            data[p + 7] = v
            data = bytes(data)
            ml = 0
            while p + ml < 64 and data[p + ml] == data[ml]:
                ml += 1
            ot = first_take(enc(ORACLE, lv, data))
            pt = first_take(enc(PCLI, lv, data))
            k = split_kind(ot, pt, p)
            log.write("D L%d p=%2d ml=%d: o=%s p=%s %s\n"
                      % (lv, p, ml, ot, pt, k))
    log.close()
    print(open(WORK + "/vis.log").read())


if __name__ == "__main__":
    main()
