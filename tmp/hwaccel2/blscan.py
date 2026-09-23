#!/usr/bin/env python3
# blscan.py — own BL/ADRP scan over live-dumped host __text (U-HW1).
# Finds external-call sites (BL outside __text) + ADRP refs to auth_got.
# stdlib only.
import re, struct, sys

RE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"
SLIDE = 0x4BBC000
TEXT_SLID = 0x1963037C0
TEXT_END = 0x196368B8C
AUTHGOT = (0x1EDBA35D0, 0x1EDBA3758)

raw = open(RE + "/logs/host-text.bin", "rb").read()
n = len(raw) // 4
print(f"text bytes={len(raw)} words={n} base={TEXT_SLID:#x}")

# function starts (unslid in inspect) -> slid
starts = []
infs = False
for ln in open(RE + "/logs/host-inspect.txt", errors="replace"):
    if "FUNCTION STARTS" in ln:
        infs = True; continue
    if infs:
        m = re.search(r"0x[0-9a-fA-F]+", ln)
        if m: starts.append(int(m.group(0), 16) + SLIDE)
        elif starts: break
        else: continue
starts.sort()
print(f"function starts: {len(starts)}")

def func_of(pc):
    lo, hi = 0, len(starts) - 1
    best = starts[0]
    while lo <= hi:
        mid = (lo + hi) // 2
        if starts[mid] <= pc: best = starts[mid]; lo = mid + 1
        else: hi = mid - 1
    return best

def sext(v, bits):
    return v - (1 << bits) if v & (1 << (bits - 1)) else v

ext = {}   # target -> [caller pcs]
adpage = {}  # adrp-target-page -> [(pc, reg)]
for i in range(n):
    w = struct.unpack_from("<I", raw, i * 4)[0]
    pc = TEXT_SLID + i * 4
    if (w & 0xFC000000) == 0x94000000:  # BL
        tgt = (pc + sext((w & 0x3FFFFFF) << 2, 28)) & 0xFFFFFFFFFFFF
        if not (TEXT_SLID <= tgt < TEXT_END):
            ext.setdefault(tgt, []).append(pc)
    elif (w & 0x9F000000) == 0x90000000:  # ADRP
        rd = w & 0x1F
        imm = ((w >> 5) & 0x3) | ((w >> 29) & 0x3) << 2 | ((w >> 5) & 0xFFFF8)
        # correct decode: immhi:immlo
        immlo = (w >> 29) & 0x3; immhi = (w >> 5) & 0x7FFFF
        off = sext((immhi << 2) | immlo, 21) << 12
        page = (pc & ~0xFFF) + off
        page &= 0xFFFFFFFFFFFF
        if AUTHGOT[0] & ~0xFFF <= page <= (AUTHGOT[1] & ~0xFFF) + 0x1000 or \
           0x1E58C0000 <= page <= 0x1E58C1000 or 0x1EDBA2000 <= page <= 0x1EDBA4000:
            adpage.setdefault(page, []).append((pc, rd))

print(f"\nexternal BL targets: {len(ext)}")
for tgt in sorted(ext):
    callers = ext[tgt]
    fset = sorted(set(func_of(c) for c in callers))
    print(f"  tgt={tgt:#x} ncalls={len(callers)} nfuncs={len(fset)}")
    for c in callers[:8]:
        print(f"    call@{c:#x} (unslid {c-SLIDE:#x}) func={func_of(c):#x}")
    if len(callers) > 8:
        print(f"    ... +{len(callers)-8} more")

print(f"\nADRP refs near auth/data ptr pages: {len(adpage)} pages")
for pg in sorted(adpage):
    refs = adpage[pg]
    fset = sorted(set(func_of(c) for c, _ in refs))
    print(f"  page={pg:#x} nrefs={len(refs)} nfuncs={len(fset)} funcs={[hex(f) for f in fset[:12]]}")
