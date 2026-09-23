"""V2 far-match ladder. Own code. L9=0xE09."""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_encode, E00, E01, E05, E09

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v2.log")
RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v2_results.txt")

def log(s):
    print(s, flush=True)
    open(LOG, "a").write(s + "\n")

M = 1048576
K = 1024

def randbytes(seed, n):
    return random.Random(seed).randbytes(n)

def one_dist(dist, seed=1, alg=E09):
    """DIST = G+8192. Returns (e_hit, e_miss, gain)."""
    R = randbytes(seed*1000+1, 8192)
    G = dist - 8192
    assert G > 0
    F = randbytes(seed*1000+2, G)
    I = randbytes(seed*1000+3, 8192)
    prefix = R + F
    del R, F
    R2 = randbytes(seed*1000+1, 8192)  # re-derive R for suffix copy (avoid holding 2 copies? still need)
    # Actually prefix[:8192] is R. suffix copy = prefix[:8192]
    hit = prefix + prefix[:8192]
    t0 = time.time()
    rh, _ = apple_encode(hit, alg)
    th = time.time() - t0
    del hit
    miss = prefix + I
    del prefix, I
    t0 = time.time()
    rm, _ = apple_encode(miss, alg)
    tm = time.time() - t0
    del miss
    gain = rm - rh
    return rh, rm, gain, th, tm

def cell(name, dist, seed, alg, pred):
    algname = {E09:"L9",E05:"E05",E01:"E01"}.get(alg, hex(alg))
    try:
        rh, rm, gain, th, tm = one_dist(dist, seed, alg)
        meas = "HIT" if gain > 4000 else ("MISS" if gain < 500 else "MID")
        ok = (meas == pred)
        # MID counts as FAIL unless pred MID
        status = "PASS" if ok else "FAIL"
        log(f"{name}: DIST={dist//M}M seed={seed} {algname} e_hit={rh} e_miss={rm} gain={gain} tH={th:.1f}s tM={tm:.1f}s pred={pred} meas={meas} -> {status}")
        return (name, pred, meas, gain, rh, rm, status)
    except Exception as e:
        log(f"{name}: DIST={dist//M}M seed={seed} {algname} EXC {e!r} pred={pred} -> ERROR")
        return (name, pred, "ERROR", 0, 0, 0, "ERROR")

def main():
    import sys as _s
    only = _s.argv[1:]  # optional cell filter substrings
    if not os.path.exists(LOG):
        open(LOG, "w").write("")
    else:
        # append run separator, don't wipe (checkpoint)
        open(LOG, "a").write("--- rerun ---\n")
    cells = [
        ("V2-01", 32*M, 1, E09, "HIT"),
        ("V2-02", 40*M, 1, E09, "HIT"),
        ("V2-03", 42*M, 1, E09, "HIT"),
        ("V2-04", 44*M, 1, E09, "MISS"),
        ("V2-05", 48*M, 1, E09, "MISS"),
        ("V2-06", 64*M, 1, E09, "MISS"),
        ("V2-07", 96*M, 1, E09, "MISS"),
        ("V2-08", 128*M, 1, E09, "MISS"),
        ("V2-09", 192*M, 1, E09, "MISS"),
        ("V2-10", 256*M, 1, E09, "MISS"),
        ("V2-13", 42*M, 2, E09, "HIT"),
        ("V2-14", 42*M, 3, E09, "HIT"),
        ("V2-15", 44*M, 2, E09, "MISS"),
        ("V2-16", 44*M, 3, E09, "MISS"),
        ("V2-17", 32*M, 1, E01, "HIT"),
        ("V2-18", 40*M, 1, E01, "MISS"),
        ("V2-19", 32*M, 1, E05, "HIT"),
    ]
    # heavy tail separate (run explicitly)
    heavy = [
        ("V2-11", 512*M, 1, E09, "MISS"),
        ("V2-12", 1024*M, 1, E09, "MISS"),
    ]
    if any("heavy" in a for a in only):
        cells = heavy
        only = []
    rows = []
    for c in cells:
        if only and not any(s in c[0] for s in only):
            continue
        rows.append(cell(*c))
        # checkpoint results incrementally
        with open(RES, "a") as f:
            r = rows[-1]
            f.write(f"{r[0]} pred={r[1]} meas={r[2]} gain={r[3]} e_hit={r[4]} e_miss={r[5]} {r[6]}\n")
    npass = sum(1 for r in rows if r[6]=="PASS")
    nfail = sum(1 for r in rows if r[6]=="FAIL")
    nerr = sum(1 for r in rows if r[6]=="ERROR")
    log(f"V2 BATCH SUMMARY: pass={npass} fail={nfail} err={nerr} total={len(rows)}")

if __name__ == "__main__":
    main()
