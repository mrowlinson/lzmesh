#!/usr/bin/env python3
"""blocks_of.py — show block split for mains at each level."""
import subprocess, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk
import struct

MAINS = ["F_mut_200000.bin","F_text_200000.bin","F_rand_200k.bin","F_mut_100000.bin","F_mut_50000.bin"]
SELS = ["e00","e01","e05","e09"]

def enc(sel, inp, out):
    p = subprocess.run(["./enc", sel, inp, out], capture_output=True, text=True)
    return p.stdout.strip()

for m in MAINS:
    in_n = os.path.getsize(m)
    for sel in SELS:
        out = f"blk_{sel}_{m}.lzmesh"
        log = enc(sel, m, out)
        data = open(out,'rb').read()
        blocks, ok, err = walk(data)
        ds_list = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
        type_list = [b["type"] for b in blocks if b["type"]!="END"]
        elen_list = [b["len"] for b in blocks if b["type"]!="END"]
        print(f"{m} sel=0x{sel} in={in_n} out={len(data)} nblk={len(ds_list)} ds={ds_list} types={type_list} elens={elen_list} walk_ok={int(ok)}")
        # also dump first block header bytes
        if len(data)>=9:
            print(f"  first9={data[:9].hex()} log=[{log}]")
