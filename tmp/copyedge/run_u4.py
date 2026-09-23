#!/usr/bin/env python3
# run_u4 — HUFFMAN-mode match copies: Apple-encoded streams, 12 cells vs naive(input).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
log = open(os.path.join(HERE, "logs", "u4.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

def p_english(n):
    w = b"the quick brown fox jumps over the lazy dog. "
    return (w * (n // len(w) + 1))[:n]

def p_periodic(n):
    return (b"AB" * (n // 2 + 1))[:n]

def p_alpha4(n, seed=12345):
    x = seed; o = bytearray()
    for _ in range(n):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        o.append(0x41 + ((x >> 16) % 4))
    return bytes(o)

def p_sparse(n):
    o = bytearray(n)
    for i in range(0, n, 97): o[i] = i & 0xFF
    return bytes(o)

PATS = {"eng": p_english, "per": p_periodic, "a4": p_alpha4, "sp": p_sparse}
i = 0
for pname, fn in PATS.items():
    for n in (1000, 10000, 60000):
        sel = 0xE05 if (i % 2 == 0) else 0xE09
        i += 1
        data = fn(n)
        eret, enc = run_enc(data, sel, f"u4_{pname}_{n}_{sel:x}")
        assert eret > 0, (pname, n, sel)
        blks = walk(enc)
        ncomp = sum(1 for k, _, _ in blks if k == "comp")
        huff = sum(1 for k, _, f in blks if k == "comp" and 2 in modes_of(f["flags"]))
        matchy = sum(1 for k, ds, f in blks
                     if k == "comp" and ds > f["lic"])  # output beyond literals => matches
        ret, out = run_dec(enc, n, f"u4d_{pname}_{n}_{sel:x}")
        verdict = "ACCEPT-EXACT" if (ret == n and out == data) else (
            f"MISMATCH ret={ret} n={n}")
        emit(f"U4 pat={pname} n={n} sel=0x{sel:x} enclen={len(enc)} blocks={len(blks)} "
             f"comp={ncomp} huff={huff} matchy={matchy} ret={ret} verdict={verdict} "
             f"out_sha={sha(out) if out else '-'} exp_sha={sha(data)}")
log.close()
