# padcheck — per-lane consumed-bit accounting + pad-zero verify (S5.6.b). Own code.
import sys, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap07b8")
import harness as H

def consume(encb, b, f):
    L = H.lanes(encb, b)
    if L.get("err") or L.get("rs", 0) == 0: return None, "no-lanes"
    p = b["pos"]; base = p + b["bo"]; pay = L["pay"]
    starts = [0]
    for x in L["lanes"][:-1]: starts.append(starts[-1] + x)
    rds = [H.Lane(encb, base, s, pay) for s in starts]
    used = [0] * 8
    def take(li, n):
        used[li] += n
        return rds[li].take(n)
    for r in rds:
        if not r.refill(): return None, "refill0"
    counts = [f["litc"], f["tc"], f["lc"], f["dc"]]
    dist_syms = None
    for si in range(4):
        if f["modes"][si] != 2: continue
        if not rds[0].refill(): return None, "href"
        meta = [take(0, 3) for _ in range(11)]
        if not rds[0].refill(): return None, "href2"
        gb = take(0, 32)
        mt, e = H.build_table(meta + [0] * 245)
        if mt is None: return None, "meta"
        mtab, mmax = mt
        need = 8 * bin(gb).count("1")
        got = []; i = 0
        while len(got) < need:
            for r in rds:
                if not r.refill(): return None, "bref"
            for k in range(40):
                if len(got) >= need: break
                li = i % 8; e2 = mtab[rds[li].w & ((1 << mmax) - 1)]
                take(li, e2 & 0xFF); got.append(e2 >> 8); i += 1
        lens = [0] * 256; gi = 0
        for g in range(32):
            if gb & (1 << g):
                for k in range(8): lens[8 * g + k] = got[gi]; gi += 1
        st, e = H.build_table(lens)
        if st is None: return None, "main"
        tab, mx = st
        vals = []; i = 0
        while len(vals) < counts[si]:
            for r in rds:
                if not r.refill(): return None, "sref"
            for k in range(40):
                if len(vals) >= counts[si]: break
                li = i % 8; e2 = tab[rds[li].w & ((1 << mx) - 1)]
                take(li, e2 & 0xFF); vals.append(e2 >> 8); i += 1
        if si == 3: dist_syms = vals
    # suffix pass (S3.6.b/S3.5.b batches of 16) if dist present with suffix bits
    if dist_syms:
        i = 0
        while i < len(dist_syms):
            for r in rds:
                if not r.refill(): return None, "sufref"
            for k in range(16):
                if i >= len(dist_syms): break
                sb = (dist_syms[i] >> 3) & 31
                take(i % 8, sb); i += 1
    return {"used": used, "lanes": L["lanes"], "pay": pay}, ""

def padzero(encb, b, f):
    c, e = consume(encb, b, f)
    if c is None: return (None, e)
    p = b["pos"]; base = p + b["bo"]
    bad = []
    for li in range(8):
        ln = c["lanes"][li]
        if ln <= 0: continue
        st = sum(c["lanes"][:li])
        u = c["used"][li]
        # bits [u, ln*8) must be zero
        for bit in range(u, ln * 8):
            by = encb[base + st + bit // 8]
            if (by >> (bit % 8)) & 1:
                bad.append((li, bit, by))
    return ((len(bad) == 0, bad[:8], c["used"]), "")

if __name__ == "__main__":
    # args: alg gen n seed kwjson
    import json
    alg = int(sys.argv[1], 0); gen = sys.argv[2]; n = int(sys.argv[3]); seed = int(sys.argv[4])
    kw = json.loads(sys.argv[5]) if len(sys.argv) > 5 else {}
    src = {"text": lambda: H.g_text(n, seed), "rand": lambda: H.g_rand(n, kw.get("alpha", 256), seed)}[gen]()
    if gen == "text" and kw: src = H.g_text(n, seed)
    e = H.enc(src, alg)
    blks, _, ok, err = H.walk(e)
    print("walk", ok, err, "nblk", len(blks))
    for i, b in enumerate(blks):
        if b["tag"] == 0: print("b%d RAW" % i); continue
        f = H.footer(e, b)
        if not any(m == 2 for m in f["modes"]): print("b%d no-H" % i); continue
        r, ee = padzero(e, b, f)
        if r is None: print("b%d CONSUME-FAIL %s" % (i, ee)); continue
        print("b%d padzero=%s bad=%s used=%s" % (i, r[0], r[1], r[2]))
