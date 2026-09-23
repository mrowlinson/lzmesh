#!/usr/bin/env python3
# run_u3 — rep-path new_dist=0: rep0 reuse, rep idx 1/2/3, MTF shifts.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cells import *

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
log = open(os.path.join(HERE, "logs", "u3.log"), "w")

def emit(s):
    print(s, flush=True); log.write(s + "\n")

LITS = bytes(range(0x41, 0x49))  # A..H
s8, sb8, sx8 = dist_encode(8); s3, _, _ = dist_encode(3)
s5, _, _ = dist_encode(5); s6, _, _ = dist_encode(6)
assert sb8 == 0 and sx8 == 0

cells = {
    # name: (toks, dsyms)
    "R0": ([tok(7, 16, True), tok(0, 16, False, 0), tok(0, 16, False, 0)], [s8]),
    "R123": ([tok(7, 16, True), tok(0, 16, True), tok(0, 16, False, 1),
              tok(0, 16, False, 2), tok(0, 16, False, 3)], [s8, s3]),
    "RMTF": ([tok(7, 10, True), tok(0, 10, True), tok(0, 10, False, 1),
              tok(0, 10, False, 2)], [s5, s6]),
}
# fix R0/R123/RMTF first-token distance: R123 tok2 uses d=3, tok1 d=8
for name, (toks, dsyms) in cells.items():
    ds = len(LITS) + sum(16 if "10" not in name else 10 for _ in toks)
    if name == "RMTF": ds = len(LITS) + 4 * 10
    else: ds = len(LITS) + len(toks) * 16
    exp, li, bi, di, r = replay(LITS, [t for t, _ in toks], b"".join(x[1] for x in toks),
                                dsyms, [0] * len(dsyms), 0, [1, 1, 1, 1])
    assert len(exp) == ds and li == len(LITS) and di == len(dsyms), (name, len(exp), ds, li, di)
    assert bi == sum(len(x[1]) for x in toks), name
    blk = block_plain(LITS, toks, dsyms, ds)
    stream = blk + b"\xff"
    ret, out = run_dec(stream, ds, f"u3_{name}")
    verdict = "ACCEPT-EXACT" if (ret == ds and out == exp) else (
        f"MISMATCH ret={ret} ds={ds} outlen={len(out)}")
    emit(f"U3 {name} nT={len(toks)} nD={len(dsyms)} ds={ds} streamlen={len(stream)} "
         f"ret={ret} verdict={verdict} out_sha={sha(out) if out else '-'} exp_sha={sha(exp)}")
log.close()
