#!/usr/bin/env python3
# run_u2 — large-d copies L=64 + 16M-window copy. suffix-lane bitstream blocks.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
log = open(os.path.join(HERE, "logs", "u2.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

LITS = b"\x41"
for D in (4096, 65536, 1048576, 8388608, 16777216):
    sym, sb, sfx = dist_encode(D)
    t1 = tok(0, D, False, rep=0)      # grow 1+d via rep0 d=1
    t2 = tok(0, 64, True)             # probe match d, L=64
    ds = 1 + D + 64
    exp, li, bi, di, r = replay(LITS, [t1[0], t2[0]], t1[1] + t2[1],
                                [sym], [sfx], 0, [1, 1, 1, 1])
    assert len(exp) == ds and li == 1 and di == 1 and bi == len(t1[1] + t2[1])
    blk, lane = block_sfx(LITS, [t1, t2], [sym], [(sb, sfx)], ds)
    stream = blk + b"\xff"
    ret, out = run_dec(stream, ds, f"u2_D{D}")
    verdict = "ACCEPT-EXACT" if (ret == ds and out == exp) else (
        f"MISMATCH ret={ret} ds={ds} outlen={len(out)}")
    emit(f"U2 d={D} sb={sb} sfx={sfx} sym=0x{sym:02x} ds={ds} streamlen={len(stream)} "
         f"lanes={lane['lanes']} ib={lane['ib']} ret={ret} verdict={verdict} "
         f"out_sha={sha(out) if out else '-'} exp_sha={sha(exp)}")
log.close()
