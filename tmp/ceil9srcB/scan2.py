"""scan2.py — decode-based immediate census over host libcompression __text.
Reports every add/sub/cmp(32/64)/movz/movn with imm in INTEREST.
"""
import lldb

TEXT_START = 0x1963037C0
TEXT_SIZE = 0x653CC
INTEREST = {1, 2, 3, 4, 5, 8, 9, 10, 11, 27, 31, 39, 40, 255, 256, 257, 258}

dbg = lldb.debugger
t = dbg.GetSelectedTarget()
p = t.GetProcess()
err = lldb.SBError()
mem = p.ReadMemory(TEXT_START, TEXT_SIZE, err)
assert err.Success(), "readmem fail"
n = len(mem) // 4
out = []
for i in range(n):
    w = int.from_bytes(mem[i * 4:i * 4 + 4], "little")
    a = TEXT_START + i * 4
    top = w & 0xFF000000
    if top in (0x11000000, 0x91000000):  # add 32/64 imm
        imm = (w >> 10) & 0xFFF
        if imm in INTEREST:
            out.append("0x%x add%s #%d (Rd=%d Rn=%d sh=%d)" % (a, 64 if top & 0x80000000 else 32, imm, w & 31, (w >> 5) & 31, (w >> 22) & 3))
    elif top in (0x51000000, 0xD1000000):  # sub 32/64 imm
        imm = (w >> 10) & 0xFFF
        if imm in INTEREST:
            out.append("0x%x sub #%d (Rd=%d Rn=%d)" % (a, imm, w & 31, (w >> 5) & 31))
    elif top in (0x71000000, 0xF1000000):  # subs/cmp
        imm = (w >> 10) & 0xFFF
        if imm in INTEREST:
            out.append("0x%x %s #%d (Rn=%d)" % (a, "cmp" if (w & 31) == 31 else "subs", imm, (w >> 5) & 31))
    elif (w & 0xFFE00000) == 0x52800000:  # movz 32 (hw any)
        imm = (w >> 5) & 0xFFFF
        hw = (w >> 21) & 3
        if hw == 0 and imm in INTEREST:
            out.append("0x%x mov #%d (Rd=%d)" % (a, imm, w & 31))
print("total %d" % len(out), flush=True)
for l in out:
    print(l, flush=True)
