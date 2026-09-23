#!/usr/bin/env python3
"""pack6f Task2: SOLVER — package-merge T5 (n=51 u=44) + h6 falsifier (throwaway).
S3.7 L272-283: maxlen 10/5, PM quantum w23=min(34-clz(nSym),maxlen),
overflow doubles+rebuilds, canonical asc, Kraft exact.
Cross-check: DP exact-minimum (2nd method) + random PM-vs-DP trials.
h6 lit freqs (verbatim RAW pre-data): syms 1-7 x2, syms 8-44 x1.
"""
import random, sys

def clz32(x):
    return 32 - x.bit_length()

def w23(nsym, maxlen):
    return min(34 - clz32(nsym), maxlen)

def package_merge(freqs, L):
    """freqs: list of (freq>0, sym). Returns {sym: length}. Classic PM."""
    base = sorted([(f, (s,)) for f, s in freqs])
    prev = base
    for _ in range(1, L):
        pk = []
        for j in range(0, len(prev) - 1, 2):
            pk.append((prev[j][0] + prev[j+1][0], prev[j][1] + prev[j+1][1]))
        prev = sorted(pk + base)
    # final selection: 2n-2 smallest... standard ending: take items while
    # count... use textbook ending: select from final list the (2n-2) smallest? No:
    # Correct ending: number selected t = 2*n - 2 where n = #symbols? That exceeds len.
    # Use Moffat/Turpin ending: len counts via "take smallest, count inclusions".
    raise AssertionError("unused")

def pm_lengths(freqs, L):
    """Package-merge via Lathrop-style lists. freqs: [(freq,sym)] all >0."""
    n = len(freqs)
    assert n >= 2
    base = sorted([(f, [s]) for f, s in freqs])
    lists = [base]
    for _ in range(1, L):
        prev = lists[-1]
        pk = []
        for j in range(0, len(prev) - 1, 2):
            pk.append((prev[j][0] + prev[j+1][0], prev[j][1] + prev[j+1][1]))
        lists.append(sorted(pk + base))
    # ending: from last list take the (2n-2) smallest? verified vs DP below.
    # Textbook (e.g. Witten/Moffat/Bell): "choose 2n-2 packages from final list"
    # then length[s] = #(chosen packages containing s).
    final = lists[-1]
    t = 2*n - 2
    assert len(final) >= t, (len(final), t)
    chosen = final[:t]
    lens = {s: 0 for _, s in freqs}
    for _, syms in chosen:
        for s in syms:
            lens[s] += 1
    return lens

def dp_llh(ofreqs, L):
    """Exact min-cost length-limited Huffman via slot DP (2nd method).
    ofreqs: [(freq,sym)] freq>0. Returns ({sym:len}, mincost). Monotone opt."""
    items = sorted(ofreqs, reverse=True)  # freq desc
    n = len(items)
    S = 1 << L
    INF = 1 << 60
    # dp[s] = min cost using exactly s slots after placing k symbols
    dp = [INF]*(S+1)
    dp[0] = 0
    back = []  # per symbol: choice array
    for k in range(n):
        f = items[k][0]
        ndp = [INF]*(S+1)
        ch = [-1]*(S+1)
        for s in range(S+1):
            if dp[s] == INF:
                continue
            for l in range(1, L+1):
                w = 1 << (L-l)
                ns = s + w
                if ns > S:
                    continue
                c = dp[s] + f*l
                if c < ndp[ns]:
                    ndp[ns] = c
                    ch[ns] = l
        back.append(ch)
        dp = ndp
    # best complete state: min over s (optimum is complete, but take min)
    best = min(range(S+1), key=lambda s: dp[s])
    assert dp[best] < INF
    lens = {}
    s = best
    for k in range(n-1, -1, -1):
        l = back[k][s]
        assert l > 0, (k, s)
        lens[items[k][1]] = l
        s -= (1 << (L-l))
    assert s == 0
    return lens, dp[best]

def kraft(lens, maxl=16):
    tot = sum(1 << (maxl - l) for l in lens.values())
    return tot

def cost(freqs, lens):
    return sum(f*lens[s] for f, s in freqs)

# ---- validate PM vs DP on random cases ----
random.seed(1234)
for trial in range(300):
    n = random.randint(2, 30)
    L = random.randint(2, 8)
    fr = [(random.randint(1, 50), i) for i in range(n)]
    # PM needs enough capacity: n <= 2^L
    if n > (1 << L):
        continue
    lp = pm_lengths(fr, L)
    if any(v == 0 for v in lp.values()):
        print(f"PM DEGENERATE trial={trial} n={n} L={L}: {sorted(lp.values())}")
        sys.exit(1)
    ld, dc = dp_llh(fr, L)
    cp = cost(fr, lp)
    if cp != dc:
        print(f"PM/DP MISMATCH trial={trial} n={n} L={L} pm={cp} dp={dc}")
        print("pm lens:", sorted(lp.values()), "dp lens:", sorted(ld.values()))
        sys.exit(1)
print("PM-vs-DP: 300 trials agree (cost-optimal)")

# ---- T5 h6 lits: syms 1-7 x2, 8-44 x1 ----
h6f = [(2, s) for s in range(1, 8)] + [(1, s) for s in range(8, 45)]
for nsym_hyp in (44, 256):
    print(f"w23(nSym={nsym_hyp},10) = {w23(nsym_hyp,10)}")
Lh = w23(44, 10)
print(f"h6 limit q={Lh} (nSym=used=44 hypothesis)")
lens = pm_lengths(h6f, Lh)
cp = cost(h6f, lens)
ld, dc = dp_llh(h6f, Lh)
print(f"h6 PM cost={cp} DPmin={dc} kraft16=0x{kraft(lens):x} "
      f"(expect 0x10000) maxlen={max(lens.values())}")
mix = {}
for l in lens.values():
    mix[l] = mix.get(l, 0) + 1
print(f"h6 len mix: {sorted(mix.items())}")
d5 = sorted(s for s, l in lens.items() if l == 5)
print(f"h6 len5 syms ({len(d5)}): {d5}")
# per-symbol lengths syms 1..44
print("h6 len[1..44]:", [lens[s] for s in range(1, 45)])
assert cp == dc and kraft(lens) == 0x10000

# ---- h6 header cost: bitmap + meta ----
# nonzero syms 1..44 -> groups 0-5 -> bm=0x3f used=48, values=len[0..47]
full = [0]*256
for s, l in lens.items():
    full[s] = l
vals = full[0:48]
from collections import Counter
mc = Counter(vals)
print(f"h6 used vals: {dict(sorted(mc.items()))}")
mf = [(c, v) for v, c in mc.items()]
print(f"w23(meta nSym=3,5)={w23(3,5)} w23(meta nSym=11,5)={w23(11,5)}")
Lm = w23(3, 5)
mlens = pm_lengths(mf, Lm)
mld, mdc = dp_llh(mf, Lm)
mcp = cost(mf, mlens)
print(f"h6 meta lens: {sorted(mlens.items())} cost={mcp} DPmin={mdc} "
      f"kraft16=0x{kraft(mlens):x}")
assert mcp == mdc and kraft(mlens) == 0x10000
C = 33 + 32 + mcp + cp
print(f"h6 lit-C = 33(meta) + 32(bitmap) + {mcp}(values) + {cp}(payload) = {C}")
print(f"threshold 8*51=408: C {'>=' if C >= 408 else '<'} 408 -> "
      f"{'ROLLBACK TAKEN (S5.5 holds)' if C >= 408 else 'FALSIFIED: S5.5 bits-rule BREAKS'}")

# ---- uniform-44 check (i1/l1 shape): freq 11 each ----
uf = [(11, s) for s in range(1, 45)]
ul = pm_lengths(uf, w23(44, 10))
uc = cost(uf, ul)
uld, udc = dp_llh(uf, w23(44, 10))
umix = Counter(ul.values())
print(f"uniform44: mix={sorted(umix.items())} (observed i1/l1: 20x5+24x6) "
      f"cost={uc} DPmin={udc} kraft=0x{kraft(ul):x}")
u5 = sorted(s for s, l in ul.items() if l == 5)
print(f"uniform44 len5 syms: {u5} (observed: 25-44)")

# ---- h1-meta reproduction: values {0:4, 5:20, 6:24} ----
h1mf = [(4, 0), (20, 5), (24, 6)]
h1ml = pm_lengths(h1mf, w23(3, 5))
print(f"h1-meta PM: {sorted(h1ml.items())} (observed: 0->2, 5->2, 6->1)")
