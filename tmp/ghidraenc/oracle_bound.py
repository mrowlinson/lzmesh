#!/usr/bin/env python3
"""Bound otool -p dumps by nm ranges; emit oracle addr sets + counts. Own derivation."""
import re, sys

FUNCS_270 = {
    "_msh_encode_scratch_size": (0x25d2a0ea8, 52),
    "_msh_encode_buffer": (0x25d2a0edc, 7908),
    "_MshEncoderFlush": (0x25d2a2dc0, 2344),
    "_MshEncoderAppendStream": (0x25d2a36e8, 184),
}
FUNCS_265 = {
    "_pal_encode_scratch_size": (0x1bb30, 56),
    "_pal_encode_buffer": (0x1bb68, 7900),
    "_PalEncoderFlush": (0x1da44, 2184),
    "_PalEncoderAppendStream": (0x1e2cc, 184),
}

def bound(dump, funcs, out):
    cur, start, size = None, 0, 0
    secs = {}
    for line in open(dump):
        if line.startswith("## otool -p "):
            cur = line.split()[-1].strip()
            start, size = funcs[cur]
            secs[cur] = []
        elif cur:
            m = re.match(r"^([0-9a-f]+)\t", line)
            if m:
                a = int(m.group(1), 16)
                if start <= a < start + size:
                    secs[cur].append((a, line.rstrip("\n")))
    with open(out, "w") as f:
        for name in funcs:
            v = secs.get(name, [])
            f.write(f"## ORACLE {name} n={len(v)}\n")
            for a, ln in v:
                f.write(f"{a:#x} {ln}\n")
    for name in funcs:
        print(name, len(secs.get(name, [])))

if __name__ == "__main__":
    which = sys.argv[1]  # 270 or 265
    dump = sys.argv[2]
    out = sys.argv[3]
    bound(dump, FUNCS_270 if which == "270" else FUNCS_265, out)
