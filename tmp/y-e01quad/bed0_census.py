#!/usr/bin/env python3
"""y-e01quad bed0: census of 4 e01 quad cells (black-box)."""
import subprocess, sys, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-e01quad"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes, split

ORACLE = R + "/tmp/portrepo/oracle_probe"
PORT = W + "/port/port_cli"

QUAD = {(4, 100000, "alphabet"), (7, 65535, "alphabet"),
        (12, 65536, "alphabet"), (13, 65535, "alphabet")}

def enc(cli, sel, data):
    p = subprocess.run([cli, "enc", sel], input=data,
                       capture_output=True, timeout=300)
    assert p.returncode == 0, (cli, p.returncode, p.stderr[:200])
    return p.stdout

def firstdiv(a, b):
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            return i
    return n if len(a) != len(b) else -1

def takes5(t):
    # (M, run, mlen, dist, isn, slot, blk) -> short
    return (t[0], t[1], t[2], t[3], t[4])

for seed in (4, 7, 12, 13):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if (int(parts[0][1:]), int(parts[1][1:]), parts[2]) not in QUAD:
            continue
        ob = enc(ORACLE, "e01", data)
        pb = enc(PORT, "e01", data)
        oh = hashlib.sha256(ob).hexdigest()[:16]
        ph = hashlib.sha256(pb).hexdigest()[:16]
        fd = firstdiv(ob, pb)
        bo = [(t, ds) for t, _, _, ds in split(ob)]
        bp = [(t, ds) for t, _, _, ds in split(pb)]
        to, _ = mb_takes(encbytes=ob)
        tp, _ = mb_takes(encbytes=pb)
        so = [takes5(t) for t in to]
        sp = [takes5(t) for t in tp]
        div = -1
        for i in range(min(len(so), len(sp))):
            if so[i] != sp[i]:
                div = i
                break
        if div == -1 and len(so) != len(sp):
            div = min(len(so), len(sp))
        print(f"{iid} n={len(data)} olen={len(ob)} plen={len(pb)} "
              f"gap={len(ob)-len(pb)} osha={oh} psha={ph} firstdiv={fd}")
        print(f"  blks o={bo}")
        print(f"  blks p={bp}")
        print(f"  takes o={len(so)} p={len(sp)} dividx={div}")
        if div >= 0:
            for i in range(max(0, div-2), min(len(so), len(sp), div+3)):
                mark = ">>>" if so[i] != sp[i] else "   "
                print(f"  {mark} {i}: o={so[i]} p={sp[i]}")
            if len(so) != len(sp):
                print(f"  tail: o[{len(so)-2:}:]={so[-2:]} p[{len(sp)-2:}:]={sp[-2:]}")
        sys.stdout.flush()
