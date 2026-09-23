#!/usr/bin/env python3
# Owner lookup: map interesting addrs to nm symbols. stdlib only.
import subprocess, re
HW = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel"

def owners(dylib, addrs):
    out = subprocess.run(["nm", "-an", dylib], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for ln in out:
        p = ln.split()
        if len(p) >= 3 and p[1] in ("t", "T", "s", "S", "d", "D", "b", "B"):
            try: syms.append((int(p[0], 16), p[1], p[2]))
            except ValueError: pass
    syms.sort()
    for a in addrs:
        best = None
        for s in syms:
            if s[0] <= a: best = s
            else: break
        print(f"  {a:#x} -> {best[2]}+{a-best[0]:#x} ({best[1]} @{best[0]:#x})" if best else f"  {a:#x} -> NONE")

print("== 270 hint/udf/brk owners ==")
owners(f"{HW}/libcomp-270-sim.dylib",
    [0x25d2a5c84, 0x25d2a5c10, 0x25d2b1c0c, 0x25d2c4904, 0x25d2fbb58, 0x25d2a3084])
print("== 2651 braa/blraa owners ==")
import collections
rows = collections.Counter()
cur = "?"
for ln in open(f"{HW}/logs/disasm-libcomp-2651-device.txt", errors="replace"):
    m = re.match(r"^([0-9a-f]+) <([^>]+)>:", ln)
    if m: cur = m.group(2)
    if re.search(r"\b(braa|braaz|brab|brabz|blraa|blraaz|blrab|blrabz)\b", ln):
        rows[cur] += 1
for k, v in rows.most_common(15):
    print(f"  {k}: {v}")
print("== 270 func-label check (does objdump print <sym> labels?) ==")
n = 0
for ln in open(f"{HW}/logs/disasm-libcomp-270-sim.txt", errors="replace"):
    if re.match(r"^[0-9a-f]+ <[^>]+>:", ln): n += 1
print("  labeled functions:", n)
