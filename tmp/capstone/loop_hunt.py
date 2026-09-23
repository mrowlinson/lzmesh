#!/usr/bin/env python3
"""loop_hunt.py — objdump-text heuristics, addrs only. No capstone needed.

input: disassembly text (func_dump.sh output). Accepts lines with or without
  raw-insn bytes: 'pc: [bytes...] mnemonic operands' or 'pc: mnemonic operands'.
usage: loop_hunt.py <disasm.txt>
stdout: one hit per line, addr-led:
  BACKEDGE <pc> -> <target> <mnemonic> <func>
  ADRPLDR <adrp-pc> + <use-pc> <reg> <use-mnemonic> <func>
  ACCUM64 <pc1> -> <pc2> <reg> <mnemonic-pair> <func>
stderr: parse counts. Exit 0 on clean parse (even with zero hits).
"""
import re
import sys

LINE = re.compile(r"^\s*([0-9a-fA-F]+):[ \t]+"
                  r"(?:[0-9a-fA-F]{2}[ \t]+)*"
                  r"([A-Za-z][\w.]*)\s*(.*?)\s*$")
LABEL_ELF = re.compile(r"^[0-9a-fA-F]+\s+<([^>]+)>:")
LABEL_MACHO = re.compile(r"^([^ \t:#][^:]*):\s*$")
MACHO_SKIP = re.compile(r"\.(dylib|o|a|so|dSYM)$|^SYMBOL TABLE$|^[({\[]")
TGT = re.compile(r"0x([0-9a-fA-F]+)")
REG = re.compile(r"\bx(\d+)\b")
SHIFTED = re.compile(r",\s*(lsl|lsr|asr|ror)\s*#")

LD_USE = {"ldr", "ldrb", "ldrh", "ldrsw", "ldur", "ldurb", "ldurh",
          "ldursw", "ldp", "add", "adr", "mov", "ldrsh"}
SHIFT = {"lsl", "lsr", "asr"}
COMB = {"orr", "eor", "add", "eon", "orn"}
RARE = {"extr", "madd", "msub", "umulh", "smulh", "ror",
        "bfi", "bfm", "ubfiz", "ubfx", "sbfx", "sbfiz"}


def is_back_branch(m):
    return m == "b" or m.startswith("b.") or m in ("cbz", "cbnz", "tbz", "tbnz")


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: loop_hunt.py <disasm.txt>\n")
        return 2
    insns, func, skipped = [], "?", 0
    with open(sys.argv[1]) as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            m = LABEL_ELF.match(s)
            if m:
                func = m.group(1)
                continue
            m = LABEL_MACHO.match(s)
            if m:
                if not MACHO_SKIP.search(m.group(1)):
                    func = m.group(1)
                continue
            m = LINE.match(s)
            if not m:
                skipped += 1
                continue
            insns.append((int(m.group(1), 16), m.group(2), m.group(3), func))

    n_be = n_ad = n_ac = 0
    paired = set()
    for i, (pc, mn, ops, fn) in enumerate(insns):
        # 1. back-edge branch: target addr below current pc
        if is_back_branch(mn):
            tg = TGT.findall(ops)
            if tg:
                t = int(tg[-1], 16)
                if t < pc:
                    print("BACKEDGE 0x%016x -> 0x%016x %s %s" % (pc, t, mn, fn))
                    n_be += 1
        # 2. adrp xR + nearby use of xR (const/data ref idiom)
        if mn == "adrp":
            r = REG.findall(ops)
            if r:
                want = "x" + r[0]
                for j in range(i + 1, min(i + 7, len(insns))):
                    pc2, mn2, ops2, fn2 = insns[j]
                    if mn2 in LD_USE and \
                            want in ["x" + n_ for n_ in REG.findall(ops2)]:
                        print("ADRPLDR 0x%016x + 0x%016x %s %s %s"
                              % (pc, pc2, want, mn2, fn2))
                        n_ad += 1
                        break
        # 3a. 64-bit shift-then-combine pair on same dest (bit-accumulator)
        if mn in SHIFT:
            r = REG.findall(ops)
            if len(r) >= 2 and r[0] == r[1]:
                dest = "x" + r[0]
                for j in range(i + 1, min(i + 5, len(insns))):
                    pc2, mn2, ops2, fn2 = insns[j]
                    r2 = REG.findall(ops2)
                    if mn2 in COMB and r2 and "x" + r2[0] == dest:
                        print("ACCUM64 0x%016x -> 0x%016x %s %s+%s %s"
                              % (pc, pc2, dest, mn, mn2, fn2))
                        n_ac += 1
                        paired.add(pc2)
                        break
        # 3b. fused shift-combine single (orr x8,x10,x8,lsl#8): -O1+ bit pump
        if mn in COMB and REG.search(ops) and SHIFTED.search(ops) \
                and pc not in paired:
            print("ACCUM64 0x%016x %s %s %s" % (pc, mn, ops.split(";")[0], fn))
            n_ac += 1
            paired.add(pc)
        # 3c. rare 64-bit singles: high-signal accumulator/multiply idioms
        if mn in RARE and REG.search(ops) and pc not in paired:
            print("ACCUM64 0x%016x %s %s" % (pc, mn, fn))
            n_ac += 1
            paired.add(pc)

    funcs = len({f for _, _, _, f in insns})
    sys.stderr.write("loop_hunt: insns=%d funcs=%d skipped=%d "
                     "backedge=%d adrpldr=%d accum64=%d\n"
                     % (len(insns), funcs, skipped, n_be, n_ad, n_ac))
    return 0


if __name__ == "__main__":
    sys.exit(main())
