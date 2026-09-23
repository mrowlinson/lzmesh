#!/usr/bin/env python3
"""litrun3 forge — 2-token all-RAW, same design as LITRUN2_A.
flags 0x0000, tokc=2, distc=1, litc=R+1, lenc=5 (long form, R>=258).
T0=0x00, T1=0xEE, dist=0x07 (d8), lits=0x41*(R+1), lb=ff+u32le(R-3).
ds=R+19, bo=fo=R+18, blen=fo+10, slen=blen+1.
usage: python3 forge.py R [outpath]  (prints params; exit 3 on u16 overflow)
"""
import struct, sys

def forge(R):
    ds = R + 19
    litc = R + 1
    lenc = 5
    extra = R - 3
    assert extra >= 255, "long form only: R>=258"
    lb = b'\xff' + struct.pack('<I', extra)
    assert len(lb) == 5
    lit = b'\x41' * litc
    tok = bytes([0x00, 0xEE])
    dist = bytes([0x07])
    bytereg = lit + tok + lb + dist
    bo = fo = 9 + len(bytereg)
    # u16 checks
    overflow = []
    if litc > 0xFFFF: overflow.append(f"litc={litc}>65535")
    if fo > 0xFFFF: overflow.append(f"fo={fo}>65535")
    if bo > 0xFFFF: overflow.append(f"bo={bo}>65535")
    if overflow:
        return None, {"R": R, "ds": ds, "litc": litc, "lenc": lenc, "extra": extra,
                      "bo": bo, "fo": fo, "overflow": overflow}
    hdr = b'\x01' + struct.pack('<IHH', ds, bo, fo)
    ftr = struct.pack('<HHHHH', 0x0000, 2, lenc, litc, 1)
    blk = hdr + bytereg + ftr
    assert len(blk) == fo + 10
    stream = blk + b'\xff'
    blen = fo + 10
    slen = blen + 1
    info = {"R": R, "ds": ds, "litc": litc, "lenc": lenc, "extra": extra,
            "lbhex": lb.hex(), "bo": bo, "fo": fo, "blen": blen, "slen": slen,
            "srclen": len(stream)}
    return stream, info

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: forge.py R [outpath]", file=sys.stderr); sys.exit(2)
    R = int(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) >= 3 else None
    stream, info = forge(R)
    if stream is None:
        print(f"FORGE-FAIL R={R} ds={info['ds']} litc={info['litc']} bo={info['bo']} fo={info['fo']} overflow={'/'.join(info['overflow'])}")
        sys.exit(3)
    if out:
        open(out, "wb").write(stream)
    print(f"FORGED R={R} ds={info['ds']} litc={info['litc']} lenc={info['lenc']} extra={info['extra']} lb={info['lbhex']} bo={info['bo']} fo={info['fo']} blen={info['blen']} slen={info['slen']}")
