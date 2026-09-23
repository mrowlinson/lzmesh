#!/usr/bin/env python3
"""GAP07B1 fail-side part2: 5B-len overshoot hunt + tok16385 census + decoder forge check."""
import os, sys, json, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run import gen_gap, gen_litrun, gen_per_n, encode, decode, parse_stream

OUTDIR = os.path.dirname(os.path.abspath(__file__))
logf = open(os.path.join(OUTDIR, "failside2.log"), "w")
def log(s):
    logf.write(s + "\n"); logf.flush(); print(s, flush=True)

def tail(src, algo):
    enc, en = encode(src, algo)
    blocks, perr = parse_stream(enc)
    comp = [b for b in blocks if b["tag"] == 1]
    decb, decret = decode(enc, len(src), algo)
    mok = 1 if (decret == len(src) and decb == src) else 0
    return enc, en, comp, perr, decret, mok

# 5B carrier: GAP L300 G1 D16 (match 5B? verify lenbytes/tok ~5)
log("# 5B survey: GAP L300 G1 D16 R 3000 E05")
src = gen_gap(300, 1, 16, 3000, 51)
enc, en, comp, perr, decret, mok = tail(src, 0xE05)
for b in comp:
    lbpt = b["lenc"]/max(b["tok"],1)
    log(f"  blk{b['idx']} ds={b['ds']} tok={b['tok']} len={b['lenc']} lit={b['litc']} lbpt={lbpt:.2f} mok={mok}")
logf.flush()

# Sweep R to push len tail toward cap with 5B steps
log("# 5B sweep R 3000..7000 step 500")
for R in range(3000, 7001, 500):
    src = gen_gap(300, 1, 16, R, 51)
    enc, en, comp, perr, decret, mok = tail(src, 0xE05)
    maxt = max(b["tok"] for b in comp); maxl = max(b["lenc"] for b in comp)
    last = comp[-1]
    log(f"5B R={R} n={len(comp)} maxt={maxt} maxl={maxl} last_tok={last['tok']} last_len={last['lenc']} mok={mok}")
logf.flush()

# Fine around len-cap for 5B (expect cap at tok~3276 if 5B/tok)
log("# 5B fine R 3200..3600 step 50")
for R in range(3200, 3601, 50):
    src = gen_gap(300, 1, 16, R, 51)
    enc, en, comp, perr, decret, mok = tail(src, 0xE05)
    last = comp[-1]
    log(f"5Bf R={R} n={len(comp)} last_tok={last['tok']} last_len={last['lenc']} mok={mok}")
logf.flush()

# tok16385 census: sweep other tail boundaries for tok overshoot + MOK
log("# TOK-CENSUS: GAP L12 G1 D8 E05 R around splits")
# find split points: coarse
for R in range(109000, 110001, 100):
    src = gen_gap(12, 1, 8, R, 36)
    enc, en, comp, perr, decret, mok = tail(src, 0xE05)
    last = comp[-1]
    flag = " <--OVER" if last["tok"] > 16384 else ""
    log(f"TC R={R} n={len(comp)} tok={last['tok']} len={last['lenc']} mok={mok}{flag}")
logf.flush()
log("done2")
