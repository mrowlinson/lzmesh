#!/usr/bin/env python3
"""glob_ctx.py (own) — print INSN context around addrs. usage: glob_ctx.py GLOBFILE a1,a2,... [window]"""
import sys
path, addrs = sys.argv[1], set(a.lower() for a in sys.argv[2].split(","))
win = int(sys.argv[3]) if len(sys.argv) > 3 else 6
lines = [l for l in open(path) if l.startswith("GLOB-INSN ")]
idx = {}
for i, l in enumerate(lines):
    idx[l.split()[2].lower()] = i
for a in sys.argv[2].split(","):
    i = idx.get(a.lower())
    if i is None:
        print(f"### {a} NOT-FOUND")
        continue
    print(f"### CTX {a}")
    for l in lines[max(0, i - win):i + win + 1]:
        print(l.rstrip())
