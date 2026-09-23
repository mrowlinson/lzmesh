#!/usr/bin/env python3
"""QE — E2b-R1/R2 terminator validity: modes {00,40,80,c0} x trailing-len walks
on F5-n39 (e01) + LR (e05) oracle bases. Oracle-only. Writes res_qe.txt."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

ND = [0]
def dec(blob, alg, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, alg, ds)
    return st, ret, out

F5 = bytes.fromhex("012700000015001500414242424343434307c0160400000200020008000000ff")
LR = bytes.fromhex("01210000001300130058595a414243c747470040000300040006000000ff")
out = []
# sanity
for nm, b, alg, ds in [("F5", F5, 0xe01, 39), ("LR", LR, 0xe05, 33)]:
    st, ret, o = dec(b, alg, ds)
    out.append(f"{nm} base: {st} ret={ret} out={o.hex() if st=='ok' else ''}")
    d, bo, fo = struct.unpack_from("<IHH", b, 1)
    modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", b, fo)
    out.append(f"  ds={d} bo={bo} fo={fo} modes={modes:#x} tc={tc} lc={lc} litc={litc} dc={dc} pre={b[9:fo].hex()}")
oF5 = dec(F5, 0xe01, 39)[2]
oLR = dec(LR, 0xe05, 33)[2]

def legs(nm, b, alg, ds, fo, base_out):
    # modes-swap legs
    for mv in [0x0000, 0x0040, 0x0080, 0x00c0]:
        m = bytearray(b); struct.pack_into("<H", m, fo, mv)
        st, ret, o = dec(bytes(m), alg, ds)
        extra = ""
        if st == "ok":
            extra = (" SAME" if o == base_out else f" DIFF out={o.hex()}")
        out.append(f"{nm} modes=0x{mv:04x}: {st} ret={ret}{extra}")

legs("F5", F5, 0xe01, 39, 21, oF5)
legs("LR", LR, 0xe05, 33, 19, oLR)

# trailing-len walks: F5 tok/len @17,18,19,20 (07 c0 16 04); LR @15,16,17,18 (c7 47 47 04)
def walk(nm, b, alg, ds, fo, base_out, offvals, modeset):
    for off, vals in offvals:
        for v in vals:
            for mv in modeset:
                m = bytearray(b); m[off] = v; struct.pack_into("<H", m, fo, mv)
                st, ret, o = dec(bytes(m), alg, ds)
                if st == "ok":
                    out.append(f"{nm} off{off}=0x{v:02x} modes=0x{mv:04x}: ok ret={ret} {'SAME' if o==base_out else 'DIFF '+o.hex()}")
                else:
                    out.append(f"{nm} off{off}=0x{v:02x} modes=0x{mv:04x}: refused")

walk("F5", F5, 0xe01, 39, 21, oF5,
     [(18, [0x00, 0x01, 0x40, 0x7f, 0x80, 0xff]), (19, [0x00, 0x01, 0x02, 0x15, 0x17]),
      (20, [0x00, 0x01, 0x03, 0x05])], [0x0000, 0x0040, 0x0080])
walk("LR", LR, 0xe05, 33, 19, oLR,
     [(15, [0xc0, 0xcf, 0x47]), (17, [0x00, 0x01, 0x46, 0x48]), (18, [0x00, 0x01, 0x03, 0x05])],
     [0x0040, 0x0080])

# oracle-encode sweep: (32,3,R) R=1..4 e01 — what does oracle EMIT for trailing-short?
for R in [1, 2, 3, 4]:
    data = bytes([0x23]) * 32 + bytes([0x41, 0x42, 0x43]) + bytes([0x44]) * R
    e = encode(data, 0xe01)
    if e[0] == 1:
        d, bo, fo = struct.unpack_from("<IHH", e, 1)
        modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", e, fo)
        out.append(f"emit R={R} n={len(data)}: COMP len={len(e)} ds={d} bo={bo} fo={fo} modes={modes:#x} tc={tc} lc={lc} litc={litc} dc={dc} hex={e.hex()}")
    else:
        out.append(f"emit R={R} n={len(data)}: RAW len={len(e)}")
out.append(f"TOTAL oracle decodes: {ND[0]} (encodes: 4, not counted)")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qe.txt', 'w').write(txt + '\n')
print(txt)
