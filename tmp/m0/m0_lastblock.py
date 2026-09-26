#!/usr/bin/env python3
"""M0 lastblock: len3-far by true-blk0end + last/nonlast + E feature rows."""
import sys, glob
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
import struct
C3 = 0x3779B100
def h3(b3):
    w = b3[0] | (b3[1] << 8) | (b3[2] << 16)
    return ((w * C3) & 0xFFFFFFFF) >> 20
def blk0end(blob):
    b = split(blob)[0]
    if b[0] == 0x00: return struct.unpack_from('<I', b, 1)[0]
    return struct.unpack_from('<IHH', b, 1)[0]
print("== len3-far in TRUE blk0, last vs nonlast (port takes)")
for vf in sorted(glob.glob(f"{VDIR}/*-0xe09.bin")):
    iid = vf.split("/")[-1].replace("-0xe09.bin", "")
    d = open(vf, "rb").read()
    p = penc(d)
    be = blk0end(p)
    last = (be == len(d))
    Tp = all_takes(p, iid+"p")
    hits = [(m, m+run-dd, dd, ml) for (m, run, ml, dd, nw) in Tp if m < be and ml == 3 and dd > 400]
    if hits:
        print(f"{iid} blk0end={be} last={last} nhits={len(hits)} {hits[:4]}")
print("== E: 9K+5D feature rows")
CELLS9 = ["s03-n16384-alphabet","s04-n100000-alphabet","s07-n4095-alphabet","s07-n65535-alphabet",
          "s08-n1025-alphabet","s09-n16384-alphabet","s11-n4097-alphabet","s12-n65536-alphabet","s13-n65535-alphabet",
          "s03-n262144-alphabet","s06-n65536-alphabet","s16-n9999-alphabet","s09-n65536-sparse","s11-n257-sparse"]
import json
q6 = {}
for l in open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hint-m2t/q6_ties.jsonl"):
    r = json.loads(l)
    q6.setdefault(r["cell"], []).append(r["m"]+0)  # m = take m
Q7NEW = {("s08-n1025-alphabet-0xe09.bin",329),("s07-n4095-alphabet-0xe09.bin",1980),
         ("s07-n4095-alphabet-0xe09.bin",1918),("s07-n4095-alphabet-0xe09.bin",842),
         ("s07-n4095-alphabet-0xe09.bin",3396),("s07-n4095-alphabet-0xe09.bin",3208)}
for iid in CELLS9:
    vf = f"{VDIR}/{iid}-0xe09.bin"
    d = open(vf, "rb").read()
    o = oenc(d); p = penc(d)
    if o == p:
        print(f"{iid} IDENT-at-tip"); continue
    To = all_takes(o, iid+"o"); Tp = all_takes(p, iid+"p")
    di = next((i for i,(a,b) in enumerate(zip(To,Tp)) if a!=b), None)
    if di is None:
        print(f"{iid} BYTES-DIV TAKES-SAME"); continue
    m, run, ml, dd, nw = To[di]
    Q = m+run; src = Q-dd
    # covering take of src (oracle)
    cov = [(j,t) for j,t in enumerate(To[:di]) if t[0] <= src < t[0]+t[1]+t[2]]
    if cov:
        j,(cm,crun,cml,cdd,cnw) = cov[-1]
        role = "MSTART" if src==cm+crun else ("LIT" if src<cm+crun else "INT")
        off = src-(cm+crun) if src>=cm+crun else src-cm
        covs = f"{role}-off{off} t{j}(m{cm} r{crun} l{cml} d{cdd} n{cnw})"
    else:
        covs = "UNCOVERED(pre-takes?)"
    # slot priors
    sl = h3(d[Q:Q+3]) if Q+3 <= len(d) else -1
    from bisect import bisect_left
    idx = {}
    for bpos in range(Q):
        if bpos+3 > len(d): break
        if h3(d[bpos:bpos+3]) == sl:
            idx.setdefault(sl, []).append(bpos)
    priors = idx.get(sl, [])
    keymatch = [bpos for bpos in priors if d[bpos:bpos+3]==d[Q:Q+3]]
    younger = [bpos for bpos in keymatch if bpos>src]
    exts = {bpos: lcp(d,bpos,Q) for bpos in younger[:4]}
    bn = iid+"-0xe09.bin"
    print(f"{iid} tdi#{di} Q={Q} src={src} len={ml} d={dd} new={nw} slot={sl} cov:{covs}")
    print(f"   priors={len(priors)} keymatch={len(keymatch)} younger={younger[:4]} exts={exts} Q7={((bn in [q[0] for q in Q7NEW]) and True)} Q6cell={bn in q6}")
