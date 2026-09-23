#!/usr/bin/env python3
"""Scan text_msh.bin (64KB from msh_decode_buffer) for CEILS immediates."""
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
import re

b = open("text_msh.bin", "rb").read()
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = False
ins = list(md.disasm(b, 0))
print(f"total decoded={len(ins)} bytes={len(b)}")

def has_imm(op, vals):
    for v in vals:
        if re.search(r"#%d\b" % v, op) or re.search(r"#0x%x\b" % v, op):
            return v
    return None

print("=== cmp-family with imm 183(0xb7)/17(0x11) ===")
for i, x in enumerate(ins):
    if x.mnemonic in ("cmp", "ccmp", "subs", "adds", "sub", "add", "mov", "movz", "movk",
                      "and", "lsl", "lsr", "cmp", "tst"):
        v = has_imm(x.op_str, (183, 17))
        if v is not None:
            nxt = ""
            for y in ins[i+1:i+4]:
                if y.mnemonic.startswith("b"):
                    nxt = f" -> {y.mnemonic} {y.op_str}"
                    break
                if y.mnemonic not in ("nop",): break
            print(f"+{x.address:5d} 0x{x.address:04x} {x.mnemonic:6s} {x.op_str:28s}{nxt}")
print("=== ceiling consts: 0xa10(2576) 0xf40 0x4000 0x10000 0x7fff 0xffff 0xff7f(65407) 0xf560(62816) 0xf570 ===")
for i, x in enumerate(ins):
    v = has_imm(x.op_str, (0xA10, 0xF40, 0x4000, 0x10000, 0x7FFF, 0xFFFF, 65407, 62816, 0xF570, 62928, 62912, 32))
    if v is not None and x.mnemonic in ("cmp", "ccmp", "subs", "mov", "movz", "movk", "add", "sub", "and", "lsl", "lsr"):
        nxt = ""
        for y in ins[i+1:i+5]:
            if y.mnemonic.startswith("b"):
                nxt = f" -> {y.mnemonic} {y.op_str}"
                break
        print(f"+{x.address:5d} 0x{x.address:04x} {x.mnemonic:6s} {x.op_str:28s}{nxt}")
print("=== movz/movk 32-bit builds (possible MAX/const materialization) ===")
for i, x in enumerate(ins):
    if x.mnemonic in ("movz", "movk") and ("lsl #16" in x.op_str or "lsl #32" in x.op_str):
        print(f"+{x.address:5d} 0x{x.address:04x} {x.mnemonic:6s} {x.op_str}")
