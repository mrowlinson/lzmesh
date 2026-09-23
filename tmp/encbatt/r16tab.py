#!/usr/bin/env python3
"""R16 tab: level-table hb census + boundary probes (ARCH-TAB leg).
hb = min(cap, floor(log2(n+1))+5), cap 18 (L1/L5) / 21 (L9).
1) hb step table n=1..300k per level; 2) oracle shape census at hb
transitions (sparse single-spike + alphabet, sizes around steps);
3) failset fail-rate by hb bucket (R15 fail vs pass? pass unknown ->
fail-count shape only + oracle-shape split by hb).
Out: r16work/tab.log"""
import json, subprocess
from collections import Counter

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
WORK = REPO + "/tmp/encbatt/r16work"
ORACLE = PORT + "/oracle_probe"

def hb(n, level):
    import math
    cap = 21 if level == 9 else 18
    v = math.floor(math.log2(n + 1)) + 5
    return min(cap, v)

def enc(level, data):
    p = subprocess.run([ORACLE, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def frames(buf):
    blks, pos, n = [], 0, len(buf)
    while True:
        t = buf[pos]
        if t == 0xFF:
            return blks
        if t == 0x00:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            blks.append(("RAW", ds))
            pos += 5 + ds
        elif t == 0x01:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            fo = int.from_bytes(buf[pos+7:pos+9], "little")
            blks.append(("COMP", ds))
            pos += fo + 10
        else:
            return None

def main():
    log = open(WORK + "/tab.log", "w")
    # 1) step table
    for lv in (1, 5, 9):
        steps = []
        prev = None
        for n in range(1, 300000):
            h = hb(n, lv)
            if h != prev:
                steps.append((n, h))
                prev = h
        log.write("L%d hb steps(n,hb): %s\n" % (lv, steps))
    # 2) boundary probes: sizes straddling each L1 step <= 16393 region
    # sparse single-spike @1/3 + alphabet-256; report oracle shape flips
    import random
    steps1 = [n for n, h in
              ((n, hb(n, 1)) for n in range(1, 20000)) if True]
    bounds = sorted(set(n for n in range(2, 20000)
                        if hb(n, 1) != hb(n - 1, 1)))
    log.write("L1 bounds<20000: %s\n" % bounds)
    for lv in (1, 5, 9):
        bnds = sorted(set(n for n in range(2, 70000)
                          if hb(n, lv) != hb(n - 1, lv)))
        flips = 0
        tot = 0
        for n in bnds:
            for dn in (-1, 0):
                a, b = n + dn, n + dn + 1
                for mk in ("spike", "alpha"):
                    if mk == "spike":
                        da = bytearray(a)
                        da[a // 3] = 0x9A
                        db = bytearray(b)
                        db[b // 3] = 0x9A
                    else:
                        rnd = random.Random(7)
                        da = bytes(rnd.randrange(256) for _ in range(a))
                        db = bytes(rnd.randrange(256) for _ in range(b))
                    fa, fb = frames(enc(lv, bytes(da))), frames(enc(lv, bytes(db)))
                    tot += 1
                    if fa != fb:
                        flips += 1
        log.write("L%d hb-boundary oracle-shape flips: %d/%d\n"
                  % (lv, flips, tot))
    # 3) failset oracle-shape by hb bucket
    rows = [json.loads(l) for l in open(WORK + "/census.jsonl")]
    c = Counter()
    for r in rows:
        lv = int(r["selector"], 16) - 0xE00
        if lv == 0:
            continue
        h = hb(r["size"], lv)
        osh = "MULTI" if r["o_nblk"] > 1 else (
            "RAW1" if r["o_allraw"] else "COMP1")
        c[(lv, h, osh)] += 1
    log.write("failset L1/5/9 oracle-shape x hb:\n")
    for k in sorted(c):
        log.write("  L%d hb%d %s: %d\n" % (k[0], k[1], k[2], c[k]))
    log.close()
    print(open(WORK + "/tab.log").read())

if __name__ == "__main__":
    main()
