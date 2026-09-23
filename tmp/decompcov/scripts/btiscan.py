#!/usr/bin/env python3
# btiscan.py — BTI + hint-range word scan over all staged texts.
import subprocess, struct, re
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

BTI = {0xd503241f: "bti-c", 0xd503245f: "bti-j", 0xd503249f: "bti-jc"}
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)

def scan(path, base, off, size, syms, codec_needles, tag, cspan=None):
    raw = open(path, "rb").read()
    text = raw[off:off + size]
    n = size // 4
    def owner(a):
        if syms:
            best = ("?", 0)
            for s, nm in syms:
                if s <= a:
                    best = (nm, s)
                else:
                    break
            return f"{best[0]}+{a-best[1]:#x}"
        return "?"
    def incodec(a):
        if cspan:
            return cspan[0] <= a < cspan[1]
        return False
    bti, hints = [], []
    for i in range(n):
        w = struct.unpack_from("<I", text, i * 4)[0]
        if w in BTI:
            bti.append((base + i * 4, w))
        elif (w & 0xFFFFF000) == 0xd5032000:
            ins = list(md.disasm(text[i*4:i*4+4], base + i * 4, count=1))
            mn = ins[0].mnemonic + " " + ins[0].op_str if ins else "FAIL"
            # skip already-categorized: pacibsp/hint#27, wfe/wfi/sev/sevl/yield, esb/pssbb/csdb
            if mn.split()[0] in ("pacibsp", "wfe", "wfi", "sev", "sevl", "yield", "esb", "pssbb", "csdb", "sev"):
                continue
            hints.append((base + i * 4, w, mn))
    print(f"== {tag}: BTI={len(bti)} other-hints={len(hints)}")
    for a, w in bti:
        print(f"  {a:#x} {BTI[w]} {owner(a)} codec={incodec(a)}")
    for a, w, mn in hints[:30]:
        print(f"  {a:#x} {w:#010x} {mn} {owner(a)} codec={incodec(a)}")

b, s, o = otool_text(H + "/libcomp-270-sim.dylib")
scan(H + "/libcomp-270-sim.dylib", b, o, s, nm_code(H + "/libcomp-270-sim.dylib"), None, "270sim", (0x25d29ffa4, 0x25d2a37a0))
b, s, o = otool_text(H + "/libcomp-265-sim.dylib")
scan(H + "/libcomp-265-sim.dylib", b, o, s, nm_code(H + "/libcomp-265-sim.dylib"), None, "265sim", (0x1ac48, 0x1e384))
b, s, o = otool_text(H + "/libcomp-2651-device.dylib")
scan(H + "/libcomp-2651-device.dylib", b, o, s, nm_code(H + "/libcomp-2651-device.dylib"), None, "2651dev", (0x2a2d59054, 0x2a2d5c75c))
scan(H2 + "/logs/host-text.bin", 0x1963037c0, 0, 0x653cc, None, None, "host", (0x19630dbd8, 0x196311500))
