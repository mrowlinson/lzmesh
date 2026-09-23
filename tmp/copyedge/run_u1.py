#!/usr/bin/env python3
# run_u1 — L-sweep fixed d=8, new_dist path. verdict + bytes + sha per cell.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
log = open(os.path.join(HERE, "logs", "u1.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

LITS = bytes(range(0x41, 0x49))  # A..H
D = 8
sym, sb, sfx = dist_encode(D)
assert (sb, sfx) == (0, 0), (sb, sfx)

for L in (4, 8, 16, 64, 128, 256):
    nT = 6 if L == 4 else (2 if L == 8 else 1)
    toks = []
    toks.append(tok(7, L, True))  # first: lit_run 7 (consume B..H)
    for _ in range(nT - 1):
        toks.append(tok(0, L, True))
    dsyms = [sym] * nT
    ds = len(LITS) + nT * L
    # naive replay self-check
    exp, li, bi, di, r = replay(LITS, [t for t, _ in toks],
                                b"".join(x[1] for x in toks), dsyms, [0] * nT, 0, [1, 1, 1, 1])
    assert len(exp) == ds and li == len(LITS) and di == nT
    assert bi == sum(len(x[1]) for x in toks)
    blk = block_plain(LITS, toks, dsyms, ds)
    stream = blk + b"\xff"
    ret, out = run_dec(stream, ds, f"u1_L{L}")
    verdict = "ACCEPT-EXACT" if (ret == ds and out == exp) else (
        f"MISMATCH ret={ret} ds={ds} outlen={len(out)}")
    emit(f"U1 d=8 L={L} nT={nT} ds={ds} streamlen={len(stream)} "
         f"ret={ret} verdict={verdict} out_sha={sha(out) if out else '-'} exp_sha={sha(exp)}")
log.close()
