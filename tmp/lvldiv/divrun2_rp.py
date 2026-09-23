#!/usr/bin/env python3
"""divrun2_rp.py — R2 post-hoc RP cells (search hits, NOT predicted). Appends to runs2.log with RP- prefix.
"""
import os
import subprocess
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv")
from divrun2 import fnv_hex, rnd_full, copy_from, HARNESS, CELLS_DIR, ENC_DIR, DEC_DIR, RUNS, LEVELS, LEVEL_NAMES

def gen_rp(base, chunk, nch, dpair, seed):
    total = base + chunk * nch
    buf = bytearray(total)
    buf[0:base] = rnd_full(base, seed)
    pos = base
    for i in range(nch):
        d = dpair[i % len(dpair)]
        copy_from(buf, pos, d, chunk)
        pos += chunk
    return bytes(buf)

RP_CELLS = [
    ("RP-ALT-1", lambda: gen_rp(128, 16, 8, (64, 128), 1)),   # in 256, E01 dc4 vs E05 dc2
    ("RP-ALT-2", lambda: gen_rp(128, 16, 8, (16, 64), 1)),   # in 256, tc8v4 dc8v2
    ("RP-ALT-3", lambda: gen_rp(128, 16, 4, (64, 128), 1)),   # in 192, minimal shrink test
    ("RP-ALT-4", lambda: gen_rp(128, 16, 2, (64, 128), 1)),   # in 160, single-reuse minimal
]

def run_one(cid, lv, ib):
    ip = os.path.join(CELLS_DIR, f"{cid}.bin")
    ep = os.path.join(ENC_DIR, f"{cid}.{LEVEL_NAMES[lv]}.enc")
    dp = os.path.join(DEC_DIR, f"{cid}.{LEVEL_NAMES[lv]}.dec")
    if not os.path.exists(ip):
        open(ip, 'wb').write(ib)
    p = subprocess.run([HARNESS, "enc", f"{lv:x}", ip, ep, dp], capture_output=True, text=True)
    parts = dict(kv.split('=') for kv in p.stdout.strip().split())
    e, d, m = int(parts['enc']), int(parts['dec']), int(parts['mok'])
    f_in = fnv_hex(ib)
    f_e = fnv_hex(open(ep, 'rb').read()) if e > 0 else "0"*16
    try:
        db = open(dp, 'rb').read()
        f_d = fnv_hex(db) if len(db) else ("0"*16 if len(ib) else fnv_hex(b''))
    except FileNotFoundError:
        f_d = "0"*16
    return e, d, m, f_in, f_e, f_d

with open(RUNS, 'a') as log:
    for cid, gen in RP_CELLS:
        ib = gen()
        for lv in LEVELS:
            e, d, m, fi, fe, fd = run_one(cid, lv, ib)
            log.write(f"{cid} {LEVEL_NAMES[lv]} {len(ib)} {e} {d} {m} {fi} {fe} {fd}\n")
            print(f"{cid} {LEVEL_NAMES[lv]} in={len(ib)} enc={e} dec={d} mok={m} {fe[:8]}", flush=True)
print("appended RP")
