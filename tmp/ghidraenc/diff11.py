#!/usr/bin/env python3
"""1:1 Ghidra vs r2 vs otool per-func diff. Own derivation, ghidra-enc track."""
import re, sys

def ghidra_addrs(path, func):
    addrs, bytemap, mnem = {}, {}, {}
    cur = None
    for line in open(path):
        if line.startswith("## FUNC "):
            cur = line.split()[2]
        elif line.startswith("I ") and cur == func:
            p = line.split(None, 3)
            a = int(p[1], 16)
            addrs[a] = True
            bytemap[a] = p[2]
            mnem[a] = p[3] if len(p) > 3 else ""
    return addrs, bytemap, mnem

def r2_addrs(path):
    addrs, bytemap, mnem = {}, {}, {}
    for line in open(path):
        m = re.search(r"0x([0-9a-f]+)\s+([0-9a-f]{8})\s+(.*)", line)
        if m:
            a = int(m.group(1), 16)
            addrs[a] = True
            bytemap[a] = m.group(2)
            mnem[a] = m.group(3).split(";")[0].strip()
    return addrs, bytemap, mnem

def otool_addrs(path, func):
    addrs = {}
    cur = None
    for line in open(path):
        if line.startswith("## ORACLE "):
            cur = line.split()[2]
        elif cur == func:
            m = re.match(r"^(0x[0-9a-f]+)\s", line)
            if m:
                addrs[int(m.group(1), 16)] = True
    return addrs

def norm(s):
    s = s.lower().replace(" ", "").replace(",", "").replace("#", "").replace("0x", "")
    return s

def diff_one(gpath, gfunc, rpath, opath):
    ga, gb, gm = ghidra_addrs(gpath, gfunc)
    ra, rb, rm = r2_addrs(rpath)
    oa = otool_addrs(opath, gfunc)
    g_only = sorted(set(ga) - set(ra))
    r_only = sorted(set(ra) - set(ga))
    byte_mm = [a for a in set(ga) & set(ra) if gb[a] != rb[a]]
    mn_mm = [a for a in set(ga) & set(ra) if norm(gm[a]) != norm(rm[a])]
    o_only_g = sorted(set(ga) ^ set(oa))
    print(f"== {gfunc}: ghidra={len(ga)} r2={len(ra)} otool={len(oa)}")
    print(f"   ghidra_only={len(g_only)} r2_only={len(r_only)} byte_mm={len(byte_mm)} mnem_mm={len(mn_mm)} otool_xor={len(o_only_g)}")
    for a in g_only[:10]: print(f"   G-ONLY {a:#x} {gb[a]} {gm[a]}")
    for a in r_only[:10]: print(f"   R-ONLY {a:#x} {rb[a]} {rm[a]}")
    for a in byte_mm[:10]: print(f"   BYTE-MM {a:#x} g={gb[a]} r={rb[a]}")
    for a in mn_mm[:10]: print(f"   MNEM-MM {a:#x} g=[{gm[a]}] r=[{rm[a]}]")
    for a in o_only_g[:10]: print(f"   OTOOL-XOR {a:#x}")
    return len(g_only) + len(r_only) + len(byte_mm) + len(o_only_g)

if __name__ == "__main__":
    OUT = sys.argv[1]
    jobs = [
        (f"{OUT}/13-enclist-270.txt", "_msh_encode_scratch_size", f"{OUT}/18-r2-pdf-270-encscratch.txt", f"{OUT}/17-otool-oracle-270.txt"),
        (f"{OUT}/13-enclist-270.txt", "_msh_encode_buffer", f"{OUT}/18-r2-pdf-270-encbuffer.txt", f"{OUT}/17-otool-oracle-270.txt"),
        (f"{OUT}/13-enclist-270.txt", "_MshEncoderFlush", f"{OUT}/18-r2-pdf-270-encflush.txt", f"{OUT}/17-otool-oracle-270.txt"),
        (f"{OUT}/13-enclist-270.txt", "_MshEncoderAppendStream", f"{OUT}/18-r2-pdf-270-encappend.txt", f"{OUT}/17-otool-oracle-270.txt"),
        (f"{OUT}/13-enclist-265.txt", "_pal_encode_scratch_size", f"{OUT}/18-r2-pdf-265-encscratch.txt", f"{OUT}/17-otool-oracle-265.txt"),
        (f"{OUT}/13-enclist-265.txt", "_pal_encode_buffer", f"{OUT}/18-r2-pdf-265-encbuffer.txt", f"{OUT}/17-otool-oracle-265.txt"),
        (f"{OUT}/13-enclist-265.txt", "_PalEncoderFlush", f"{OUT}/18-r2-pdf-265-encflush.txt", f"{OUT}/17-otool-oracle-265.txt"),
        (f"{OUT}/13-enclist-265.txt", "_PalEncoderAppendStream", f"{OUT}/18-r2-pdf-265-encappend.txt", f"{OUT}/17-otool-oracle-265.txt"),
    ]
    tot = 0
    for j in jobs:
        tot += diff_one(*j)
    print(f"TOTAL_HARD_DIVERGENCES={tot} (mnem_mm informational only)")
