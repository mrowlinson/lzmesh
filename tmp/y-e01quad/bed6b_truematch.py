#!/usr/bin/env python3
"""y-e01quad bed6b: true content matches at s12/s13 missed-take sites."""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes

ORACLE = R + "/tmp/portrepo/oracle_probe"

def enc(cli, sel, data):
    p = subprocess.run([cli, "enc", sel], input=data,
                       capture_output=True, timeout=300)
    assert p.returncode == 0
    return p.stdout

def best_match(data, m, maxd=60000):
    """Best (len,dist) at m for dist 1..maxd (cap len 64)."""
    n = len(data)
    best = (0, 0)
    # exact-match via direct scan, dist-major early exit
    for d in range(1, min(m, maxd) + 1):
        if data[m] != data[m - d]:
            continue
        L = 1
        while L < 64 and m + L < n and data[m + L] == data[m - d + L]:
            L += 1
        if L > best[0]:
            best = (L, d)
            if L == 64:
                break
    return best

def get_input(seed, size, pat):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if int(parts[0][1:]) == seed and int(parts[1][1:]) == size \
           and parts[2] == pat:
            return data
    raise KeyError((seed, size, pat))

for (seed, size) in ((12, 65536), (13, 65535)):
    data = get_input(seed, size, "alphabet")
    ob = enc(ORACLE, "e01", data)
    to, _ = mb_takes(encbytes=ob)
    # oracle blk1 takes with M<19000 (missed region)
    t1 = [(M, r, l, d, isn, sl) for (M, r, l, d, isn, sl, b) in to
          if 16300 < M < 19000]
    print(f"=== s{seed:02d} missed-region oracle takes:")
    for (M, r, l, d, isn, sl) in t1[:8]:
        bl, bd = best_match(data, M)
        print(f"  M={M} r={r} l={l} d={d} isn={isn} sl={sl} "
              f"best=(len{bl},d{bd})")
    sys.stdout.flush()
