#!/usr/bin/env python3
# run_u4b — 4 supplementary HUFFMAN-mode cells (per*3 + sp1k were REPEAT/RAW).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
log = open(os.path.join(HERE, "logs", "u4b.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

def p_alpha4(n, seed):
    x = seed; o = bytearray()
    for _ in range(n):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        o.append(0x41 + ((x >> 16) % 4))
    return bytes(o)

def p_engnoise(n):
    w = b"the quick brown fox jumps over the lazy dog. "
    o = bytearray((w * (n // len(w) + 1))[:n])
    x = 999
    for i in range(0, n, 53):
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        o[i] = 0x41 + ((x >> 16) % 26)
    return bytes(o)

def p_mix(n):
    a = p_alpha4(n // 2, 77)
    w = b"lorem ipsum dolor sit amet consectetur adipiscing elit sed do. "
    b = (w * (n // len(w) + 1))[:n - n // 2]
    return a + b

for pname, data, sel in (("a4b", p_alpha4(2000, 5), 0xE09),
                         ("a4c", p_alpha4(40000, 6), 0xE05),
                         ("egn", p_engnoise(10000), 0xE05),
                         ("mix", p_mix(20000), 0xE09)):
    n = len(data)
    eret, enc = run_enc(data, sel, f"u4b_{pname}_{sel:x}")
    assert eret > 0, pname
    blks = walk(enc)
    ncomp = sum(1 for k, _, _ in blks if k == "comp")
    huff = sum(1 for k, _, f in blks if k == "comp" and 2 in modes_of(f["flags"]))
    matchy = sum(1 for k, ds, f in blks if k == "comp" and ds > f["lic"])
    ret, out = run_dec(enc, n, f"u4bd_{pname}_{sel:x}")
    verdict = "ACCEPT-EXACT" if (ret == n and out == data) else f"MISMATCH ret={ret}"
    emit(f"U4b pat={pname} n={n} sel=0x{sel:x} enclen={len(enc)} blocks={len(blks)} "
         f"comp={ncomp} huff={huff} matchy={matchy} ret={ret} verdict={verdict} "
         f"out_sha={sha(out) if out else '-'} exp_sha={sha(data)}")
log.close()
