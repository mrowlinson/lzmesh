#!/usr/bin/env python3
"""QC — s313-maxlen re-probe: exact confirm x4 algs + len-chain boundary + ds analogs.
Oracle-only. Writes res_qc.txt."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

ND = [0]
def dec(blob, alg, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, alg, ds)
    return st, ret, out

S313 = bytes.fromhex("01" "00000001" "1000" "1000" "41" "07" "ffffffffffff" "09000100050001000000" "ff")
# fix: len must be exactly 5B (extra ff + u32) -> rebuild programmatically
S313 = (b"\x01" + struct.pack("<I", 16777216) + struct.pack("<HH", 16, 16) + b"\x41\x07"
       + b"\xff" + struct.pack("<I", 0xFFFFFFFF)
       + struct.pack("<HHHHH", 0x0009, 1, 5, 1, 0) + b"\xff")
assert len(S313) == 27, len(S313)
DS = 16777216
out = [f"s313 len={len(S313)} hex={S313.hex()}"]
for alg in [0xe00, 0xe01, 0xe05, 0xe09]:
    st, ret, o = dec(S313, alg, DS)
    extra = f" outlen={len(o)} sha-ok" if st == "ok" else ""
    import hashlib
    if st == "ok":
        extra = f" outlen={len(o)} sha={hashlib.sha256(o).hexdigest()[:16]} head={o[:8].hex()}"
    out.append(f"exact alg={alg:#x}: {st} ret={ret}{extra}")
# u32 boundary (alg e05)
for u in [0xFFFFFFFE, 0xFFFFFFFD, 0xFFFFFF00, 0x80000000, 0x7FFFFFFF, 0x00000010, 0x00000000]:
    m = bytearray(S313); struct.pack_into("<I", m, 12, u)
    st, ret, o = dec(bytes(m), 0xe05, DS)
    out.append(f"u32=0x{u:08x}: {st} ret={ret}" + (f" outlen={len(o)}" if st == "ok" else ""))
# extra boundary
for x in [0xFE, 0x01, 0x00]:
    m = bytearray(S313); m[11] = x
    st, ret, o = dec(bytes(m), 0xe05, DS)
    out.append(f"extra=0x{x:02x}: {st} ret={ret}" + (f" outlen={len(o)}" if st == "ok" else ""))
# tok variants
for t in [0x06, 0x0F]:
    m = bytearray(S313); m[10] = t
    st, ret, o = dec(bytes(m), 0xe05, DS)
    out.append(f"tok=0x{t:02x}: {st} ret={ret}" + (f" outlen={len(o)}" if st == "ok" else ""))
# small-ds analogs
for ds2, u, tag in [(64, 0xFFFFFFFF, "wrap"), (64, 0x00000010, "small"), (DS, 0x00000010, "bigds-small")]:
    m = bytearray(S313); struct.pack_into("<I", m, 1, ds2); struct.pack_into("<I", m, 12, u)
    st, ret, o = dec(bytes(m), 0xe05, ds2)
    extra = ""
    if st == "ok":
        import hashlib
        extra = f" outlen={len(o)} sha={hashlib.sha256(o).hexdigest()[:16]}"
    out.append(f"ds={ds2} u32=0x{u:08x} ({tag}): {st} ret={ret}{extra}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qc.txt', 'w').write(txt + '\n')
print(txt)
