#!/usr/bin/env python3
"""R20 ANCHOR-B2: rep0-head straddle on COMPRESSIBLE cert-clean bg
(A=8 greedy no-repeat-triple + no-run, n=270). P=250..265 + NONE:
oracle take-vs-MISS at 257/258 (Q28 step model) vs port u35 cert.
Out: r20work/anchorB2.log"""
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


def parse1(buf):
    if buf is None:
        return ("ENC-FAIL",)
    t = buf[0]
    if t == 0x00:
        return ("RAW", len(buf))
    if t != 0x01:
        return ("OTHER",)
    ds = int.from_bytes(buf[1:5], "little")
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tok = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    lit = int.from_bytes(f[6:8], "little")
    dist = int.from_bytes(f[8:10], "little")
    return ("COMP", ds, bo, fo, modes, tok, lenc, lit, dist, len(buf))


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
            # no 3B run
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
    log = open(WORK + "/anchorB2.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    bg = build_bg(270, 8, 777)
    assert bg and no_triple(bg, 270) and not rep_heads(bg, 270)
    w("bg A=8 built clean")
    tf = WORK + "/anchorB2.bin"
    for P in list(range(250, 266)) + ["NONE", 100, 257, 258]:
        if P == "NONE":
            d = bg
        else:
            d = bytearray(bg)
            v = 9  # outside bg alphabet: run value unique
            d[P - 1] = v
            d[P] = v
            d[P + 1] = v
            assert no_triple(d, 270), P
            assert rep_heads(d, 270) == [P], (P, rep_heads(d, 270))
            d = bytes(d)
        ob = enc(ORACLE, 1, d)
        pb = enc(PCLI, 1, d)
        po, pp = parse1(ob), parse1(pb)
        open(tf, "wb").write(d)
        wp = subprocess.run([EB + "/r20want", tf, "1"],
                            capture_output=True, timeout=180,
                            text=True).stdout.replace("\n", " ")
        agree = "AGREE" if ob == pb else "SPLIT"
        w("P=%s o=%s p=%s %s want=[%s]" % (P, po, pp, agree, wp))
    log.close()


if __name__ == "__main__":
    main()
