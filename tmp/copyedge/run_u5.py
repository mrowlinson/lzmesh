#!/usr/bin/env python3
# run_u5 — lit_run>0 incl first-byte-path. R x {first,second}. 12 cells vs naive.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
log = open(os.path.join(HERE, "logs", "u5.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

s2, _, _ = dist_encode(2); s8, _, _ = dist_encode(8)
RAW100 = bytes([0x52]) * 100

for R in (1, 2, 3, 10, 258, 3000):
    big = R >= 258
    for pos in ("first", "second"):
        if pos == "first":
            lits = bytes(i & 0xFF for i in range(1, 1 + (1 + R)))
            d, sym = (2, s2) if R < 7 else (8, s8)
            toks = [tok(R, 16, True)]
            if big: toks.append(tok(0, 64, False, 0))
            ds = 1 + R + 16 + (64 if big else 0)
            exp, li, bi, di, r = replay(lits, [t for t, _ in toks],
                                        b"".join(x[1] for x in toks),
                                        [sym], [0], 0, [1, 1, 1, 1])
            assert len(exp) == ds and li == len(lits) and di == 1
            assert bi == sum(len(x[1]) for x in toks)
            stream = block_plain(lits, toks, [sym], ds) + b"\xff"
            total = ds
        else:
            lits = bytes(i & 0xFF for i in range(1, 1 + R))
            d, sym = 8, s8
            toks = [tok(R, 16, True)]
            if big: toks.append(tok(0, 64, False, 0))
            ds = R + 16 + (64 if big else 0)
            exp2, li, bi, di, r = replay(lits, [t for t, _ in toks],
                                         b"".join(x[1] for x in toks),
                                         [sym], [0], 100, [1, 1, 1, 1], prefix=RAW100)
            assert len(exp2) == ds and li == len(lits) and di == 1
            assert bi == sum(len(x[1]) for x in toks)
            exp = RAW100 + exp2
            stream = raw_block(RAW100) + block_plain(lits, toks, [sym], ds) + b"\xff"
            total = 100 + ds
        ret, out = run_dec(stream, total, f"u5_R{R}_{pos}")
        verdict = "ACCEPT-EXACT" if (ret == total and out == exp) else (
            f"MISMATCH ret={ret} total={total} outlen={len(out)}")
        nlb = sum(len(x[1]) for x in toks)
        emit(f"U5 R={R} pos={pos} d={d} nT={len(toks)} lenbytes={nlb} ds={total} "
             f"streamlen={len(stream)} ret={ret} verdict={verdict} "
             f"out_sha={sha(out) if out else '-'} exp_sha={sha(exp)}")
log.close()
