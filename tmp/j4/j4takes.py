#!/usr/bin/env python3
"""J4: dump full takes (with litrun) for candidate cells. oracle vs port."""
import subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/lzmesh-cleanroom/tmp/i4")
from takedec2 import decode_takes
R = "/Users/mrowlinson/Projects/lzmesh-cleanroom"
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
PP = [R + "/tmp/wt-j4/port/port_cli", "enc"]
VDIR = R + "/tmp/byteexact/rescore-i/vectors"

def enc(cli, sel, data):
    p = subprocess.run(cli + [sel], input=data, capture_output=True, timeout=180)
    return p.stdout

cells = sys.argv[1:]
for nm in cells:
    data = open(f"{VDIR}/{nm}-0xe05.bin", "rb").read()
    o = enc(OP, "e05", data)
    p = enc(PP, "e05", data)
    print(f"=== {nm} n={len(data)} oC{len(o)} pC{len(p)} {'SAME' if o==p else 'DIFF'}")
    try:
        ot = decode_takes(o)["takes"]
    except Exception as e:
        print(f"  ODEC-FAIL {e}")
        continue
    try:
        pt = decode_takes(p)["takes"]
    except Exception as e:
        print(f"  PDEC-FAIL {e}")
        continue
    # absolute starts
    def show(takes, tag):
        cpos = 1
        lines = []
        for (run, mlen, d, is_new, slot) in takes:
            if is_new == 2:
                lines.append(f"    TERM run={run} cpos={cpos}")
                break
            start = cpos + run
            t = "N" if is_new == 1 else f"R{slot}"
            lines.append(f"    @{start} lit={run} L={mlen} d={d} {t}")
            cpos = start + mlen
        print(f"  {tag} nt={len(takes)}:")
        for ln in lines[:40]:
            print(ln)
        if len(lines) > 40:
            print(f"    ... +{len(lines)-40} more")
    show(ot, "O")
    show(pt, "P")
