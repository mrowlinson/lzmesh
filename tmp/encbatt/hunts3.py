#!/usr/bin/env python3
"""R3 H1/H2: corpus-wide FIX-A safety hunts (L5/L9, u12/u18 shapes).

H1: current-accept + port==oracle + NO w0_same live query -> must be ZERO
    (else FIX-A hit-rule regresses identical cells).
H2: FIX-A-new-accept (mismatched/prefix<3 aliases only + >=1 hit probe)
    -> oracle must equal port bytes (else FIX-A over-accepts).
"""
import math, os, subprocess, sys

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402

C1 = 0x995D97CB4C1DB100; C2 = 0x97CB4C1DB1000000; C3 = 0x3779B100
M64 = (1 << 64) - 1

def hb(nn, level):
    cap = 21 if level == 9 else 18
    if nn < 1: return 0
    return min(cap, math.floor(math.log2(nn + 1)) + 5)

def load(s, o, L): return int.from_bytes(s[o:o + L], "little")
def h1(w, h): return ((w * C1) & M64) >> (64 - h)
def h2(w, h): return ((w * C2) & M64) >> (64 - h)
def h3(w): return ((w * C3) & 0xFFFFFFFF) >> 20

def period_in(s, lo, hi):
    n = len(s)
    for p in range(lo, hi + 1):
        if n < p + 2: continue
        ok = True
        for i in range(p, n):
            if s[i] != s[i - p]: ok = False; break
        if ok: return p
    return 0

def rep2(s, q):
    n = len(s)
    if q == 0 or q + 2 > n: return 0
    return s[q] == s[q-1] and s[q+1] == s[q]

def cprefix(a, b):
    k = 0
    for x, y in zip(a, b):
        if x != y: break
        k += 1
    return k

BIG = (7, h1, 0), (5, h2, 1)  # (L, fn, qidx) -- rebuilt per-hb below

def slots_detail(s, p, level):
    """Per-hb: list of (live, alias_ge1, matched_ge1, w0_same) per query.

    matched = common-prefix >= fresh floor (3 for L5/L9).
    Returns (current_accept, fixa_accept, no_w0_same_anywhere).
    """
    n = len(s)
    cur = True
    fixa = True
    no_w0 = True
    for nn in (n, n - p):
        h = hb(nn, level)
        if h == 0 or h > 21:
            cur = False; fixa = False; continue
        queries = []
        if level == 1:
            if p + 7 <= n: queries.append((7, h1, 0))
        else:
            if p + 7 <= n: queries.append((7, h1, 0))
            if p + 5 <= n: queries.append((5, h2, 1))
        hit = False
        for (Lq, fq, qidx) in queries:
            S = fq(load(s, p, Lq), h)
            alias = False; matched = False; w0s = False; w0x = False
            for i in range(p):
                for (Lh, fh, hidx) in ((7, h1, 0), (5, h2, 1)):
                    if level == 1 and hidx > 0: break
                    if i + Lh > n: continue
                    if fh(load(s, i, Lh), h) != S: continue
                    if i == 0:
                        if hidx == qidx: w0s = True
                        else: w0x = True
                        continue
                    alias = True
                    if cprefix(s[i:i+Lh], s[p:p+Lq]) >= 3: matched = True
            if alias: cur = False
            if matched: fixa = False
            else:
                if not alias and w0s and not w0x:
                    hit = True
                    no_w0 = False
        if level != 1:
            if p + 3 > n:
                cur = False; fixa = False
            else:
                S = h3(load(s, p, 3) & 0xFFFFFFFF)
                alias = False; matched = False; w0s = False
                for i in range(p):
                    if i + 3 > n: continue
                    if h3(load(s, i, 3) & 0xFFFFFFFF) != S: continue
                    if i == 0: w0s = True; continue
                    alias = True
                    if cprefix(s[i:i+3], s[p:p+3]) >= 3: matched = True
                if alias: cur = False
                if matched: fixa = False
                else:
                    if not alias and w0s:
                        hit = True
                        no_w0 = False
        if not hit: fixa = False
    return cur, fixa, no_w0

def enc(cli, sel, data):
    r = subprocess.run([os.path.join(PR, cli), "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=120)
    return r.returncode, r.stdout

def len_escape_n(mc):
    if mc <= 30: return 0
    rest = mc - 31
    return 1 if rest <= 254 else 5

def predict_u12(n, p):
    li = 0
    if p - 1 > 2: li += 1
    mc = n - p - 2
    li += len_escape_n(mc)
    lc = li
    mlen = 0 if lc == 0 else 1  # trivial: 0->RAW else REPEAT/RAW; lc<=6 no-H
    # all-eq unknown here; lenb: REPEAT->1 else lc. footer lc exact regardless.
    bo = 9 + p + 1 + lc + 1  # upper bound; exact iff len RAW... refined below
    return mc, lc, bo

def predict_layout(n, p, cls):
    li = []
    if cls == "u12":
        if p - 1 > 2: li.append(p - 4)
    else:
        li.append(p - 4)
    mc = n - p - 2
    if mc > 30:
        rest = mc - 31
        if rest <= 254:
            li.append(rest)
        else:
            li += [0xff, rest & 0xff, (rest >> 8) & 0xff,
                   (rest >> 16) & 0xff, (rest >> 24) & 0xff]
    lc = len(li)
    alleq = len(set(li)) <= 1
    # mode_trivial: 0->RAW(0); all-eq->REPEAT(1); n<=10: 8n<=n+73->RAW(0)
    if lc == 0: mlen = 0
    elif alleq: mlen = 1
    elif 8 * lc <= lc + 73: mlen = 0
    else: mlen = 2
    lenb = 1 if mlen == 1 else lc
    modes = 0 | (1 << 3) | (mlen << 6) | (1 << 9)  # lit RAW,tok REP,len,dist REP
    bo = 9 + p + 1 + lenb + 1
    fo = bo if cls == "u12" else bo + 5
    return {"bo": bo, "fo": fo, "modes": modes, "tc": 1, "lc": lc,
            "litc": p, "dc": 1}

def parse_comp(o):
    if not o or o[0] != 1 or len(o) < 9: return None
    ds = int.from_bytes(o[1:5], "little"); bo = int.from_bytes(o[5:7], "little")
    fo = int.from_bytes(o[7:9], "little")
    if len(o) < fo + 10: return None
    f = o[fo:fo+10]
    return {"bo": bo, "fo": fo, "modes": int.from_bytes(f[0:2], "little"),
            "tc": int.from_bytes(f[2:4], "little"),
            "lc": int.from_bytes(f[4:6], "little"),
            "litc": int.from_bytes(f[6:8], "little"),
            "dc": int.from_bytes(f[8:10], "little")}

def main():
    levels = (5, 9) if len(sys.argv) < 2 else (int(sys.argv[1]),)
    H1, H2, H2bad = [], [], []
    nshape = 0
    for seed in range(77):
        for iid, data in corpus_for_seed(seed, "full"):
            if "-period" not in iid: continue
            n = len(data)
            if n < 4: continue
            p12 = period_in(data, 2, 8)
            p18 = period_in(data, 9, 56) if not p12 else 0
            for level in levels:
                sel = "e%02d" % level
                p, cls = (p12, "u12") if p12 else ((p18, "u18") if p18 else (0, ""))
                if not p: continue
                ml = n - p
                if ml < 3: continue  # L5/L9 fresh floor
                if ml <= 38 and (rep2(data, p) or rep2(data, p+1) or rep2(data, p+2)):
                    continue  # G4 (u12; u18-long skips but ml<=38 short here)
                # TIER precheck via port layout math is skipped: use port tag
                cur, fixa, no_w0 = slots_detail(data, p, level)
                if not cur and not fixa: continue
                # comp_keep: TIER-1 D>fo + TIER-2 outpos<=n + C-gates + Q18
                pred = predict_layout(n, p, cls)
                fo, bo = pred["fo"], pred["bo"]
                gates_ok = (n > 0 and fo < n and bo <= fo and bo >= 9)
                keep = gates_ok and (n > fo) and (fo + 10 <= n) and p != 0
                if not keep: continue  # TIER vetoes: slots moot, port stays RAW
                pred = predict_layout(n, p, cls)
                nshape += 1
                rc1, o = enc("oracle_probe", sel, data)
                rc2, q = enc("port_cli", sel, data)
                same = (rc1 == 0 and rc2 == 0 and o == q)
                if cur and same and no_w0 and o[:1] == b"\x01":
                    H1.append((iid, sel, cls, len(o)))
                if fixa and not cur:
                    # port currently RAW; oracle must show predicted shape
                    got = parse_comp(o) if rc1 == 0 else None
                    if got == pred:
                        H2.append((iid, sel, cls))
                    else:
                        H2bad.append((iid, sel, cls, got, pred))
    print("levels=%s shape_cells=%d" % (levels, nshape))
    print("H1 (regress-risk, want 0): %d" % len(H1))
    for x in H1[:20]: print("  ", x)
    print("H2 (new-fix, want all-identical-COMP): %d" % len(H2))
    for x in H2[:20]: print("  ", x)
    print("H2bad (over-accept, want 0): %d" % len(H2bad))
    for x in H2bad[:20]: print("  ", x)

if __name__ == "__main__":
    main()
