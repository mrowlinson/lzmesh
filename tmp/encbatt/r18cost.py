#!/usr/bin/env python3
"""R18 cost: lazy cost-duel boundary probes (ARCH-COST leg).
Setup = backext-control twin (backext killed): cur d=8 ml=X at P0,
+1 fresh d2 ml=Y at P0+1. Port predictions per level:
 L9: short 4(Y-7)>sb2-sb8+4, then duel sn>sc (ties stay).
 L5: short 4dl>ds+4+P (n1<=6 only), then duel sn>sc.
Grid straddles duel ties (predict P0) vs marginal skips (P0+1) and
L9 Y=8/9 short-gate edge. Discriminator: oracle take != prediction.
Out: r18work/cost.log"""
import random
import subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r18work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

N = 320
P0 = 160  # room for D2<=161 d2src ahead of probe (duel-tie needs D2=130)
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


def bitlen(v):
    n = 0
    while v:
        n += 1
        v >>= 1
    return n


def sb_of(d):
    if d <= 8:
        return 0
    for sb in range(1, 29):
        if d <= (1 << (sb + 4)) - 8:
            return sb
    return 28


def predict(lv, X, Dcur, Y, D2):
    # returns ("P0"|"P1"|"P?", note)
    dl = Y - X
    ds = sb_of(D2) - sb_of(Dcur)
    dbl = bitlen(D2) - bitlen(Dcur)
    if lv == 9:
        if Y <= 4:
            return ("P0", "l9-short-block")
        if not (4 * (Y - 7) > ds + 4):
            return ("P0", "l9-short-take")
    else:
        if Y <= 6 and dl > 0:
            # P nominal 10..12; report both
            p10 = 4 * dl > ds + 4 + 10
            p12 = 4 * dl > ds + 4 + 12
            if not p10 and not p12:
                return ("P0", "l5-short-take")
            if p10 != p12:
                return ("P?", "l5-P-edge")
            # falls through to duel
        elif Y <= 6:
            return ("P0", "l5-short-take(dl<=0)")
    duel = 4 * dl - dbl - 4
    if duel > 0:
        return ("P1", "duel-skip%+d" % duel)
    if duel == 0:
        return ("P0", "duel-tie-stay")
    return ("P0", "duel-take%+d" % duel)


def build(seed, X, Y, D2):
    rng = random.Random(9000 + seed)
    data = bytearray(rng.randint(1, 255) for _ in range(N))
    per = bytes((i * 37 + 11) % 251 + 1 for i in range(8))
    for k in range(8 + X):
        data[P0 - 8 + k] = per[k % 8]
    for k in range(X - 1):
        data[P0 + 1 - D2 + k] = per[(1 + k) % 8]
    for k in range(X - 1, Y):
        v = rng.randint(1, 255)
        while v == per[(1 + k) % 8]:
            v = rng.randint(1, 255)
        data[P0 + 1 - D2 + k] = v
    for k in range(Y):
        data[P0 + 1 + k] = data[P0 + 1 - D2 + k]
    if data[P0 + 1 + Y] == data[P0 + 1 - D2 + Y]:
        data[P0 + 1 + Y] ^= 0xFF
        if data[P0 + 1 + Y] == 0:
            data[P0 + 1 + Y] = 1
    # compressible tail after probe region (COMP economics; causal-after)
    t0 = P0 + 1 + Y + 1
    for k in range(t0, N):
        data[k] = data[k - TAILP]
    data[P0 - 9] ^= 0xFF  # kill backext
    if data[P0 - 9] == 0:
        data[P0 - 9] = 1
    if data[P0 - 1] == data[P0 - 9]:
        data[P0 - 9] = (data[P0 - 9] % 255) + 1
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


GRID = [
    # (X, Y, D2, why); D2>=Y+10 keeps d2src clear of period tail
    (6, 8, 20, "L9-short-edge-take"),   # 4>1+4 F -> P0
    (7, 9, 20, "L9-short-edge-skip"),   # 8>5 T, duel 8-1-4>0 -> P1
    (10, 12, 130, "L9-duel-tie"),       # short T, duel 8-4-4=0 -> P0
    (10, 13, 130, "L9-duel-marginal"),  # duel 12-4-4=4>0 -> P1
    (5, 7, 20, "L9-short-take2"),       # 0>5 F -> P0
    (8, 10, 60, "L9-sb3"),              # short 12>7 T; duel 8-2-4=2 P1
    (15, 17, 30, "L9-long-dl2"),        # duel 8-1-4=3>0 -> P1
    (15, 16, 30, "L9-long-dl1-take"),   # duel 4-1-4=-1 -> P0
    (3, 6, 20, "L5-short-take"),        # 12>15 F -> P0
    (4, 8, 20, "L5-noshort-duel"),      # Y>6 no short; duel 16-1-4 P1
    (5, 6, 20, "L5-dl1"),               # short 4>15 F -> P0
    (5, 10, 24, "L5-duel-skip"),        # duel 20-1-4>0 -> P1
]


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/cost.log", "w")
    for lv in (5, 9):
        for (X, Y, D2, why) in GRID:
            pred, note = predict(lv, X, 8, Y, D2)
            for seed in range(2):
                data, cx, py, be = build(seed, X, Y, D2)
                if cx != X or py != Y or be != 0:
                    log.write("L%d X=%d Y=%d D2=%d %s s=%d pred=%s:"
                              " SETUP cx=%d py=%d be=%d\n"
                              % (lv, X, Y, D2, why, seed, pred,
                                 cx, py, be))
                    continue
                ot = first_take(enc(ORACLE, lv, data))
                pt = first_take(enc(PCLI, lv, data))
                want = P0 if pred == "P0" else P0 + 1 if pred == "P1" \
                    else None
                flag = ""
                if want is not None and isinstance(ot, tuple):
                    flag = " OK" if ot[0] == want else " MISS"
                log.write("L%d X=%d Y=%d D2=%d %s s=%d pred=%s(%s): "
                          "o=%s p=%s%s\n"
                          % (lv, X, Y, D2, why, seed, pred, note,
                             ot, pt, flag))
    log.close()
    print(open(WORK + "/cost.log").read())


if __name__ == "__main__":
    main()
