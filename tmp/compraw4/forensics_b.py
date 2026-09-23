#!/usr/bin/env python3
"""forensics: decode toks/lens for B03 vs A-baseline. terse."""
import struct

def parse(path):
    b = open(path, "rb").read()
    tag = b[0]
    if tag != 0x01:
        return f"{path}: tag={tag:#x} RAW len={len(b)}"
    ds = struct.unpack_from("<I", b, 1)[0]
    bo = struct.unpack_from("<H", b, 5)[0]
    fo = struct.unpack_from("<H", b, 7)[0]
    flags = struct.unpack_from("<H", b, fo)[0]
    t = struct.unpack_from("<H", b, fo+2)[0]
    l = struct.unpack_from("<H", b, fo+4)[0]
    L = struct.unpack_from("<H", b, fo+6)[0]
    d = struct.unpack_from("<H", b, fo+8)[0]
    byr = b[9:bo]
    lits = byr[:L]
    toks = byr[L:L+t]
    lens = byr[L+t:L+t+l]
    out = [f"{path}: enc={len(b)} fo={fo} bo={bo} flags={flags:#x} t={t} l={l} L={L} d={d}"]
    out.append(f"  toks={toks.hex(' ')} lens={lens.hex(' ')}")
    # decode lens cursor for t=2 c7 c0 case
    if toks.hex() == "c7c0" and len(lens) == 11 and lens[0] == 0xFF and lens[6] == 0xFF:
        lit0_extra = struct.unpack_from("<I", lens, 1)[0]
        l0 = 3 + lit0_extra
        mcode0 = 7 + lens[5]
        m0 = mcode0 + 2
        lit1_extra = struct.unpack_from("<I", lens, 7)[0]
        lit1 = 3 + lit1_extra
        out.append(f"  l0={l0} m0={m0} lit1={lit1} sum1+l0+lit1={1+l0+lit1} L={L} {'OK' if 1+l0+lit1==L else 'MISMATCH'}")
        # left: need pos; infer from filename
        out.append(f"  lit0_extra={lit0_extra} lit1_extra={lit1_extra} mcode0={mcode0}")
        # first_diff: find where lits diverge from sea? report lits tail/head
        out.append(f"  lits_head={lits[:16].hex(' ')} lits_tail={lits[-16:].hex(' ')}")
    return "\n".join(out)

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw4/logs"
for stem in ["A03_P2000_S49_0xe05", "A12_P2000_S80_0xe05", "B03_P3000_S47_0xe05"]:
    print(parse(f"{ROOT}/{stem}.lz"))
    print()
