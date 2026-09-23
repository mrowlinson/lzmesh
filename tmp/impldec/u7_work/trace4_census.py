#!/usr/bin/env python3
"""u7 Task2 TRACE step4: census accepted-51B by (sig,key,b8,N) — validate H4 keying.
H4: sig+b8==02 -> full path; sig+b8==00+N==1+no-t11 -> FAIL(A6); else SKIP."""
import os, sys
from collections import Counter
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u7_work")
from trace_r7r1 import walk_blocks, lane_parse, rd16  # noqa

CR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/"
W = CR + "tmp/impldec/u7_work/"

def full(blob):
    blocks, end = walk_blocks(blob)
    comp = [b for b in blocks if b[0] == "COMP"][0]
    _, pos, ds, bo, fo = comp
    blk = blob[pos:pos+fo+10]
    bs = blk[bo:fo]
    lanes, ib = lane_parse(bs)
    P = [bytes(bs[st:st+ln]) for st, ln in lanes]
    b = P[0]
    tags = [(p[0] & 3) if len(p) > 0 else None for p in P[1:]]
    nact = sum(1 for t in tags if t in (1, 2))
    t11 = any(t == 3 for t in tags)
    sig = (b[4] != 0 and b[4] % 2 == 0) and b[5] == 0 and b[6] != 0 and (b[6] & (b[6]-1)) == 0
    inkey = (b[0] == 0x09 and b[4] == 0x02 and b[6] == 0x00 and b[8] == 0x02
             and b[5] in (0x00, 0x04, 0x08))
    return {"sig": sig, "key": inkey, "b8": b[8], "N": nact, "t11": t11,
            "L0": b.hex(), "ds": ds}

print("### ACC51-352 census (sig,key,b8-class,N,t11) -> count")
c = Counter()
b8sig = Counter()
contradict = []
for fn in sorted(os.listdir(W + "acc51")):
    d = full(open(W + "acc51/" + fn, "rb").read())
    b8c = "02" if d["b8"] == 0x02 else ("00" if d["b8"] == 0x00 else "other")
    c[(d["sig"], d["key"], b8c, d["N"], d["t11"])] += 1
    if d["sig"]:
        b8sig[d["b8"]] += 1
    # H4 contradiction check: sig+b8=02+N!=1/t11 ACCEPTED, or sig+b8=00+N=1+no-t11 ACCEPTED
    if d["sig"] and d["b8"] == 0x02 and (d["N"] != 1 or d["t11"]):
        contradict.append((fn, d))
    if d["sig"] and d["b8"] == 0x00 and d["N"] == 1 and not d["t11"]:
        contradict.append((fn, d))
for k in sorted(c):
    print(f"  sig={k[0]} key={k[1]} b8={k[2]} N={k[3]} t11={k[4]}: {c[k]}")
print("### accepted-sig b8 distribution:", dict(sorted(b8sig.items())))
print(f"### H4 contradictions in ACC51: {len(contradict)}")
for fn, d in contradict[:10]:
    print(f"  *** {fn} {d}")

print("### R7R1-29 census (same key)")
c2 = Counter()
for ln in open(CR + "tmp/fullbattery/round7/dec_triage.log"):
    p = ln.split()
    if len(p) >= 7 and p[1] == "0xe00" and p[2].startswith("n="):
        d = full(open(W + f"r7r1/{p[0]}.bin", "rb").read())
        b8c = "02" if d["b8"] == 0x02 else ("00" if d["b8"] == 0x00 else "other")
        c2[(d["sig"], d["key"], b8c, d["N"], d["t11"])] += 1
for k in sorted(c2):
    print(f"  sig={k[0]} key={k[1]} b8={k[2]} N={k[3]} t11={k[4]}: {c2[k]}")

print("### same-12B-header pair")
for iid in ["s00-n000056-runs-v1", "s10-n000056-random-v1"]:
    for ddir in ["acc51", "r7r1"]:
        p = W + f"{ddir}/{iid}.bin"
        if os.path.exists(p):
            blob = open(p, "rb").read()
            d = full(blob)
            print(f"  {iid} [{ddir}] hdr12={blob[:12].hex()} L0={d['L0']} "
                  f"sig={d['sig']} key={d['key']} b8={d['b8']:02x} N={d['N']} t11={d['t11']}")
