#!/usr/bin/env python3
"""d0sweep.py — find minimal D0 across content/levels to assess testability."""
import subprocess, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk
import random

def enc_bytes(sel_hex, data: bytes):
    # write temp input in scratch, encode, read output
    open("sweep_in.bin","wb").write(data)
    sel = sel_hex
    p = subprocess.run(["./enc", sel, "sweep_in.bin", "sweep_out.lzmesh"],
                       capture_output=True, text=True)
    if p.returncode not in (0,3):
        return None, p.stdout
    out = open("sweep_out.lzmesh","rb").read()
    return out, p.stdout

def get_ds(out):
    blocks, ok, err = walk(out)
    if not ok:
        return None, err
    ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
    ty = [b["type"] for b in blocks if b["type"]!="END"]
    return (ds, ty), ""

# sweep content types at N=200k for D0
import gen as G

tests = []
tests.append(("zeros200k", G.gen_zeros(200000)))
tests.append(("runA200k", G.gen_runA(200000)))
tests.append(("rand200k", G.gen_rand(200000, seed=1)))
tests.append(("text200k", G.gen_textlike(200000)))
tests.append(("mut200k", G.gen_mut(200000)))
tests.append(("period200k", G.gen_period(200000)))
# small-token-heavy: alternating pattern to force many tokens?
# try: random 8-byte words repeated with 1-byte gaps
r = random.Random(99)
tb = bytearray()
while len(tb) < 200000:
    # 9-byte match + 1 random literal? forces token per ~10 bytes
    if len(tb) > 100 and r.random() < 0.8:
        d = r.randrange(1, min(len(tb), 500))
        l = 9
        src = len(tb)-d
        for i in range(l):
            if len(tb) >= 200000: break
            tb.append(tb[src+i])
    else:
        tb.append(r.randrange(256))
tests.append(("tokenheavy200k", bytes(tb[:200000])))
# incompressible with occasional matches: mostly random, sparse matches
r2 = random.Random(7)
sb = bytearray(r2.randrange(256) for _ in range(200000))
# plant 9-byte matches every 100 bytes
for off in range(1000, 199000, 100):
    # copy 9 bytes from 500 back
    for i in range(9):
        sb[off+i] = sb[off-500+i]
tests.append(("sparsemu200k", bytes(sb)))

for name, data in tests:
    for sel in ["e00","e01","e05","e09"]:
        out, log = enc_bytes(sel, data)
        if out is None:
            print(f"{name} sel={sel} ENCFAIL {log}")
            continue
        (ds_ty, err) = get_ds(out)
        if ds_ty is None:
            print(f"{name} sel={sel} WALKFAIL {err}")
            continue
        ds, ty = ds_ty
        d0 = ds[0] if ds else -1
        print(f"{name} sel=0x{sel} nblk={len(ds)} D0={d0} ds={ds[:5]} types={ty[:5]} outlen={len(out)}")
