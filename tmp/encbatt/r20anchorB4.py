#!/usr/bin/env python3
"""R20 ANCHOR-B4: tail-minimum for takes (ARCH-ANCHOR leg). B3 bg
truncated to short n: P=259/261/263/265 take-or-miss vs tail length.
Out: r20work/anchorB4.log"""
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r20work"
ORACLE = PORT + "/oracle_probe"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=120)
    return p.stdout if p.returncode == 0 else None


def otok(buf):
    if buf is None or buf[0] != 0x01:
        return buf[0] if buf else None
    fo = int.from_bytes(buf[7:9], "little")
    return int.from_bytes(buf[fo + 2:fo + 4], "little")


def build_bg(n, A, seed):
    import random
    rng = random.Random(seed)
    s = bytearray([rng.randint(1, A), rng.randint(1, A)])
    seen = set()
    while len(s) < n:
        cands = list(range(1, A + 1))
        rng.shuffle(cands)
        for v in cands:
            if len(s) >= 2 and s[-1] == v and s[-2] == v:
                continue
            t = bytes([s[-2], s[-1], v])
            if t in seen:
                continue
            seen.add(t)
            s.append(v)
            break
        else:
            return None
    return bytes(s)


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/anchorB4.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    bg = build_bg(620, 10, 777)
    for n in (268, 270, 272, 274, 276, 280, 290):
        row = []
        for P in (259, 261, 263, 265):
            d = bytearray(bg[:n])
            d[P - 1] = 11
            d[P] = 11
            d[P + 1] = 11
            t = otok(enc(ORACLE, 1, bytes(d)))
            row.append("P%d:t%d" % (P, t))
        w("n=%d tail263=%d %s" % (n, n - 265, " ".join(row)))
    log.close()


if __name__ == "__main__":
    main()
