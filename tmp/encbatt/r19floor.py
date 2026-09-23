#!/usr/bin/env python3
"""R19 FLOOR: L1 fresh-floor boundary (ARCH-FLOOR leg).
Period-p head (ml capped by bulk-switch, NOT defect: avoids vis4
port-RAW fragility) + 128B period-q bulk for COMP economics.
ml sweep 3..10 x p {5,8,12}: port model takes@p iff ml>=6; oracle?
Lower edge (4,5: window (3,7] takes?) + UPPER edge (8,9,10: window
excludes?). be=0 by source-0 construction. Out: r19work/floor.log"""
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


def build(p, ml):
    q = 8 if p != 8 else 12
    hp = bytes((i * 37 + 11) % 251 + 1 for i in range(p))
    hq = bytes((i * 53 + 101) % 251 + 1 for i in range(q))
    head = bytearray((hp * 3)[:p + ml])
    # bulk-switch cap: bulk[0] must differ from hp[ml % p]
    bulk = bytearray((hq * (129 // q + 1))[:129])
    if bulk[0] == hp[ml % p]:
        bulk[0] = (bulk[0] % 255) + 1
    data = bytes(head) + bytes(bulk)
    # verify ml at p exact
    m = 0
    while p + m < len(data) and data[p + m] == data[m]:
        m += 1
    return data, m


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/floor.log", "w")
    for p in (5, 8, 12):
        for ml in range(3, 11):
            data, m = build(p, ml)
            if m != ml:
                log.write("L1 p=%d ml=%d: SETUP m=%d\n" % (p, ml, m))
                continue
            ot = first_take(enc(ORACLE, 1, data))
            pt = first_take(enc(PCLI, 1, data))
            op = ot[0] if isinstance(ot, tuple) and \
                isinstance(ot[0], int) else ot[0]
            pp = pt[0] if isinstance(pt, tuple) and \
                isinstance(pt[0], int) else pt[0]
            flag = ""
            if op == p and pp == p:
                flag = "BOTH-TAKE"
            elif op != p and pp != p:
                flag = "BOTH-SKIP"
            else:
                flag = "SPLIT!"
            log.write("L1 p=%2d ml=%2d: o=%s p=%s %s\n"
                      % (p, ml, op, pp, flag))
    log.close()
    print(open(WORK + "/floor.log").read())


if __name__ == "__main__":
    main()
