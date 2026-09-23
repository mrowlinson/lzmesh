#!/usr/bin/env python3
"""ctl2.py — own positive controls: clang-assemble HW insns, verify isa2.groups fires.
writes logs/controls2.txt. object file in logs/ (repo tmp, not /tmp)."""
import subprocess, struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isa2 import groups
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
D2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2"
ASM = [
    ("SVE", "ptrue p0.b"),
    ("SVE", "ld1b {z0.b}, p0/z, [x0]"),
    ("SVE", "add z0.s, p0/m, z0.s, z1.s"),
    ("SME", "smstart sm"),
    ("SME", "fmopa za0.s, p0/m, p0/m, z0.s, z1.s"),
    ("SME", "zero {za}"),
    ("MOPS", "cpyfp [x0]!, [x1]!, x2!"),
    ("MOPS", "setp [x0]!, x1!, x2"),
    ("CRYPTO", "aese v0.16b, v1.16b"),
    ("CRYPTO", "sha256h q0, q1, v2.4s"),
    ("SYSREG", "mrs x0, tpidr_el0"),
    ("SYSREG", "msr tpidr_el0, x0"),
    ("PAC", "pacibsp"),
    ("PAC", "autibsp"),
    ("BTI", "bti c"),
    ("TRAP", "brk #1"),
    ("CACHE", "dc zva, x0"),
    ("BARRIER", "dsb sy"),
    ("EVENTHINT", "wfi"),
    ("TBL", "tbl v0.8b, {v1.16b}, v2.8b"),
    ("NEON_LDST", "ld1 {v0.4s}, [x0]"),
    ("BL", "bl #0"),
    ("BLR", "blr x0"),
]
src = ".arch armv8.8-a+sve+sme+mops+crypto\n.text\n.globl _t\n_t:\n" + "\n".join(f"    {a}" for _, a in ASM) + "\n"
open(f"{D2}/logs/ctl.s", "w").write(src)
r = subprocess.run(["xcrun", "clang", "-arch", "arm64", "-c", f"{D2}/logs/ctl.s", "-o", f"{D2}/logs/ctl.o"],
                   capture_output=True, text=True)
if r.returncode != 0: print("CLANG FAIL:\n" + r.stderr); sys.exit(1)
# parse __text bytes from .o via otool -l offsets (own parse, no repo reads)
out = subprocess.run(["otool", "-l", f"{D2}/logs/ctl.o"], capture_output=True, text=True).stdout
addr = off = size = None; cur = None
for ln in out.splitlines():
    if "sectname __text" in ln: cur = "t"
    elif "sectname " in ln: cur = None
    if cur == "t":
        if " addr " in ln: addr = int(ln.split()[-1], 16)
        if " size " in ln: size = int(ln.split()[-1], 16)
        if "offset " in ln: off = int(ln.split()[-1])
raw = open(f"{D2}/logs/ctl.o", "rb").read()[off:off+size]
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
nwords = len(raw) // 4
ok = miss = 0; lines = []
for i, (want, asm) in enumerate(ASM):
    w = struct.unpack_from("<I", raw, i*4)[0]
    ins = list(md.disasm(struct.pack("<I", w), i*4, 1))
    if not ins:
        lines.append(f"MISS nodecode want={want} asm={asm} word={w:#010x}"); miss += 1; continue
    got = groups(ins[0].mnemonic, ins[0].op_str)
    fire = want in got
    ok += fire; miss += (not fire)
    lines.append(f"{'FIRE' if fire else 'MISS'} want={want} asm={asm} word={w:#010x} -> {ins[0].mnemonic} {ins[0].op_str} groups={sorted(got)}")
open(f"{D2}/logs/controls2.txt", "w").write("\n".join(lines) + f"\nok={ok} miss={miss} n={len(ASM)}\n")
print(f"ok={ok} miss={miss} n={len(ASM)}")
for l in lines:
    if l.startswith("MISS"): print(l)
