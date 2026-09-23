# padcheck2 — pad-zero via proven replay.full_decode consumption. Own code.
import sys, json
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap07b8")
import harness as H, replay as R

def padzero(encb, b, f):
    st, e = R.full_decode(encb, b, f)
    if st is None: return (None, "dec:" + e)
    L = H.lanes(encb, b)
    p = b["pos"]; base = p + b["bo"]
    bad = []
    for li in range(8):
        ln = L["lanes"][li]
        if ln <= 0: continue
        stt = sum(L["lanes"][:li])
        u = st["used"][li]
        if u > ln * 8: return (None, "overuse L%d u=%d len=%d" % (li, u, ln))
        for bit in range(u, ln * 8):
            by = encb[base + stt + bit // 8]
            if (by >> (bit % 8)) & 1: bad.append((li, bit, by))
    return ((len(bad) == 0, bad[:12], list(st["used"]), list(L["lanes"])), "")

if __name__ == "__main__":
    alg = int(sys.argv[1], 0); gen = sys.argv[2]; n = int(sys.argv[3]); seed = int(sys.argv[4])
    kw = json.loads(sys.argv[5]) if len(sys.argv) > 5 else {}
    g = {"text": H.g_text(n, seed), "rand": H.g_rand(n, kw.get("alpha", 256), seed),
         "per": H.g_per(n, kw.get("per", 8), seed),
         "matchdist": H.g_matchdist(n, kw.get("dist", 1000), kw.get("mlen", 500), seed),
         "tailmerge": H.g_tailmerge(n, kw.get("tail", 200), seed),
         "run": H.g_run(n, kw.get("ch", 0x41)), "rawsplit": H.g_rawsplit(n, seed)}[gen]
    e = H.enc(g, alg)
    blks, _, ok, err = H.walk(e)
    print("walk", ok, err, "nblk", len(blks), "elen", len(e))
    for i, b in enumerate(blks):
        if b["tag"] == 0: print("b%d RAW" % i); continue
        f = H.footer(e, b)
        if not any(m == 2 for m in f["modes"]):
            print("b%d no-H rs=%d" % (i, (H.lanes(e, b).get("rs")))); continue
        r, ee = padzero(e, b, f)
        if r is None: print("b%d FAIL %s" % (i, ee)); continue
        print("b%d padzero=%s nbad=%d bad=%s" % (i, r[0], len(r[1]) if not r[0] else 0, r[1]))
        print("   used=%s lanes=%s" % (r[2], r[3]))
