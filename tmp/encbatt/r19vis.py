#!/usr/bin/env python3
"""R19 VIS: L1 P0-insert probes (ARCH-VIS leg).
o-later-5 pattern: period-p input, port takes at p (d=p, source 0),
oracle takes at p+1. L1 stride-1 zone => oracle's h1 slot for the
period head is EMPTY at p => oracle never inserted pos 0 (R3-A1).
Sweep p=1..24 (n=2p+8, injective-byte period): predict port@p,
oracle@p+1 for p>=2; p=1 (d1 run) = rep0 control (agree@1).
L5/L9 rows: defect-capped ml=7 (dodge lazy skip cascade; be=0 by
source-0 construction). Discriminator: exact (p,p+1) split.
Out: r19work/vis.log"""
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


def period_data(p, n, capml=None):
    base = bytes((i * 37 + 11) % 251 + 1 for i in range(p))
    data = bytearray((base * (n // p + 1))[:n])
    if capml is not None and p + capml < n:
        # cap ml at p exactly (defect differs from period value)
        v = data[p + capml] ^ 0xFF
        if v == 0 or v == data[(p + capml) % p]:
            v = (v % 255) + 1
        data[p + capml] = v
    return bytes(data)


def verify_ml(data, p):
    ml = 0
    while p + ml < len(data) and data[p + ml] == data[ml]:
        ml += 1
    return ml


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/vis.log", "w")
    # L1 full sweep
    for p in range(1, 25):
        n = 2 * p + 8
        data = period_data(p, n)
        ml = verify_ml(data, p)
        ot = first_take(enc(ORACLE, 1, data))
        pt = first_take(enc(PCLI, 1, data))
        if p == 1:
            pred = "agree@1(rep)"
            ok = ot == pt and isinstance(ot, tuple) and ot[0] == 1
        else:
            pred = "p=%d/p+1" % p
            ok = (isinstance(ot, tuple) and isinstance(pt, tuple)
                  and pt[0] == p and ot[0] == p + 1)
        log.write("L1 p=%2d n=%2d ml=%2d: o=%s p=%s pred=%s %s\n"
                  % (p, n, ml, ot, pt, pred, "OK" if ok else "MISS"))
    # L5/L9 capped ml=7 rows
    for lv in (5, 9):
        for p in (4, 8, 12, 16):
            n = 2 * p + 8
            data = period_data(p, n, capml=7)
            ml = verify_ml(data, p)
            if ml != 7:
                log.write("L%d p=%2d: SETUP ml=%d\n" % (lv, p, ml))
                continue
            ot = first_take(enc(ORACLE, lv, data))
            pt = first_take(enc(PCLI, lv, data))
            ok = (isinstance(ot, tuple) and isinstance(pt, tuple)
                  and pt[0] == p and ot[0] == p + 1)
            log.write("L%d p=%2d n=%2d ml=%d: o=%s p=%s pred=p/p+1 %s\n"
                      % (lv, p, n, ml, ot, pt, "OK" if ok else "MISS"))
    log.close()
    print(open(WORK + "/vis.log").read())


if __name__ == "__main__":
    main()
