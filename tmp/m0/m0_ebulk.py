#!/usr/bin/env python3
"""M0 e09bulk: s03/s16/s10 takes + s10 IDENT + CLASS B blocks."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
d3 = open(f"{VDIR}/s03-n262144-alphabet-0xe09.bin", "rb").read()
o3 = oenc(d3); p3 = penc(d3)
print(f"s03-n262144: {'IDENT' if o3==p3 else 'DIV'} olen={len(o3)} plen={len(p3)}")
print("O head:"); show(all_takes(o3, "s03o"), hi=60)
print(f"d14={d3[14:22].hex()} d16={d3[16:24].hex()} d18={d3[18:26].hex()}")
dS = open(f"{VDIR}/s16-n9999-alphabet-0xe09.bin", "rb").read()
oS = oenc(dS)
print("s16 O @1230-1270:"); show(all_takes(oS, "s16o"), lo=1230, hi=1270)
print(f"s16 d1245={dS[1245:1253].hex()} d1247={dS[1247:1255].hex()}")
d10 = open(f"{VDIR}/s10-n100000-alphabet-0xe09.bin", "rb").read()
o10 = oenc(d10); p10 = penc(d10)
print(f"s10-n100000: {'IDENT' if o10==p10 else 'DIV'} olen={len(o10)} plen={len(p10)}")
print("s10 O head:"); show(all_takes(o10, "s10o"), hi=40)
print("== CLASS B blocks")
for iid in ["s00-n4096-alphabet", "s14-n32768-alphabet", "s09-n262144-alphabet", "s05-n65537-alphabet", "s15-n262144-alphabet"]:
    d = open(f"{VDIR}/{iid}-0xe09.bin", "rb").read()
    o = oenc(d); p = penc(d)
    bo = split(o); bp = split(p)
    oends = []; acc = 0
    for b in bo:
        if b[0] == 0xFF: oends.append(("END", acc)); break
        if b[0] == 0x00:
            import struct as S
            ds = S.unpack_from('<I', b, 1)[0]; acc += ds; oends.append((f"STORE{ds}", acc)); continue
        import struct as S
        ds, b2, fo = S.unpack_from('<IHH', b, 1)
        oends.append((f"B(ds={ds},len={len(b)})", acc)); acc += ds
    pends = []; acc = 0
    for b in bp:
        if b[0] == 0xFF: pends.append(("END", acc)); break
        if b[0] == 0x00:
            import struct as S
            ds = S.unpack_from('<I', b, 1)[0]; acc += ds; pends.append((f"STORE{ds}", acc)); continue
        import struct as S
        ds, b2, fo = S.unpack_from('<IHH', b, 1)
        pends.append((f"B(ds={ds},len={len(b)})", acc)); acc += ds
    print(f"{iid}: {'IDENT' if o==p else 'DIV'} ol={len(o)} pl={len(p)}")
    print(f"  O: {oends}")
    print(f"  P: {pends}")
