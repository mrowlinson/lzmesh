#!/usr/bin/env python3
"""y-e01quad bed1: div-site opportunity + port take traces (black-box + own-trace)."""
import subprocess, sys, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-e01quad"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes

ORACLE = R + "/tmp/portrepo/oracle_probe"
PORT = W + "/port/port_cli"
QUAD = {(4, 100000, "alphabet"), (7, 65535, "alphabet"),
        (12, 65536, "alphabet"), (13, 65535, "alphabet")}

def enc(cli, sel, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run([cli, "enc", sel], input=data,
                       capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, (cli, p.returncode, p.stderr[:300])
    return p.stdout, p.stderr

def mlen(data, m, d):
    L = 0
    n = len(data)
    while m + L < n and data[m + L] == data[m - d + L]:
        L += 1
    return L

for seed in (4, 7, 12, 13):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if (int(parts[0][1:]), int(parts[1][1:]), parts[2]) not in QUAD:
            continue
        n = len(data)
        ob, _ = enc(ORACLE, "e01", data)
        pb, perr = enc(PORT, "e01", data, {"LZMESH_T4_TRACE": "1"})
        to, _ = mb_takes(encbytes=ob)
        tp, _ = mb_takes(encbytes=pb)
        so = [(t[0], t[1], t[2], t[3], t[4]) for t in to]
        sp = [(t[0], t[1], t[2], t[3], t[4]) for t in tp]
        div = -1
        for i in range(min(len(so), len(sp))):
            if so[i] != sp[i]:
                div = i
                break
        Mo, ro, lo, do, io = so[div]
        Mp, rp, lp, dp, ip = sp[div]
        print(f"=== {iid} div#{div}")
        print(f"  oracle take: M={Mo} run={ro} len={lo} dist={do} isn={io} "
              f"truemlen={mlen(data, Mo, do)}")
        print(f"  port take:   M={Mp} run={rp} len={lp} dist={dp} isn={ip} "
              f"truemlen={mlen(data, Mp, dp)}")
        # oracle-site opportunity under port's take: does port's dist also
        # match at oracle's site? and oracle's dist at port's site?
        print(f"  xcheck: mlen(Mo,dp={dp})={mlen(data, Mo, dp)} "
              f"mlen(Mp,do={do})={mlen(data, Mp, do)}")
        # scan [prevM, Mp] for all d1-rep len>=2 opportunities (dist==do lane)
        prevM = so[div - 1][0]
        opps = []
        m = prevM + 1
        while m < Mp:
            if m - do >= 0 and data[m] == data[m - do] and \
               m + 1 < n and data[m + 1] == data[m - do + 1]:
                opps.append((m, mlen(data, m, do)))
                m += 2
            else:
                m += 1
        print(f"  dist-{do} len>=2 opps in ({prevM},{Mp}): count={len(opps)} "
              f"first8={opps[:8]}")
        # port trace takes near div
        tr = [ln for ln in perr.decode().splitlines()
              if ln.startswith("T4TAKE")]
        print(f"  port trace ntakes={len(tr)}")
        for ln in tr[max(0, div - 2):div + 3]:
            print(f"    {ln}")
        sys.stdout.flush()
