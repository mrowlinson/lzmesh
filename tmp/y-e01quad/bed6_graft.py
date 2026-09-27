#!/usr/bin/env python3
"""y-e01quad bed6: graft oracle-missed d1 sites to visited/early positions.

s13: oracle d1-REP-2 at 16425/16520 missed by port (silent [9885,17881]).
s12: oracle d1-REP-2 at 16408/16524 missed (silent [13548,18835]).
Graft [M-25,M+35) to P_early (take-dense region) and P_sea (silence zone);
check whether port takes at graft site. Distinguishes content-decline
(no take anywhere) from schedule-gap (take early, not in sea).
"""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-e01quad"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes

PORT = W + "/port/port_cli"

def enc(cli, sel, data):
    p = subprocess.run([cli, "enc", sel], input=data,
                       capture_output=True, timeout=300)
    assert p.returncode == 0
    return p.stdout

def mlen(data, m, d):
    L = 0
    n = len(data)
    while m + L < n and data[m + L] == data[m - d + L]:
        L += 1
    return L

def takes_near(encb, lo, hi):
    t, _ = mb_takes(encbytes=encb)
    return [(M, r, l, d, isn) for (M, r, l, d, isn, sl, b) in t
            if lo <= M <= hi]

def get_input(seed, size, pat):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if int(parts[0][1:]) == seed and int(parts[1][1:]) == size \
           and parts[2] == pat:
            return data
    raise KeyError((seed, size, pat))

for (seed, size, sites) in ((13, 65535, (16425, 16520)),
                            (12, 65536, (16408, 16524))):
    data = get_input(seed, size, "alphabet")
    n = len(data)
    print(f"=== s{seed:02d} truemlen: " +
          ", ".join(f"M={m} d1len={mlen(data, m, 1)}" for m in sites))
    pb = enc(PORT, "e01", data)
    # current port takes in early window + sea window
    print("  orig takes [1500,2500]:", takes_near(pb, 1500, 2500))
    print("  orig takes [9500,11000]:", takes_near(pb, 9500, 11000))
    for m in sites[:1]:
        ctx = bytes(data[m - 25:m + 35])
        for P, tag in ((2000, "early"), (10000, "sea")):
            g = bytearray(data)
            g[P:P + 60] = ctx
            gb = enc(PORT, "e01", bytes(g))
            tk = takes_near(gb, P - 100, P + 160)
            hit = [t for t in tk if abs(t[0] - (P + 25)) <= 2]
            print(f"  graft M={m}->P={P}({tag}): takes={tk} "
                  f"HIT={hit if hit else None}")
    sys.stdout.flush()
