#!/usr/bin/env python3
"""R18 backext: backext-take probes (ARCH-BACKEXT leg).
Cur at P0: d=8 ml=X, backext>0 (planted period tail). +1: planted
fresh d2 ml=Y>X (d2-source shares period prefix X-1, then fresh).
Port model: backext>0 -> TAKE cur (before lazy). Oracle take==P0
corroborates; take==P0+1 REFUTES backext-take. Control twin kills
backext (both should skip to +1 if setup +1-live).
Out: r18work/backext.log"""
import random
import subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r18work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

N = 224
P0 = 48
TAILP = 8  # compressible tail period (economical bulk, causal-after)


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


def build(seed, X, Y, D2, kill_be):
    rng = random.Random(5000 + seed)
    data = bytearray(rng.randint(1, 255) for _ in range(N))
    per = bytes((i * 37 + 11) % 251 + 1 for i in range(8))
    # period tail [P0-8, P0+X): backext>0 + cur d=8 ml=X
    for k in range(8 + X):
        data[P0 - 8 + k] = per[k % 8]
    # d2 source [P0+1-D2, +Y]: period prefix X-1 then fresh
    for k in range(X - 1):
        data[P0 + 1 - D2 + k] = per[(1 + k) % 8]
    for k in range(X - 1, Y):
        v = rng.randint(1, 255)
        while v == per[(1 + k) % 8]:
            v = rng.randint(1, 255)
        data[P0 + 1 - D2 + k] = v
    # +1 body = copy of d2 source
    for k in range(Y):
        data[P0 + 1 + k] = data[P0 + 1 - D2 + k]
    # cap +1 ml exactly
    if data[P0 + 1 + Y] == data[P0 + 1 - D2 + Y]:
        data[P0 + 1 + Y] ^= 0xFF
        if data[P0 + 1 + Y] == 0:
            data[P0 + 1 + Y] = 1
    # compressible tail after probe region (COMP economics; causal-after)
    t0 = P0 + 1 + Y + 1
    for k in range(t0, N):
        data[k] = data[k - TAILP]
    if kill_be:
        # break s[P0-1]==s[P0-9]
        data[P0 - 9] ^= 0xFF
        if data[P0 - 9] == 0:
            data[P0 - 9] = 1
        if data[P0 - 1] == data[P0 - 9]:
            data[P0 - 9] = (data[P0 - 9] % 255) + 1
    else:
        data[P0 - 9] = data[P0 - 1]  # force backext>0
    # verify: cur ml, +1 ml, backext
    cx = 0
    while P0 + cx < N and data[P0 + cx] == data[P0 - 8 + cx]:
        cx += 1
    py = 0
    while P0 + 1 + py < N and \
            data[P0 + 1 + py] == data[P0 + 1 - D2 + py]:
        py += 1
    be = 0
    while be < P0 - 8 and data[P0 - 1 - be] == data[P0 - 9 - be]:
        be += 1
    return bytes(data), cx, py, be


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/backext.log", "w")
    for lv in (5, 9):
        for (X, Y, D2) in ((4, 8, 20), (5, 10, 20), (6, 10, 24),
                           (6, 12, 30), (8, 14, 28)):
            for kill in (False, True):
                for seed in range(3):
                    data, cx, py, be = build(seed, X, Y, D2, kill)
                    ok = (cx == X and py == Y
                          and (be == 0 if kill else be > 0))
                    if not ok:
                        log.write("L%d X=%d Y=%d D2=%d %s s=%d: "
                                  "SETUP cx=%d py=%d be=%d\n"
                                  % (lv, X, Y, D2,
                                     "kill" if kill else "BE", seed,
                                     cx, py, be))
                        continue
                    ot = first_take(enc(ORACLE, lv, data))
                    pt = first_take(enc(PCLI, lv, data))
                    flag = ""
                    if not kill and isinstance(ot, tuple) \
                            and ot[0] == P0 + 1:
                        flag = " REFUTE?"
                    if not kill and isinstance(ot, tuple) \
                            and ot[0] == P0:
                        flag = " CORROB"
                    log.write("L%d X=%d Y=%d D2=%d %s s=%d: o=%s p=%s%s\n"
                              % (lv, X, Y, D2,
                                 "kill" if kill else "BE", seed,
                                 ot, pt, flag))
    log.close()
    print(open(WORK + "/backext.log").read())


if __name__ == "__main__":
    main()
