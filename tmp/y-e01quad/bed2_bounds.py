#!/usr/bin/env python3
"""y-e01quad bed2: boundary-filler convention at every block end + head bytes."""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-e01quad"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/hint-um1")
from battery import corpus_for_seed
from u_mb import mb_takes, split

ORACLE = R + "/tmp/portrepo/oracle_probe"
PORT = W + "/port/port_cli"
CELLS = {(3, 16384, "alphabet"), (4, 100000, "alphabet"), (7, 65535, "alphabet"),
         (12, 65536, "alphabet"), (13, 65535, "alphabet")}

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

for seed in (3, 4, 7, 12, 13):
    for iid, data in corpus_for_seed(seed, "full"):
        parts = iid.split("-")
        if len(parts) != 3 or "p" in parts[1]:
            continue
        if (int(parts[0][1:]), int(parts[1][1:]), parts[2]) not in CELLS:
            continue
        n = len(data)
        ob = enc(ORACLE, "e01", data)
        pb = enc(PORT, "e01", data)
        print(f"=== {iid} olen={len(ob)} plen={len(pb)} "
              f"ident={ob == pb}")
        print(f"  ohead={ob[:16].hex()} phead={pb[:16].hex()}")
        for tag, b in (("o", ob), ("p", pb)):
            blks = split(b)
            takes, _ = mb_takes(encbytes=b)
            # cumulative cuts
            cuts, acc = [], 0
            for typ, off, ln, ds in blks:
                if typ == "END":
                    break
                acc += ds
                if typ == "COMP":
                    cuts.append(acc)
            print(f"  {tag} cuts={cuts}")
            # takes at/near each cut
            for c in cuts:
                near = [(M, r, l, d, isn, sl, blk)
                        for (M, r, l, d, isn, sl, blk) in takes
                        if abs(M - c) <= 2 or
                        (M < c <= M + l)]
                row = []
                for (M, r, l, d, isn, sl, blk) in near:
                    row.append(f"M={M}(d{M-c}) r={r} l={l} d={d} "
                               f"isn={isn} sl={sl} b={blk} "
                               f"true={mlen(data, M, d) if M < n else '-'}")
                print(f"    cut@{c}: {row}")
        sys.stdout.flush()
