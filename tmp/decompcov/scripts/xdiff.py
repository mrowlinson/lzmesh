#!/usr/bin/env python3
# xdiff.py — normalized disasm diff of codec ranges across staged builds.
import subprocess, struct, re, difflib
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov"
H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel"
H2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"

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

CANON = {"_pal_decode_buffer": "decode", "_msh_decode_buffer": "decode",
         "_pal_encode_buffer": "encode", "_msh_encode_buffer": "encode",
         "_PalDecoderFetchStream": "fetch", "_MshDecoderFetchStream": "fetch",
         "_pal_encode_scratch_size": "encscratch", "_msh_encode_scratch_size": "encscratch",
         "_pal_decode_scratch_size": "decscratch", "_msh_decode_scratch_size": "decscratch",
         "_PalEncoderFlush": "flush", "_MshEncoderFlush": "flush",
         "_PalEncoderAppendStream": "append", "_MshEncoderAppendStream": "append"}

def norm(opstr):
    # normalize addresses/immediates, keep registers + structure
    s = re.sub(r"0x[0-9a-fA-F]+", "#A", opstr)
    s = re.sub(r"#-?\d+", "#N", s)
    s = re.sub(r"\b\d+\b", "#N", s)
    return s

def seq_file(path, needles):
    base, size, off = otool_text(path)
    raw = open(path, "rb").read()
    text = raw[off:off + size]
    syms = nm_code(path)
    md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
    out = {}
    for i, (a, n) in enumerate(syms):
        if not (base <= a < base + size):
            continue
        if not any(nd in n for nd in needles):
            continue
        e = syms[i+1][0] if i + 1 < len(syms) and syms[i+1][0] <= base + size else base + size
        lines = []
        for ins in md.disasm(text[a-base:e-base], a):
            lines.append(f"{ins.mnemonic} {norm(ins.op_str)}")
        out[CANON[n]] = lines
    return out

def seq_host():
    base, size = 0x1963037c0, 0x653cc
    text = open(H2 + "/logs/host-text.bin", "rb").read()
    S = 0x4BBC000
    spans = {"decscratch": (0x191751BD8, 0x191751BE0), "decode": (0x191751BE0, 0x191752A28),
             "fetch": (0x191752A28, 0x191752B0C), "encscratch": (0x191752B0C, 0x191752B40),
             "encode": (0x191752B40, 0x191754A9C), "flush": (0x191754A9C, 0x191755440),
             "append": (0x191755440, 0x191755500)}
    md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
    out = {}
    for k, (s, e) in spans.items():
        s, e = s + S, e + S
        lines = []
        for ins in md.disasm(text[s-base:e-base], s):
            lines.append(f"{ins.mnemonic} {norm(ins.op_str)}")
        out[k] = lines
    return out

A = seq_file(H + "/libcomp-265-sim.dylib", ["pal_", "Pal"])
B = seq_file(H + "/libcomp-270-sim.dylib", ["msh_", "Msh"])
C = seq_file(H + "/libcomp-2651-device.dylib", ["pal_", "Pal"])
Hh = seq_host()

for fname in ["decscratch", "decode", "fetch", "encscratch", "encode", "flush", "append"]:
    print(f"===== {fname}: sizes 265={len(A[fname])} 270={len(B[fname])} dev={len(C[fname])} host={len(Hh[fname])} =====")
    for t1, t2, n1, n2 in [(A, B, "265", "270"), (A, C, "265", "dev"), (B, Hh, "270", "host")]:
        sm = difflib.SequenceMatcher(None, t1[fname], t2[fname], autojunk=False)
        print(f"  {n1}vs{n2}: ratio={sm.ratio():.4f}")
        if sm.ratio() < 1.0:
            # summarize opcodes added/removed
            from collections import Counter
            c1, c2 = Counter(x.split()[0] for x in t1[fname]), Counter(x.split()[0] for x in t2[fname])
            keys = sorted(set(c1) | set(c2))
            delta = " ".join(f"{k}:{c1.get(k,0)}->{c2.get(k,0)}" for k in keys if c1.get(k, 0) != c2.get(k, 0))
            print(f"    mnemonic-delta: {delta[:400]}")
print("done")
