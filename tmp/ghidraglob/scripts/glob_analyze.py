#!/usr/bin/env python3
"""glob_analyze.py (own) — classify GLOB-REF targets + hunt const immediates in GLOB-INSN.
usage: glob_analyze.py tables/11-glob-XXX.txt"""
import re, sys, collections

path = sys.argv[1]
refs = []   # (func, frm, to, rtype, label)
insns = []  # (func, addr, bytes, text)
for raw in open(path):
    line = raw.rstrip("\n")
    if line.startswith("GLOB-REF "):
        p = line.split()
        # GLOB-REF func from -> to rtype label=... bytes16=...
        func, frm = p[1], p[2]
        to = p[4]
        rtype = p[5] if len(p) > 5 else "?"
        m = re.search(r"label=(\S+)", line)
        label = m.group(1) if m else "?"
        refs.append((func, frm, to, rtype, label))
    elif line.startswith("GLOB-INSN "):
        p = line.split(None, 4)
        insns.append((p[1], p[2], p[3], p[4] if len(p) > 4 else ""))

def cls(to):
    if to.startswith("Stack"):
        return "STACK"
    try:
        a = int(to, 16)
    except ValueError:
        return "OTHER:" + to
    if 0x25d29ffa4 <= a <= 0x25d2a379f:
        return "MSHSPAN"
    if 0x25d300310 <= a <= 0x25d377140:
        return "CONST27"
    if 0x26b548000 <= a <= 0x26b54800f:
        return "EXTERNAL"
    if 0x26453f340 <= a <= 0x2689638ff:
        return "DATASEG27"
    if 0x25d29f000 <= a <= 0x25d377fff:
        return "TEXT27-other"
    # 26.5 ranges (image base 0)
    if 0x1ac48 <= a <= 0x1e383:
        return "PALSPAN"
    if 0x5b160 <= a <= 0xd1a20:
        return "CONST265"
    if 0xec000 <= a <= 0xec00f:
        return "EXTERNAL"
    if 0xd4000 <= a <= 0xdbfff:
        return "DATASEG265"
    if 0x640 <= a <= 0x5affb:
        return "TEXT265-other"
    return "UNCLASS"

print("== REFCLASS ==")
c = collections.Counter(cls(t) for _, _, t, _, _ in refs)
for k, v in sorted(c.items()):
    print(f"{k} {v}")

print("== DATAREFS (non-stack, non-internal-span) ==")
seen = collections.defaultdict(list)
for func, frm, to, rt, lab in refs:
    c0 = cls(to)
    if c0 in ("STACK", "MSHSPAN", "PALSPAN"):
        continue
    seen[(to, c0, rt, lab)].append((func, frm))
for (to, c0, rt, lab), frms in sorted(seen.items()):
    print(f"{to} {c0} {rt} n={len(frms)} label={lab}")
    for func, frm in sorted(set(frms))[:12]:
        print(f"    from {func} {frm}")

print("== INSN mnemonic census (top 40) ==")
mc = collections.Counter(t.split()[0] if t.split() else "?" for _, _, _, t in insns)
for k, v in mc.most_common(40):
    print(f"{k} {v}")

print("== MOVZ/MOVK (64-bit const builds) ==")
for func, addr, b, t in insns:
    m = t.split()
    if m and m[0] in ("movz", "movk", "movn"):
        print(f"{func} {addr} {b} {t}")
