#!/usr/bin/env python3
# failattr.py — attribute capstone-fail words to owner functions, show otool reading.
import subprocess, struct, sys, re
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN

DYLIB = sys.argv[1]

def otool_text_info(path):
    out = subprocess.run(["otool", "-l", path], capture_output=True, text=True).stdout
    m = re.search(r"sectname __text\s+segname __TEXT\s+addr (0x[0-9a-f]+)\s+size (0x[0-9a-f]+)\s+offset (\d+)", out)
    return int(m.group(1), 16), int(m.group(2), 16), int(m.group(3))

def nm_code_syms(path):
    out = subprocess.run(["nm", "-an", path], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T"):
            syms.append((int(p[0], 16), p[2]))
    syms.sort()
    return syms

taddr, tsize, toff = otool_text_info(DYLIB)
raw = open(DYLIB, "rb").read()
text = raw[toff:toff + tsize]
nwords = tsize // 4
syms = nm_code_syms(DYLIB)

def owner(a):
    best = None
    for s, n in syms:
        if s <= a:
            best = (s, n)
        else:
            break
    return best

md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = False
fails = []
for i in range(nwords):
    if not list(md.disasm(text[i*4:i*4+4], taddr + i*4, count=1)):
        fails.append(taddr + i*4)

from collections import Counter
oc = Counter()
for a in fails:
    o = owner(a)
    oc[(o[1], o[0])] += 1
print(f"fails={len(fails)} in {len(oc)} owner functions")
for (n, s), c in oc.most_common(30):
    print(f"  {c:4d} {n} @{s:#x}")

# sample words per top owner + otool cross-check lines
shown = set()
for (n, s), c in oc.most_common(12):
    addrs = [a for a in fails if owner(a) == (s, n)][:6]
    print(f"-- {n}:")
    for a in addrs:
        w = struct.unpack_from("<I", text, a - taddr)[0]
        print(f"   {a:#x} word={w:#010x}")
