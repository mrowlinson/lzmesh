#!/usr/bin/env python3
"""capstone linear sweep per func. own file.
usage: cap-sweep.py <macho> <bounds.txt> <textaddr_hex> <textoff_dec> <out.txt>
"""
import sys
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
macho, bounds_p, taddr, toff, out_p = sys.argv[1], sys.argv[2], int(sys.argv[3], 16), int(sys.argv[4]), sys.argv[5]
data = open(macho, 'rb').read()
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = True
funcs = []
for line in open(bounds_p):
    if line.startswith('#') or not line.strip():
        continue
    p = line.split()
    funcs.append((int(p[0], 16), int(p[1]), p[3]))
out = open(out_p, 'w')
tot_ok = tot_inv = tot_b = 0
for (a, s, n) in funcs:
    off = a - taddr + toff
    code = data[off:off + s]
    ok = inv = 0
    inv_addrs = []
    out.write(f"== {n} {a:#x} size={s} fileoff={off} ==\n")
    # step 4 bytes; capstone disasm may skip invalid, so walk manually
    addr = a
    i = 0
    while i < len(code):
        chunk = code[i:i + 4]
        if len(chunk) < 4:
            inv += 1
            inv_addrs.append(hex(addr))
            out.write(f"{addr:#x}: <short-tail>\n")
            break
        insns = list(md.disasm(chunk, addr))
        if insns and insns[0].size == 4:
            ins = insns[0]
            ok += 1
            out.write(f"{ins.address:#x}: {ins.mnemonic} {ins.op_str}\n")
        else:
            inv += 1
            inv_addrs.append(hex(addr))
            out.write(f"{addr:#x}: <invalid:{chunk.hex()}>\n")
        addr += 4
        i += 4
    tot_ok += ok
    tot_inv += inv
    tot_b += s
    print(f"{n} addr={a:#x} size={s} ok={ok} invalid={inv} {inv_addrs[:8]}")
print(f"# CAPSTONE_FUNCS={len(funcs)} OK={tot_ok} INVALID={tot_inv} ATTR={4 * tot_ok}/{tot_b}")
out.close()
