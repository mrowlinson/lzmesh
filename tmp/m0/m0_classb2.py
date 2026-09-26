#!/usr/bin/env python3
"""M0 classB2: s05 prefixes + transplant + len3-far census + blk byte-divs."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
C3 = 0x3779B100
def h3(b3):
    w = b3[0] | (b3[1] << 8) | (b3[2] << 16)
    return ((w * C3) & 0xFFFFFFFF) >> 20

d5 = open(f"{VDIR}/s05-n65537-alphabet-0xe09.bin", "rb").read()
print(f"s05 d170={d5[170:178].hex()} d1197={d5[1196:1204].hex()} lcp(170,1197)={lcp(d5,170,1197)}")
print("== s05 prefixes (t0 both sides)")
for n in [2000, 5000, 10000, 16377, 16385, 30000]:
    d2 = d5[:n]
    o2 = oenc(d2); p2 = penc(d2)
    To = all_takes(o2); Tp = all_takes(p2)
    print(f"n={n} {'IDENT' if o2==p2 else 'DIV'} ot0={To[0] if To else None} pt0={Tp[0] if Tp else None}")
# transplant: copy d[170:178] to P=30000 (warm blk1)
d2 = bytearray(d5); d2[30000:30008] = d5[170:178]; d2 = bytes(d2)
o2 = oenc(d2); p2 = penc(d2)
for tag, b in (("O", o2), ("P", p2)):
    T = all_takes(b)
    cov = [t for t in T if t[0] <= 30000 < t[0]+t[1]+t[2]]
    print(f"transplant P=30000 {tag}: {cov}")
# len3-far census: port takes len==3 and d>400 in e09 (coverage-limited)
import glob
print("== len3-far census (port takes len3 d>400, blk0 only)")
for vf in sorted(glob.glob(f"{VDIR}/*-0xe09.bin")):
    iid = vf.split("/")[-1].replace("-0xe09.bin", "")
    d = open(vf, "rb").read()
    p = penc(d)
    Tp = all_takes(p, iid+"p")
    # blk0 takes only: cpos < first DECERR... approximate: takes with m < 16385
    hits = [(m, m+run-dd, dd) for (m, run, ml, dd, nw) in Tp if m < 16385 and ml == 3 and dd > 400]
    if hits:
        print(f"{iid} nt={len(Tp)} hits={hits[:8]}")
# blk byte-divs s00/s14/s09last
for iid, blkidx in [("s00-n4096-alphabet", 0), ("s14-n32768-alphabet", 1), ("s09-n262144-alphabet", 5)]:
    d = open(f"{VDIR}/{iid}-0xe09.bin", "rb").read()
    bo = split(oenc(d)); bp = split(penc(d))
    a, b = bo[blkidx], bp[blkidx]
    n = min(len(a), len(b))
    fd = next((i for i in range(n) if a[i] != b[i]), n if len(a) != len(b) else -1)
    print(f"{iid} blk{blkidx}: alen={len(a)} blen={len(b)} fdiv={fd} abytes={a[fd:fd+8].hex() if fd>=0 else '-'} pbytes={b[fd:fd+8].hex() if fd>=0 else '-'}")
