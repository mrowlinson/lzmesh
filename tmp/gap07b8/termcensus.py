# termcensus — last-token (+first-token) fields per COMP block via replay.full_decode
import sys, json
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap07b8")
import harness as H, replay as R

def fields(t):
    newd = (t >> 5) & 1
    if newd: return "newd=1 len5=%d" % (t & 31)
    return "newd=0 rep=%d len3=%d" % ((t >> 3) & 3, t & 7)

def census(alg, gen, n, seed, kw):
    g = {"text": H.g_text(n, seed), "rand": H.g_rand(n, kw.get("alpha", 256), seed),
         "per": H.g_per(n, kw.get("per", 8), seed),
         "matchdist": H.g_matchdist(n, kw.get("dist", 1000), kw.get("mlen", 500), seed),
         "tailmerge": H.g_tailmerge(n, kw.get("tail", 200), seed),
         "run": H.g_run(n, kw.get("ch", 0x41)), "rawsplit": H.g_rawsplit(n, seed)}[gen]
    e = H.enc(g, alg)
    blks, _, ok, err = H.walk(e)
    print("== alg=%s gen=%s n=%d seed=%d elen=%d nblk=%d" % (hex(alg), gen, n, seed, len(e), len(blks)))
    for i, b in enumerate(blks):
        if b["tag"] == 0:
            print("  b%d RAW ds=%d" % (i, b["ds"])); continue
        f = H.footer(e, b)
        st, ee = R.full_decode(e, b, f)
        if st is None:
            print("  b%d DECFAIL %s" % (i, ee)); continue
        tok = st[1]
        t0, tL = tok[0], tok[-1]
        print("  b%d COMP ds=%d tc=%d first=%02x[%s] last=%02x[%s] lit_short=%d" % (
            i, b["ds"], f["tc"], t0, fields(t0), tL, fields(tL), (tL >> 6) & 3))

if __name__ == "__main__":
    # lines: alg gen n seed kwjson (same as sweep minus id)
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line.startswith("#"): continue
        p = line.split()
        census(int(p[0], 0), p[1], int(p[2]), int(p[3]), json.loads(p[4]) if len(p) > 4 else {})
