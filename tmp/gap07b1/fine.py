#!/usr/bin/env python3
"""GAP07B1 fine bisection: land exactly on 16383/16384/16385."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run import gen_per_n, gen_gap, gen_litrun, encode, decode, parse_stream

OUTDIR = os.path.dirname(os.path.abspath(__file__))
logf = open(os.path.join(OUTDIR, "fine.log"), "w")
def log(s):
    logf.write(s + "\n"); logf.flush(); print(s, flush=True)

def tail_info(src, algo):
    enc, en = encode(src, algo)
    assert en > 0
    blocks, perr = parse_stream(enc)
    assert perr is None, perr
    comp = [b for b in blocks if b["tag"] == 1]
    decb, decret = decode(enc, len(src), algo)
    mok = 1 if (decret == len(src) and decb == src) else 0
    last = comp[-1]
    return dict(en=en, n=len(blocks), last_idx=last["idx"], ds=last["ds"],
                tok=last["tok"], lenc=last["lenc"], lit=last["litc"], mok=mok)

log("# F-TOK1 GAP L9 G1 D16 E05 R 65750..65950 step 10")
for R in range(65750, 65951, 10):
    src = gen_gap(9, 1, 16, R, 33)
    r = tail_info(src, 0xE05)
    log(f"F-TOK1 R={R} n={r['n']} last_ds={r['ds']} tok={r['tok']} len={r['lenc']} mok={r['mok']}")
logf.flush()
log("# F-TOK2 step 1 around 16383 zone (R 65790..65830)")
for R in range(65790, 65831):
    src = gen_gap(9, 1, 16, R, 33)
    r = tail_info(src, 0xE05)
    log(f"F-TOK2 R={R} n={r['n']} last_ds={r['ds']} tok={r['tok']} len={r['lenc']} mok={r['mok']}")
logf.flush()
log("# F-LEN1 GAP L10 G3 D32 E05 R 32800..32960 step 10")
for R in range(32800, 32961, 10):
    src = gen_gap(10, 3, 32, R, 37)
    r = tail_info(src, 0xE05)
    log(f"F-LEN1 R={R} n={r['n']} last_ds={r['ds']} tok={r['tok']} len={r['lenc']} mok={r['mok']}")
logf.flush()
log("# F-LEN2 step1 R 32860..32895")
for R in range(32860, 32896):
    src = gen_gap(10, 3, 32, R, 37)
    r = tail_info(src, 0xE05)
    log(f"F-LEN2 R={R} n={r['n']} last_ds={r['ds']} tok={r['tok']} len={r['lenc']} mok={r['mok']}")
logf.flush()
log("# F-LEN3 LITRUN R4 M12 E05 REPS 80150..80300 step 10")
for REPS in range(80150, 80301, 10):
    src = gen_litrun(4, 12, REPS, 4096, 45)
    r = tail_info(src, 0xE05)
    log(f"F-LEN3 REPS={REPS} n={r['n']} tok={r['tok']} len={r['lenc']} mok={r['mok']}")
logf.flush()
log("# F-LEN4 step1 REPS 80200..80230")
for REPS in range(80200, 80231):
    src = gen_litrun(4, 12, REPS, 4096, 45)
    r = tail_info(src, 0xE05)
    log(f"F-LEN4 REPS={REPS} n={r['n']} tok={r['tok']} len={r['lenc']} mok={r['mok']}")
logf.close()
print("fine done")
