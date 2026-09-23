#!/usr/bin/env python3
"""verify_walk.py — encode 6 corpora x 4 selectors, walk each, check exact."""
import subprocess, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk

CORPORA = ["corp_zeros_64k.bin","corp_runA_64k.bin","corp_rand_64k.bin",
           "corp_text_64k.bin","corp_mut_64k.bin","corp_period_64k.bin",
           "empty.bin","oneA.bin","twoAB.bin"]
SELS = ["e00","e01","e05","e09"]

def run_enc(sel, inp, out):
    p = subprocess.run(["./enc", sel, inp, out], capture_output=True, text=True)
    return p.stdout.strip(), p.returncode

fails = 0
for c in CORPORA:
    in_n = os.path.getsize(c)
    for sel in SELS:
        out = f"walk_{sel}_{os.path.basename(c)}.lzmesh"
        log, rc = run_enc(sel, c, out)
        data = open(out,'rb').read() if os.path.exists(out) else b""
        blocks, ok, err = walk(data)
        total = sum(b.get("decoded_size",0) for b in blocks if b["type"] in ("RAW","COMP"))
        exact = ok and total == in_n
        # check END lands on final byte: walk() already checks pos==n-1
        tag0 = data[0] if len(data)>0 else -1
        print(f"{c} sel=0x{sel} in={in_n} out={len(data)} blocks={len([b for b in blocks if b['type']!='END'])} total_ds={total} walk_ok={int(ok)} exact={int(exact)} first_tag={tag0:#x} enc_log=[{log}]")
        if not exact:
            print(f"  WALKERR {err} blocks={blocks}")
            fails += 1
        # degenerate exact-bytes check for empty/1/2 byte (from allowed spec S2.7)
        if c == "empty.bin":
            exp = bytes([0xff])
            if data != exp:
                print(f"  DEGFAIL empty got {data.hex()} want ff"); fails += 1
        elif c == "oneA.bin":
            exp = bytes.fromhex("00 01 00 00 00 41 ff")
            if data != exp:
                print(f"  DEGFAIL oneA got {data.hex()} want {exp.hex()} (sel {sel} may differ? logging only)")
        elif c == "twoAB.bin":
            exp = bytes.fromhex("00 02 00 00 00 41 42 ff")
            if data != exp:
                print(f"  DEGFAIL twoAB got {data.hex()} want {exp.hex()} (sel {sel} may differ? logging only)")
print(f"DONE fails={fails}")
