#!/usr/bin/env python3
"""Part 2b: adrp off-image adjudication + const-load census (own otool output)."""
import re
from pathlib import Path

HERE = Path("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/entropyverify")
RE = Path("/Users/mrowlinson/Projects/LZMESH/tmp/re/entropy")
OUT = []


def emit(s=""):
    OUT.append(s)
    print(s, flush=True)


TEXT_BASE, TEXT_END = 0x25D29F000, 0x25D29F000 + 888832
code = []
for line in open(RE / "nm-270.txt"):
    p = line.split()
    if len(p) < 3 or p[1] not in ("t", "T"):
        continue
    a = int(p[0], 16)
    if TEXT_BASE <= a < TEXT_END:
        code.append((a, p[2]))
code.sort()
cranges = {n: (a, code[i + 1][0] if i + 1 < len(code) else TEXT_END)
           for i, (a, n) in enumerate(code)}
MSH = ["_msh_decode_buffer", "_msh_decode_scratch_size", "_MshDecoderFetchStream",
       "_msh_encode_buffer", "_msh_encode_scratch_size", "_MshEncoderFlush",
       "_MshEncoderAppendStream"]
mranges = {n: cranges[n] for n in MSH}


def in_msh(a):
    for n, (lo, hi) in mranges.items():
        if lo <= a < hi:
            return n
    return None


insns = []
for line in open(HERE / "disasm-full.txt"):
    m = re.match(r"^([0-9a-f]{16})\t(\S+)\t(.*)$", line.rstrip("\n"))
    if m:
        insns.append((int(m.group(1), 16), m.group(2), m.group(3)))
byaddr = {a: (mn, op) for a, mn, op in insns}

emit("=== part 2b: adrp adjudication + load census ===")
emit("--- full context of 4 off-image adrp ---")
for a0 in (0x25D29FFCC, 0x25D2A0D6C, 0x25D2A2DE8, 0x25D2A2F7C):
    emit(f"== {a0:#x} {in_msh(a0)} ==")
    for b in range(a0 - 8, a0 + 48, 4):
        if b in byaddr:
            emit(f"  {b:#x}: {byaddr[b][0]} {byaddr[b][1]}")
emit()

# what lives at 0x2618d7af8? check nm + segments
emit("--- 0x2618d7af8 identity ---")
emit("  segments: TEXT 0x25d29f000, DATA_CONST 0x26453f340, DATA 0x268961900 -> 0x2618d7af8 off-image")
for line in open(RE / "nm-270.txt"):
    p = line.split()
    if len(p) >= 3 and p[0].lower().startswith("00000002618d7"):
        emit(f"  nm-near: {line.strip()}")
# check: is it referenced as ldr target (GOT-style)?
uses = [(a, mn, op) for a, mn, op in insns
        if in_msh(a) and "0x2618d7af8" in op]
emit(f"  direct 0x2618d7af8 mentions in Msh: {len(uses)}")
emit()

# load census: per adrp base reg, all loads until redefine
emit("--- const-load census per adrp base ---")
LOADS = ("ldr", "ldrb", "ldrh", "ldrsw", "ldp", "ldur", "ld1", "ld1r", "ld2", "ld3", "ld4")
ad = [(a, op) for a, mn, op in insns if in_msh(a) and mn == "adrp"]
census = {}
for a, op in ad:
    m = re.match(r"([xw]\d+),\s*\d+\s*;\s*(0x[0-9a-f]+)", op)
    reg, page = m.group(1), int(m.group(2), 16)
    f = in_msh(a)
    lo, hi = mranges[f]
    tgt = None
    b = a + 4
    while b < hi and b < a + 200:
        if b not in byaddr:
            b += 4
            continue
        mn2, op2 = byaddr[b]
        dest = op2.split(",")[0].strip().rstrip("}").strip()
        is_write = dest in (reg, reg.replace("x", "w", 1), reg.replace("w", "x", 1))
        if mn2 in LOADS and f"[{reg}" in op2.replace(" ", ""):
            mi = re.search(r"#([^,\]]+)", op2)
            off = int(mi.group(1), 0) if mi else 0
            census.setdefault((f, tgt, mn2), []).append((b, op2, off))
        if is_write and mn2 not in LOADS:
            # redefinition (add/mov/...) -> if it's the page+imm materialization, record target
            mi = re.search(rf"{reg}\s*,\s*{reg}\s*,\s*#([0-9a-z]+)", op2)
            if mn2 == "add" and mi and tgt is None:
                tgt = page + int(mi.group(1), 0)
            elif tgt is not None:
                break
        if mn2 == "adrp" and op2.startswith(reg + ","):
            break
        b += 4
for (f, t, mn), lst in sorted(census.items(), key=lambda kv: (str(kv[0][1]), kv[0][0])):
    ts = f"{t:#x}" if t else "UNRESOLVED-page?"
    emit(f"  {len(lst)}x {f} {mn} base-> {ts}")
    for b, op2, off in lst[:12]:
        emit(f"      {b:#x}: {mn} {op2}")
emit()
emit("=== END part 2b ===")
(HERE / "verify-results2b.txt").write_text("\n".join(OUT) + "\n")
emit("wrote verify-results2b.txt")
