#!/usr/bin/env python3
"""blscan2.py — own BL-target census on raw dump. usage:
blscan2.py <dump> <base> <ranges a-b,...> <starts.txt> <syms name=addr,...> <out>
dumps every BL with target + owner classification."""
import struct, sys
f, base, rngs, startsf, syms, out = sys.argv[1], int(sys.argv[2], 0), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
b = open(f, 'rb').read()
starts = sorted(int(x.strip(), 0) for x in open(startsf) if x.strip().startswith('0x'))
sym = {}
for kv in syms.split(','):
    n, a = kv.split('='); sym[int(a, 0)] = n
ranges = []
for r in rngs.split(','):
    a, e = r.split('-'); ranges.append((int(a, 0), int(e, 0)))
def owner(va):
    lo = None
    for s in starts:
        if s <= va: lo = s
        else: break
    nm = sym.get(lo, '')
    return f"{lo:#x}{(' '+nm) if nm else ''}"
lines = []
for a, e in ranges:
    for va in range(a, e, 4):
        w = struct.unpack_from('<I', b, va - base)[0]
        if (w >> 26) == 0b100101:  # BL
            imm = w & 0x3FFFFFF
            if imm & 0x2000000: imm -= 0x4000000
            tgt = va + imm * 4  # A64 BL: rel to insn addr (empirical: lldb stub disasm)
            internal = ranges[0][0] <= tgt < ranges[-1][1] or any(x[0] <= tgt < x[1] for x in ranges)
            # internal = inside __text file range instead:
            lines.append(f"BL {va:#x} -> {tgt:#x} owner={owner(va)} tgtowner={owner(tgt)}")
txt = "\n".join(lines)
open(out, 'w').write(txt + f"\nn={len(lines)}\n")
print(f"n={len(lines)}")
print(txt[:3000])
