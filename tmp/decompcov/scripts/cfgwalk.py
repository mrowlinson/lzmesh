#!/usr/bin/env python3
# cfgwalk.py — recursive callee enumeration from codec entries. capstone BL + nm owners.
import subprocess, struct, re, sys, json
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov"
H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel"
H2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"

MODE = sys.argv[1]  # 270sim | 265sim | 2651dev | host

def otool_text(path):
    out = subprocess.run(["otool", "-l", path], capture_output=True, text=True).stdout
    m = re.search(r"sectname __text\s+segname __TEXT\s+addr (0x[0-9a-f]+)\s+size (0x[0-9a-f]+)\s+offset (\d+)", out)
    return int(m.group(1), 16), int(m.group(2), 16), int(m.group(3))

def nm_code(path):
    out = subprocess.run(["nm", "-an", path], capture_output=True, text=True).stdout.splitlines()
    s = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T"):
            s.append((int(p[0], 16), p[2]))
    s.sort()
    return s

# stub name maps (measured)
STUB270 = {0x25d377e54: "_memcpy", 0x25d377d70: "___stack_chk_fail", 0x25d377d7c: "_bzero",
           0x25d377e6c: "_memset", 0x25d377e60: "_memmove"}
STUB265 = {0x5b0d4: "_memcpy", 0x5affc: "___stack_chk_fail", 0x5b008: "_bzero",
           0x5b0ec: "_memset", 0x5b0e0: "_memmove"}
STUBDEV = {0x2a2d903e0: "_memcpy", 0x2a2d90400: "_memset", 0x2a2d903f0: "_memmove",
           0x2a9ae6a40: "___stack_chk_fail(direct)", 0x2a9ae6a50: "_bzero(direct)"}
STUBHOST = {0x19cca8180: "_platform_memmove(memcpy-class)", 0x19cca8040: "__stack_chk_fail",
            0x19cca8090: "__bzero", 0x19cca9f90: "_platform_memset",
            0x19cca9f80: "_platform_memmove(memmove)"}

if MODE == "host":
    base, off, size = 0x1963037c0, 0, 0x653cc
    raw = open(H2 + "/logs/host-text.bin", "rb").read()
    starts = []
    infs = False
    for ln in open(H2 + "/logs/host-inspect.txt", errors="replace"):
        if "FUNCTION STARTS" in ln:
            infs = True
            continue
        if infs:
            m = re.search(r"0x[0-9a-fA-F]+", ln)
            if m:
                starts.append(int(m.group(0), 16) + 0x4BBC000)
            elif starts:
                break
    starts.sort()
    # names for known codec + huffman funcs (unslid->slid)
    KNOWN = {0x191751BD8: "msh_decode_scratch_size", 0x191751BE0: "msh_decode_buffer",
             0x191752A28: "MshDecoderFetchStream", 0x191752B0C: "msh_encode_scratch_size",
             0x191752B40: "msh_encode_buffer", 0x191754A9C: "MshEncoderFlush",
             0x191755440: "MshEncoderAppendStream", 0x191755500: "HuffmanBufferEncodeIO",
             0x191755A50: "HuffmanCreateTreeWithCounts", 0x191756098: "HuffmanBufferEncodeWithLenghts",
             0x191756BF4: "HuffmanBufferDecodeIO", 0x191756E00: "HuffmanBufferDecodeWithLengths",
             0x19174F48C: "readHuffmanTable"}
    KNOWN = {k + 0x4BBC000: v for k, v in KNOWN.items()}
    ranges = []
    for i, s in enumerate(starts):
        e = starts[i+1] if i + 1 < len(starts) else base + size
        ranges.append((s, e, KNOWN.get(s, f"sub_{s:#x}")))
    entries = ["msh_decode_buffer", "msh_encode_buffer"]
    stubmap = STUBHOST
else:
    FILES = {"270sim": (H + "/libcomp-270-sim.dylib", STUB270, ["msh_", "Msh"]),
             "265sim": (H + "/libcomp-265-sim.dylib", STUB265, ["pal_", "Pal"]),
             "2651dev": (H + "/libcomp-2651-device.dylib", STUBDEV, ["pal_", "Pal"])}
    path, stubmap, needles = FILES[MODE]
    base, size, off = otool_text(path)
    raw = open(path, "rb").read()
    syms = nm_code(path)
    ranges = []
    for i, (a, n) in enumerate(syms):
        if not (base <= a < base + size):
            continue
        e = syms[i+1][0] if i + 1 < len(syms) and syms[i+1][0] <= base + size else base + size
        ranges.append((a, e, n))
    entries = [n for s, e, n in ranges if n.endswith("decode_buffer") or n.endswith("encode_buffer")]
    entries = [n for n in entries if any(nd in n for nd in needles)]

text = raw[off:off + size]
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = False

def owner_of(a):
    for s, e, n in ranges:
        if s <= a < e:
            return (s, e, n)
    return None

# precompute BL map per range: list of (callsite, target)
blmap = {}
for s, e, n in ranges:
    calls = []
    seg = text[s-base:e-base]
    for ins in md.disasm(seg, s):
        if ins.mnemonic == "bl":
            w = struct.unpack_from("<I", text, ins.address - base)[0]
            imm = w & 0x3FFFFFF
            if imm & 0x2000000:
                imm -= 0x4000000
            tgt = (ins.address + imm * 4) & 0xFFFFFFFFFFFF
            calls.append((ins.address, tgt))
    blmap[n] = calls

def canon(tgt):
    o = owner_of(tgt)
    if o:
        return ("internal", o[2])
    if tgt in stubmap:
        return ("external", stubmap[tgt])
    return ("external-unknown", f"{tgt:#x}")

for entry in entries:
    print(f"=== walk from {entry} ===")
    seen = set()
    order = []
    stack = [entry]
    while stack:
        f = stack.pop()
        if f in seen:
            continue
        seen.add(f)
        order.append(f)
        for site, tgt in blmap.get(f, []):
            kind, name = canon(tgt)
            if kind == "internal" and name not in seen:
                stack.append(name)
    print(f"reachable internal funcs: {len(order)}")
    for f in order:
        calls = blmap.get(f, [])
        ext = {}
        internal = {}
        for site, tgt in calls:
            kind, name = canon(tgt)
            if kind == "internal":
                internal[name] = internal.get(name, 0) + 1
            else:
                ext[name] = ext.get(name, 0) + 1
        o = [r for r in ranges if r[2] == f]
        sz = (o[0][1] - o[0][0]) if o else 0
        print(f"  {f} size={sz} BL#={len(calls)} int={internal} ext={ext}")
    print()
