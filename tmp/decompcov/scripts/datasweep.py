#!/usr/bin/env python3
# datasweep.py — codec table sizes + code xrefs (ADRP/LDR-literal) per file dylib.
import subprocess, struct, re, sys
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov"
H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel"

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout

def otool_secs(path):
    out = sh(["otool", "-l", path])
    secs = {}
    for m in re.finditer(r"sectname (__\w+)\s+segname (__\w+)\s+addr (0x[0-9a-f]+)\s+size (0x[0-9a-f]+)\s+offset (\d+)", out):
        secs[(m.group(2), m.group(1))] = (int(m.group(3), 16), int(m.group(4), 16), int(m.group(5)))
    return secs

def nm_all(path):
    out = sh(["nm", "-an", path]).splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3:
            try:
                syms.append((int(p[0], 16), p[1], p[2]))
            except ValueError:
                pass
    syms.sort()
    return syms

for tag, fname, needles in [("270sim", "libcomp-270-sim.dylib", ["Msh", "msh_"]),
                            ("265sim", "libcomp-265-sim.dylib", ["Pal", "pal_"]),
                            ("2651dev", "libcomp-2651-device.dylib", ["Pal", "pal_"])]:
    path = H + "/" + fname
    secs = otool_secs(path)
    syms = nm_all(path)
    taddr, tsize, toff = secs[("__TEXT", "__text")]
    raw = open(path, "rb").read()
    # codec code ranges
    code = [(a, n) for a, t, n in syms if t in ("t", "T") and taddr <= a < taddr + tsize]
    cranges = []
    for i, (a, n) in enumerate(code):
        if any(nd in n for nd in needles):
            e = code[i+1][0] if i + 1 < len(code) else taddr + tsize
            cranges.append((a, e, n))
    cspan = (min(s for s, e, n in cranges), max(e for s, e, n in cranges))
    # data syms with sizes (next-sym distance; clamp to section end)
    data = [(a, t, n) for a, t, n in syms if t in ("s", "S", "d", "D", "b", "B")]
    print(f"===== {tag} =====")
    ctabs = [(a, t, n) for a, t, n in data if any(nd in n for nd in needles)]
    # section end lookup
    def seclimit(a):
        for (seg, sn), (sa, ss, so) in secs.items():
            if sa <= a < sa + ss:
                return sa + ss, f"{seg}.{sn}", sa, so
        return None, "?", 0, 0
    for a, t, n in ctabs:
        # next data/code sym after a
        nxt = min([x for x, _, _ in syms if x > a] or [a])
        lim, sec, sa, so = seclimit(a)
        size = min(nxt - a, (lim - a) if lim else nxt - a)
        # hexdump first 64 bytes
        foff = so + (a - sa)
        blob = raw[foff:foff + min(size, 64)]
        print(f"  {n}\n    addr={a:#x} size~{size} sec={sec} hex={blob.hex(' ')}")
    # xrefs: ADRP in codec -> pages; LDR literal -> exact
    md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    text = raw[toff:toff + tsize]
    pages = {}
    for s, e, n in cranges:
        seg = text[s-taddr:e-taddr]
        for ins in md.disasm(seg, s):
            if ins.mnemonic == "adrp":
                w = struct.unpack_from("<I", text, ins.address - taddr)[0]
                immlo = (w >> 29) & 0x3
                immhi = (w >> 5) & 0x7FFFF
                off = (((immhi << 2) | immlo) - (1 << 21) if (immhi >> 18) & 1 else ((immhi << 2) | immlo)) << 12
                pg = ((ins.address & ~0xFFF) + off) & 0xFFFFFFFFFFFF
                pages.setdefault(pg, []).append((ins.address, n))
            elif ins.mnemonic == "ldr" and ins.op_str.startswith("0x"):
                pass
    # which pages hold codec tables?
    print(f"  ADRP pages referenced from codec: {len(pages)}")
    for pg in sorted(pages):
        refs = pages[pg]
        # what lives at pg?
        owners = [nm for x, tt, nm in syms if pg <= x < pg + 0x1000][:4]
        intab = any(any(nd in o for nd in needles) for o in owners)
        flag = " <-- CODEC TABLE PAGE" if intab else ""
        print(f"    page={pg:#x} nrefs={len(refs)}{flag} e.g.{refs[0][0]:#x} in {refs[0][1]} owners={owners[:3]}")
    # LDR-literal exact targets in codec
    print("  LDR-literal (PC-rel) exact targets from codec:")
    for s, e, n in cranges:
        seg = text[s-taddr:e-taddr]
        for ins in md.disasm(seg, s):
            if ins.mnemonic == "ldr" and "[" not in ins.op_str and "#" in ins.op_str:
                print(f"    {ins.address:#x} {n} :: ldr {ins.op_str}")
    print()
