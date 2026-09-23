#!/usr/bin/env python3
"""pack6f Task1: S3.3 lane-split on Q11 18/18 (throwaway, no enc import).
Parses Q11-ANSWERS Appendix A FULL hex ONLY. Carve FULL[9:-11] per erratum.
S3.3: ib=region[-1]>>3, idx_size=max(4,(7*ib+12)>>3), 7 LSB-first fields.
"""
import re, sys

Q11 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q11/Q11-ANSWERS.md"
txt = open(Q11).read()

# Appendix A blocks: ### <vec> ... FULL: <hex>
vecs = []
for m in re.finditer(r"### (\w+).*?out=(\d+).*?\nmodes=.*?m=(\S+)?\s*tc=(\d+)?\s*lc=(\d+)?\s*litc=(\d+)?\s*dc=(\d+)?\s*bo=(\d+)\s*fo=(\d+).*?\nFULL: ([0-9a-f]+)", txt, re.S):
    name = m.group(1)
    out = int(m.group(2))
    tc = m.group(4); lc = m.group(5); litc = m.group(6); dc = m.group(7)
    bo = int(m.group(8)); fo = int(m.group(9))
    full = bytes.fromhex(m.group(10))
    vecs.append(dict(name=name, out=out, bo=bo, fo=fo, full=full,
                     tc=tc and int(tc), lc=lc and int(lc),
                     litc=litc and int(litc), dc=dc and int(dc)))

print(f"parsed {len(vecs)} vectors")
fails = 0
for v in vecs:
    name, out, bo, fo, full = v["name"], v["out"], v["bo"], v["fo"], v["full"]
    if name == "l2":
        # block-RAW: no lane region
        assert len(full) == out, (name, len(full), out)
        print(f"{name}: RAW out={out} len={len(full)} SKIP lanes")
        continue
    assert len(full) == out, (name, len(full), out)
    body = full[9:-11]
    assert len(body) == out - 20, (name, len(body), out)
    assert full[fo:fo+1] is not None
    region = full[bo:fo]
    pre = full[9:bo]
    ib = region[-1] >> 3
    ok_ib = 1 <= ib <= 23
    idx_size = max(4, (7*ib+12) >> 3)
    payload = len(region) - idx_size
    # 7 LSB-first fields from index base
    idx = region[payload:]
    assert len(idx) == idx_size, (name, len(idx), idx_size)
    intval = int.from_bytes(idx, "little")
    L = [(intval >> (f*ib)) & ((1 << ib) - 1) for f in range(7)]
    s = sum(L)
    L7 = payload - s
    L.append(L7)
    # checks
    ok_region = len(region) > idx_size
    ok_starts = all(sum(L[:k]) <= payload for k in range(9))
    ok_l7 = L7 >= 0
    # top-5-bits ib echo
    topib = (intval >> (idx_size*8 - 5)) & 0x1F
    ok_top = (topib == ib)
    status = "OK" if (ok_ib and ok_region and ok_starts and ok_l7 and ok_top) else "FAIL"
    if status == "FAIL":
        fails += 1
    # payload bound on bit margin for lit-HUF vectors: Ctot in [8*payload-56, 8*payload]
    litc = v["litc"]; dc = v["dc"]
    if litc:
        lo = 8*litc - 8*payload  # min margin (k=0)
        hi = lo + 56
        marg = f"margin~[{lo},{hi}]b=[{lo/8:.1f},{hi/8:.1f}]B"
    else:
        marg = "-"
    # lane final bytes
    offs = [0]*9
    for k in range(8):
        offs[k+1] = offs[k] + L[k]
    lanehex = []
    for k in range(8):
        if L[k] > 0:
            fb = region[offs[k]+L[k]-1]
            lanehex.append(f"{k}:{L[k]}B/fb={fb:02x}")
        else:
            lanehex.append(f"{k}:0")
    print(f"{name}: bo={bo} fo={fo} reglen={len(region)} pre={len(pre)} ib={ib} idx={idx_size} payload={payload} L={L} topib={topib} {status} litc={litc} dc={dc} {marg}")
    print(f"  lanes: {' '.join(lanehex)}")
    print(f"  idxhex={idx.hex()} prehead={pre[:16].hex()} pretail={pre[-8:].hex() if pre else '-'}")
    # h6 detail
    if name == "h6":
        print(f"  H6 region hex: {region.hex()}")
        print(f"  H6 pre tail32: {pre[-32:].hex()}")
        print(f"  H6 body tail16: {body[-16:].hex()} dropped=08")

print(f"fails={fails}")
sys.exit(1 if fails else 0)
