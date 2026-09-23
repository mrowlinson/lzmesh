#!/usr/bin/env python3
# gen_lldb.py — emit per-test lldb logging scripts (own tooling).
import sys
E05 = [
    ("L5_REP0", 0x19630ede8, "w28 w11"),
    ("L5_R0MOV", 0x19630ee50, "w28"),
    ("L5_REP1", 0x19630edfc, "w28 w10 w11"),
    ("L5_R1MOV", 0x19630ee08, "w28"),
    ("L5_REP2", 0x19630eea0, "w28 w10 w11"),
    ("L5_R2MOV", 0x19630eeac, "w28"),
    ("L5_H1", 0x19630eff8, "w28 x13"),
    ("L5_H2", 0x19630f004, "w28 x12"),
    ("L5_H3", 0x19630f010, "w28 x8"),
    ("L5_H2MOV", 0x19630f2d8, "w28"),
    ("L5_H3MOV", 0x19630f01c, "w28"),
    ("L5_FILT", 0x19630f330, "w28 w21 w9"),
    ("L5_TAKE", 0x19630eef4, "x26 w27 w21"),
    ("L5_NOMATCH", 0x19630f504, "w28"),
]
E01 = [
    ("L1_REP0", 0x196310550, "w28 w10 w11"),
    ("L1_R0MOV", 0x19631055c, "w28"),
    ("L1_H6", 0x196310658, "w28 x10"),
    ("L1_TAKE", 0x1963105a0, "w28 w21 w26"),
    ("L1_NOMATCH", 0x196310660, "w28"),
]
E09 = [
    ("L9_REP0", 0x19630fb80, "w28 w11"),
    ("L9_REP1", 0x19630fb94, "w28 w10 w11"),
    ("L9_REP2", 0x19630fc38, "w28 w10 w11"),
    ("L9_H3", 0x19630fda4, "w28 x8"),
    ("L9_FILT", 0x1963100c4, "w28 w26 w9"),
    ("L9_TAKE", 0x19630fc8c, "x27 w21 w26"),
]
CONF = {"E05": E05, "E01": E01, "E09": E09}
test, sel = sys.argv[1], sys.argv[2]
sites = CONF[sel]
lines = ["target create ./minlen_probe",
         "br set -n compression_encode_buffer",
         f"process launch -- {test} {sel} 1",
         "reg read pc"]
for i, (name, addr, regs) in enumerate(sites, start=2):
    lines.append(f"br set -a {addr:#x}")
for i, (name, addr, regs) in enumerate(sites, start=2):
    lines += [f"br command add {i}", f"script print('HIT {name}')", f"reg read {regs}", "p/x $pc", "continue", "DONE"]
lines += ["continue", "quit"]
print("\n".join(lines))
