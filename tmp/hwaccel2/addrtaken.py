#!/usr/bin/env python3
# addrtaken.py — decode all ADRP(+ADD) in dumped host __text, find refs to addrs of interest.
import re, struct
RE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"
SLIDE = 0x4BBC000
BASE = 0x1963037C0
raw = open(RE + "/logs/host-text.bin", "rb").read()
W = [struct.unpack_from("<I", raw, i * 4)[0] for i in range(len(raw) // 4)]

starts = []
infs = False
for ln in open(RE + "/logs/host-inspect.txt", errors="replace"):
    if "FUNCTION STARTS" in ln: infs = True; continue
    if infs:
        m = re.search(r"0x[0-9a-fA-F]+", ln)
        if m: starts.append(int(m.group(0), 16) + SLIDE)
        elif starts: break
starts.sort()

def func_of(pc):
    best = starts[0]
    lo, hi = 0, len(starts) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if starts[mid] <= pc: best = starts[mid]; lo = mid + 1
        else: hi = mid - 1
    return best

def sext(v, b): return v - (1 << b) if v & (1 << (b - 1)) else v

INTEREST = {
    0x1963398BC: "_get_default_nthreads",
    0x1963DFCFB: "hw.physicalcpu",
    0x19630DBE0: "msh_decode_buffer",
    0x19630EB40: "msh_encode_buffer",
}
hits = {k: [] for k in INTEREST}
nadrp = 0
for i, w in enumerate(W):
    if (w & 0x9F000000) != 0x90000000: continue
    nadrp += 1
    pc = BASE + i * 4
    rd = w & 0x1F
    imm = sext((((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 0x3), 21)
    page = (pc & ~0xFFF) + (imm << 12)
    page &= 0xFFFFFFFFFFFF
    # look at next 1-2 insns for ADD x,rd,#off
    for j in (i + 1, i + 2):
        if j >= len(W): break
        w2 = W[j]
        if (w2 & 0xFFC00000) == 0x91000000 and (w2 & 0x1F) == rd and ((w2 >> 5) & 0x1F) == rd:
            off = ((w2 >> 10) & 0xFFF) << (12 if (w2 >> 22) & 3 else 0)
            tgt = page + off
            for k in INTEREST:
                if tgt == k:
                    hits[k].append((pc, func_of(pc)))
            break
        # stop at branch-ish? keep simple: only immediate ADD
        break
print(f"adrp total={nadrp}")
for k, nm in INTEREST.items():
    print(f"refs to {nm} ({k:#x}): {len(hits[k])}")
    for pc, f in hits[k]:
        print(f"  user@{pc:#x} (unslid {pc-SLIDE:#x}) func={f:#x} (unslid {f-SLIDE:#x})")
