#!/usr/bin/env python3
"""R20 ANCHOR-B3: full take map P=256..300 + far grid (ARCH-ANCHOR leg).
Maps oracle tok=2 (take) vs tok=1 (miss) on A=8 cert-clean bg x2 seeds.
Out: r20work/anchorB3.log"""
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r20work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=120)
    return p.stdout if p.returncode == 0 else None


def parse1(buf):
    if buf is None:
        return ("ENC-FAIL",)
    t = buf[0]
    if t == 0x00:
        return ("RAW", len(buf))
    if t != 0x01:
        return ("OTHER",)
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    tok = int.from_bytes(f[2:4], "little")
    lit = int.from_bytes(f[6:8], "little")
    dist = int.from_bytes(f[8:10], "little")
    return ("COMP", bo, fo, tok, lit, dist, len(buf))


def build_bg(n, A, seed):
    import random
    rng = random.Random(seed)
    s = bytearray([rng.randint(1, A), rng.randint(1, A)])
    seen = set()
    while len(s) < n:
        cands = list(range(1, A + 1))
        rng.shuffle(cands)
        placed = False
        for v in cands:
            if len(s) >= 2 and s[-1] == v and s[-2] == v:
                continue
            t = bytes([s[-2], s[-1], v])
            if t in seen:
                continue
            seen.add(t)
            s.append(v)
            placed = True
            break
        if not placed:
            return None
    return bytes(s)


def no_triple(s, n):
    seen = set()
    for i in range(n - 2):
        t = bytes(s[i:i + 3])
        if t in seen:
            return False
        seen.add(t)
    return True


def rep_heads(s, n):
    return [p for p in range(1, n - 1) if s[p - 1] == s[p] == s[p + 1]]


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/anchorB3.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    for seed in (777, 4242):
        bg = build_bg(620, 10, seed)
        assert bg and no_triple(bg, 620) and not rep_heads(bg, 620)
        takes = []
        for P in list(range(256, 301)) + [310, 320, 340, 380, 420, 460,
                                          500, 505, 509, 510, 511, 512,
                                          513, 514, 515, 516, 517, 518,
                                          519, 520, 521, 522, 530, 560, 600]:
            d = bytearray(bg)
            v = 11
            d[P - 1] = v
            d[P] = v
            d[P + 1] = v
            assert no_triple(d, 620), (seed, P)
            assert rep_heads(d, 620) == [P], (seed, P, rep_heads(d, 620))
            d = bytes(d)
            po = parse1(enc(ORACLE, 1, d))
            pp = parse1(enc(PCLI, 1, d))
            otoc = po[3] if po[0] == "COMP" else po[0]
            ptoc = pp[3] if pp[0] == "COMP" else pp[0]
            mark = "TAKE" if otoc == 2 else ("miss" if otoc == 1 else otoc)
            if otoc == 2:
                takes.append(P)
            w("seed=%d P=%d o_tok=%s p_tok=%s %s" % (seed, P, otoc, ptoc, mark))
        w("seed=%d TAKES=%s" % (seed, takes))
    log.close()


if __name__ == "__main__":
    main()
