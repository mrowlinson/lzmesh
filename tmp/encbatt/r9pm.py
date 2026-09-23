#!/usr/bin/env python3
"""R9-T1: PM replica (port-exact) + tie-break search for oracle rule."""
import json
from functools import cmp_to_key

FORE = "tmp/portrepo/results/encbatt-r8foren/"
ties = json.load(open(FORE + "r9ties.json"))
treemiss = json.load(open(FORE + "r9treemiss.json"))

def w23(nsym, maxlen):
    v = nsym & 0xFFFFFFFF
    n = 0
    M = 0xFFFFFFFF
    if (v & 0xFFFF0000) == 0: n += 16; v = (v << 16) & M
    if (v & 0xFF000000) == 0: n += 8; v = (v << 8) & M
    if (v & 0xF0000000) == 0: n += 4; v = (v << 4) & M
    if (v & 0xC0000000) == 0: n += 2; v = (v << 2) & M
    if (v & 0x80000000) == 0: n += 1
    w = 34 - n
    return w if w < maxlen else maxlen

class PM:
    def __init__(self, freq, nsym):
        self.syms = [i for i in range(nsym) if freq[i]]
        self.freq = freq
        # pool entries: [w, l, r]; leaves: l=-1, r=sym
        self.pool = [[freq[s], -1, s] for s in self.syms]
        self.n = len(self.syms)
        self.exp_cache = {}
    def expand(self, idx):
        if idx in self.exp_cache:
            return self.exp_cache[idx]
        st = [idx]; out = []
        while st:
            c = st.pop()
            w, l, r = self.pool[c]
            if l == -1:
                out.append(r)
            else:
                st.append(r); st.append(l)
        self.exp_cache[idx] = out
        return out
    def solve(self, limit, cmp):
        n = self.n
        if n < 2 or n > (1 << limit):
            return None
        pool = [[f, -1, s] for s, f in
                ((self.syms[i], self.pool[i][0]) for i in range(n))]
        self.pool = pool
        self.exp_cache = {}
        key = cmp_to_key(lambda a, b: cmp(self, a, b))
        cur = list(range(n))
        cur.sort(key=key)
        for lv in range(1, limit):
            nxt = []
            for i in range(0, len(cur) - 1, 2):
                a, b = cur[i], cur[i + 1]
                pool.append([pool[a][0] + pool[b][0], a, b])
                nxt.append(len(pool) - 1)
            for i in range(n):
                nxt.append(i)
            nxt.sort(key=key)
            cur = nxt
        take = 2 * n - 2
        if len(cur) < take:
            return None
        nsym = len(self.freq)
        lens = [0] * nsym
        for k in range(take):
            for s in self.expand(cur[k]):
                lens[s] += 1
                if lens[s] > limit:
                    return None
        # kraft check
        tot = sum(1 << (16 - l) for l in lens if l)
        if tot != 0x10000:
            return None
        return lens

def port_cmp(pm, a, b):
    wa, wb = pm.pool[a][0], pm.pool[b][0]
    if wa != wb: return -1 if wa < wb else 1
    sa, sb = pm.expand(a), pm.expand(b)
    for x, y in zip(sa, sb):
        if x != y: return -1 if x < y else 1
    if len(sa) != len(sb): return -1 if len(sa) < len(sb) else 1
    return 0

def mk_cmp(leaf_first, second):
    """leaf_first: True=leaves before pkgs, False=pkgs first, None=no sep.
    second: 'minsym'|'maxsym'|'lex'|'insert'|'count'."""
    def cmp(pm, a, b):
        wa, wb = pm.pool[a][0], pm.pool[b][0]
        if wa != wb: return -1 if wa < wb else 1
        pa = 1 if pm.pool[a][1] != -1 else 0
        pb = 1 if pm.pool[b][1] != -1 else 0
        if leaf_first is not None and pa != pb:
            if leaf_first: return 1 if pa else -1
            else: return -1 if pa else 1
        sa, sb = pm.expand(a), pm.expand(b)
        if second == 'minsym':
            ka, kb = min(sa), min(sb)
        elif second == 'maxsym':
            ka, kb = max(sa), max(sb)
        elif second == 'count':
            ka, kb = len(sa), len(sb)
        elif second == 'insert':
            ka, kb = a, b
        elif second == 'lex':
            for x, y in zip(sa, sb):
                if x != y: return -1 if x < y else 1
            ka, kb = len(sa), len(sb)
        else: raise ValueError
        if ka != kb: return -1 if ka < kb else 1
        # final fallback: insertion (stable)
        if a != b: return -1 if a < b else 1
        return 0
    return cmp

def rung_of(t):
    """Determine port winning rung q: PM(q)==plens for q in {L-1,L}."""
    f = t["freq"]; ns = len(f)
    pm = PM(f, ns)
    l10 = pm.solve(10, port_cmp)
    if l10 is None: return None
    umax = max(l10)
    u10 = sum(1 for x in f if x)
    w = w23(u10, 10)
    L = min(w, umax)
    L = max(2, min(10, L))
    for q in (L, L - 1):
        pm2 = PM(f, ns)
        if pm2.solve(q, port_cmp) == t["plens"]:
            return q, L
    return None

if __name__ == "__main__":
    # validate port replica + determine rungs
    print("=== port-PM replica validation ===")
    bad = 0
    qs = {}
    for t in ties + treemiss:
        r = rung_of(t)
        if r is None:
            bad += 1
            print(f"  NO-RUNG {t['tag']} blk{t['blk']}")
        else:
            qs[(t["tag"], t["blk"])] = r
    print(f"  unrunged: {bad}/{len(ties)+len(treemiss)}")
    import pickle
    pickle.dump(qs, open("tmp/encbatt/r9rungs.pkl", "wb"))
    # tie-break search on ties
    print("=== oracle tie-break search (exact olens /37) ===")
    cands = {}
    for lf in [True, False, None]:
        for second in ['minsym', 'maxsym', 'lex', 'insert', 'count']:
            cands[f"lf={lf},2nd={second}"] = mk_cmp(lf, second)
    for name, cmp in cands.items():
        m = 0
        for t in ties:
            qL = qs.get((t["tag"], t["blk"]))
            if qL is None: continue
            pm = PM(t["freq"], len(t["freq"]))
            if pm.solve(qL[0], cmp) == t["olens"]:
                m += 1
        print(f"  {name}: {m}")
