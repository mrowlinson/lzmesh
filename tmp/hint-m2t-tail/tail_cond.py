#!/usr/bin/env python3
"""M2T-tail: STORE-COND features census (Q2 MISS-branch + Q8 feed) + 19|20 edge mine.
Positives (SKIPPED/unstored): s10-19801(lane-pox) + 5 shadow src_p + 8 Q7 newers.
Negatives (STORED): 8 Q7 src_o + duel srcs (row2 x2, row6 x2) + s10-19743(read=>stored).
Features (TRUSTED: takes+bytes only; roles=L5-model flagged U): covering take
(m,run,len,d,coding), off-in-take, byte-gap Q-src, takeback, ext(src,Q).
0 oracle encs (uses cached takes via fresh enc of 8 cells -- enc-only, no surgery)."""
import sys, json, os, glob
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t")
from m2t_q6v2 import enc, mb_takes, lcp
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
VDIRS = [R + "/tmp/verify-s/head-full/vectors", R + "/tmp/verify-s/head-hold/vectors",
         R + "/tmp/umerge2/full/vectors", R + "/tmp/byteexact/rescore-t/vectors"]

def findvec(prefix, sel):
    for d in VDIRS:
        g = glob.glob(d + "/" + prefix + "-0x" + sel + ".bin")
        if g:
            return g[0]
    raise KeyError(prefix + sel)

# (cellprefix, sel, Q, src, label)
SITES = [
    # Q7 pairs (A-lane-4-7 sec1): src_o=NEG, newer=POS
    ("s08-n1025-alphabet", "e09", 495, 209, "Q7-31-oNEG"),
    ("s08-n1025-alphabet", "e09", 495, 329, "Q7-31-nPOS"),
    ("s02-n65537-sparse", "e09", 38737, 17765, "Q7-962-oNEG"),
    ("s02-n65537-sparse", "e09", 38737, 27500, "Q7-962-nPOS"),
    ("s07-n4095-alphabet", "e09", 2088, 1473, "Q7-255-oNEG"),
    ("s07-n4095-alphabet", "e09", 2088, 1980, "Q7-255-nPOS"),
    ("s07-n4095-alphabet", "e09", 2111, 715, "Q7-260-oNEG"),
    ("s07-n4095-alphabet", "e09", 2111, 1918, "Q7-260-nPOS"),
    ("s07-n4095-alphabet", "e09", 3312, 801, "Q7-514-oNEG"),
    ("s07-n4095-alphabet", "e09", 3312, 842, "Q7-514-n1POS"),
    ("s07-n4095-alphabet", "e09", 3312, 1032, "Q7-514-n2POS"),
    ("s07-n4095-alphabet", "e09", 3664, 2754, "Q7-587-oNEG"),
    ("s07-n4095-alphabet", "e09", 3664, 3396, "Q7-587-nPOS"),
    ("s07-n4095-alphabet", "e09", 4018, 2803, "Q7-669-oNEG"),
    ("s07-n4095-alphabet", "e09", 4018, 3208, "Q7-669-nPOS"),
    ("s01-n100000-sparse", "e01", 33294, 16266, "Q7-e01-oNEG"),
    ("s01-n100000-sparse", "e01", 33294, 23076, "Q7-e01-nPOS"),
    # Q1 shadows: src_p=POS(+lean tag); s10 via lane-pox
    ("s00-n262144-sparse", "e09", 223222, 223174, "Q1r1-pPOS"),
    ("s19-n100000-sparse", "e09", 97591, 93862, "Q1r4-pPOS"),
    ("s19-n100000-sparse", "e09", 97736, 94007, "Q1r5-pPOS"),
    ("s20-n65537-sparse", "e09", 48551, 46071, "Q1r7-pPOS"),
    ("s20-n65537-sparse", "e09", 48588, 46108, "Q1r8-pPOS"),
    ("s10-n100000-alphabet", "e09", 19807, 19801, "Q1r3-poxPOS"),
    ("s10-n100000-alphabet", "e09", 19807, 19743, "Q1r3-oNEG"),
    # Q1 duels: both srcs NEG
    ("s02-n32768-alphabet", "e09", 540, 535, "Q1r2-oNEG"),
    ("s02-n32768-alphabet", "e09", 540, 520, "Q1r2-pNEG"),
    ("s19-n100000-sparse", "e09", 97741, 84314, "Q1r6-oNEG"),
    ("s19-n100000-sparse", "e09", 97741, 94012, "Q1r6-pNEG"),
]

def main():
    cache = {}
    rows = []
    for prefix, sel, Q, src, label in SITES:
        key = (prefix, sel)
        if key not in cache:
            vf = findvec(prefix, sel)
            data = bytes(open(vf, "rb").read())
            T, de = mb_takes(enc(OP, sel, data))
            cache[key] = (data, T)
            print(f"# {vf} ntakes={len(T)} decerr={de}")
        data, T = cache[key]
        cov = None; covi = None
        for idx, t in enumerate(T):
            if t[0] <= src < t[0] + t[1] + t[2]:
                cov = t; covi = idx; break
        qi = next((idx for idx, t in enumerate(T) if t[0] + t[1] == Q), None)
        if cov is None:
            feat = "RUN/UNCOVERED"
        else:
            m, run, ml, d, nw, sl, b = cov
            feat = (f"cov-t{covi}(m{m},r{run},l{ml},d{d},{'NEW' if nw else 'REP'+str(sl)}) "
                    f"off={src - m} {'MATCH' if src >= m + run else 'RUNbyte'} "
                    f"takeback={qi - covi if qi is not None else '?'}")
        e = lcp(data, Q, src) if (0 <= src < len(data) and Q < len(data)) else -1
        rows.append((label, prefix, sel, Q, src, Q - src, feat, e))
        print(f"{label}: Q{Q} src{src} gap{Q - src} ext{e} {feat}")
    # 19|20 mine over 43 ties
    ties = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
    lo = [t for t in ties if min(t["do"], t["dp"]) <= 19]
    hi = [t for t in ties if min(t["do"], t["dp"]) > 19]
    print(f"# ties min-dist<=19: {len(lo)}/43; >19: {len(hi)}/43")
    for t in sorted(lo, key=lambda t: min(t["do"], t["dp"])):
        print(f"  lo: {t['cell']} i{t['i']} Q{t['m'] + t['run']} l{t['len']} "
              f"do{t['do']} dp{t['dp']} tb{t['tb_do']}/{t['tb_dp']}")
    import collections
    c = collections.Counter(min(t["do"], t["dp"]) for t in ties)
    print("# min-dist hist:", sorted(c.items()))

if __name__ == "__main__":
    main()
