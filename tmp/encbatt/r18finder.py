#!/usr/bin/env python3
"""R18 finder v2: maxD/head-boundary probes with economical bulk.
14 planted ml/D repeats (pos 32..240 step 16) in n=256 random data,
so COMP wins TIER gates; FIRST take discriminates: port-blind cell
ml in {3,4} x dist>=16 (h2 5B-head fail, h3 maxD16 fail, h1 7B fail).
GAP = oracle first-take==32, port first-take!=32 (incl RAW).
Controls: d8/15 (h3 sees), ml5 (h2 sees), L1 ml7 (h1, no maxD).
Out: r18work/finder.log"""
import random
import subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r18work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

N = 256
P0 = 32
STEP = 16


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
    if sum(nb) != len(pay):
        return ("UNPARSE",)
    t0 = pay[nb[0]]
    v1 = (t0 >> 6) & 3
    if v1 == 3:
        le = pay[nb[0] + nb[1]]
        v1 = le + 4 - 1
    return (v1 + 1, t0)


def build(seed, ml, dist):
    rng = random.Random(1000 + seed)
    data = bytearray(rng.randint(1, 255) for _ in range(N))
    for pos in range(P0, N - ml - 1, STEP):
        src = pos - dist
        for k in range(ml):
            data[pos + k] = data[src + k]
    # verify all plants exactly ml (cap + no shortfall)
    for pos in range(P0, N - ml - 1, STEP):
        src = pos - dist
        m = 0
        while pos + m < N and data[pos + m] == data[src + m]:
            m += 1
        if m != ml:
            return None, pos, m
    return bytes(data), -1, ml


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/finder.log", "w")
    rows = []
    for lv in (5, 9):
        for ml in (3, 4, 5):
            for dist in (8, 15, 16, 17, 24):
                for seed in range(4):
                    data, badpos, m = build(seed, ml, dist)
                    if data is None:
                        log.write("L%d ml=%d d=%2d s=%d: SETUP pos=%d ml=%d\n"
                                  % (lv, ml, dist, seed, badpos, m))
                        continue
                    ot = first_take(enc(ORACLE, lv, data))
                    pt = first_take(enc(PCLI, lv, data))
                    rows.append((lv, ml, dist, seed, ot, pt))
                    flag = ""
                    oh = isinstance(ot, tuple) and ot[0] == P0
                    ph = isinstance(pt, tuple) and pt[0] == P0
                    if oh and not ph:
                        flag = " GAP"
                    log.write("L%d ml=%d d=%2d s=%d: o=%s p=%s%s\n"
                              % (lv, ml, dist, seed, ot, pt, flag))
    # L1 h1-no-maxD control: ml7 (h1 sees) vs ml6 (h1 head-fail)
    for ml in (6, 7):
        for dist in (8, 24):
            for seed in range(4):
                data, badpos, m = build(seed, ml, dist)
                if data is None:
                    log.write("L1 ml=%d d=%2d s=%d: SETUP pos=%d ml=%d\n"
                              % (ml, dist, seed, badpos, m))
                    continue
                ot = first_take(enc(ORACLE, 1, data))
                pt = first_take(enc(PCLI, 1, data))
                rows.append((1, ml, dist, seed, ot, pt))
                log.write("L1 ml=%d d=%2d s=%d: o=%s p=%s\n"
                          % (ml, dist, seed, ot, pt))
    log.write("--- GAP summary (o==P0, p!=P0) ---\n")
    ng = 0
    for lv, ml, dist, seed, ot, pt in rows:
        oh = isinstance(ot, tuple) and ot[0] == P0
        ph = isinstance(pt, tuple) and pt[0] == P0
        if oh and not ph:
            ng += 1
            log.write("  GAP L%d ml=%d d=%d s=%d o=%s p=%s\n"
                      % (lv, ml, dist, seed, ot, pt))
    log.write("GAP=%d/%d\n" % (ng, len(rows)))
    log.write("--- frame-class census ---\n")
    from collections import Counter
    c = Counter((r[0], r[1], r[2],
                 r[4][0] if isinstance(r[4], tuple) else r[4],
                 r[5][0] if isinstance(r[5], tuple) else r[5])
                for r in rows)
    for k in sorted(c):
        log.write("  L%d ml=%d d=%2d o=%s p=%s: %d\n" % (k + (c[k],)))
    log.close()
    print(open(WORK + "/finder.log").read())


if __name__ == "__main__":
    main()
