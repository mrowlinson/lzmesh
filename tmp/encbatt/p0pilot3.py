#!/usr/bin/env python3
"""R3-A1 pilot: L1 take-pos (S=0 vs S=1) vs (n,p,hb,ml,alias) over corpus.

Oracle take-pos from footer litc (single-token shapes): S = litc - p.
"""
import math, os, subprocess, sys

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt")
from hunts3 import period_in, rep2, predict_layout  # noqa: E402

C1 = 0x995D97CB4C1DB100; M64 = (1 << 64) - 1
def hb(nn): return min(18, math.floor(math.log2(nn + 1)) + 5)
def load(s, o, L): return int.from_bytes(s[o:o + L], "little")
def h1(w, h): return ((w * C1) & M64) >> (64 - h)

def h1_aliases(s, p):
    n = len(s); out = set()
    for nn in (n, n - p):
        h = hb(nn); S = h1(load(s, p, 7), h)
        for i in range(p):
            if i + 7 > n or i == 0: continue
            if h1(load(s, i, 7), h) == S: out.add(i)
    return out

def enc(sel, data):
    r = subprocess.run([os.path.join(PR, "oracle_probe"), "enc", sel],
                       input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=60)
    return r.stdout

def main():
    rows = []
    for seed in range(77):
        for iid, data in corpus_for_seed(seed, "full"):
            if "-period" not in iid: continue
            n = len(data)
            if n < 10: continue
            p12 = period_in(data, 2, 8)
            p18 = period_in(data, 9, 56) if not p12 else 0
            if not p12 and not p18: continue
            p, cls = (p12, "u12") if p12 else (p18, "u18")
            if n - p < 6: continue
            if n - p <= 38 and (rep2(data, p) or rep2(data, p+1)
                                or rep2(data, p+2)): continue
            pred = predict_layout(n, p, cls)
            if not (pred["fo"] < n and pred["fo"] + 10 <= n): continue
            o = enc("e01", data)
            if not o or o[0] != 1 or len(o) < 9: take = "RAW"
            else:
                fo = int.from_bytes(o[7:9], "little")
                if len(o) < fo + 10: take = "SHORT"
                else:
                    f = o[fo:fo+10]
                    tc = int.from_bytes(f[2:4], "little")
                    litc = int.from_bytes(f[6:8], "little")
                    dc = int.from_bytes(f[8:10], "little")
                    take = ("S=%d" % (litc - p)) if (tc == 1 and dc == 1) \
                        else ("tc%d/dc%d" % (tc, dc))
            rows.append((take, n, p, n - p, hb(n), hb(n - p),
                         len(h1_aliases(data, p)), iid))
    from collections import Counter
    print("cells=%d" % len(rows))
    print(Counter(r[0] for r in rows))
    for t in sorted(set(r[0] for r in rows)):
        sub = [r for r in rows if r[0] == t]
        ns = sorted(r[1] for r in sub); ps = sorted(set(r[2] for r in sub))
        print("%-8s n=%d..%d p=%s mlmin=%d aliases=%s e.g.%s"
              % (t, ns[0], ns[-1], ps, min(r[3] for r in sub),
                 sorted(set(r[6] for r in sub)),
                 [r[7] for r in sub[:4]]))
    # S=0 vs S=1: dump compact (n,p,ml,al) lists for eyeballing
    for t in ("S=0", "S=1"):
        sub = sorted((r[1], r[2], r[3], r[6], r[7])
                     for r in rows if r[0] == t)
        print("--- %s (%d):" % (t, len(sub)))
        for x in sub[:40]: print("   n=%d p=%d ml=%d al=%s %s" % x)

if __name__ == "__main__":
    main()
