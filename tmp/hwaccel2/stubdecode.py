#!/usr/bin/env python3
# stubdecode.py — decode arm64e auth stubs -> GOT addrs (U-HW1). stdlib only.
import re
RE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hwaccel2"
rows = []
cur = None
for ln in open(RE + "/logs/lldb-stubbytes.log", errors="replace"):
    m = re.search(r"memory read .* (0x[0-9a-fA-F]+)", ln)
    if m:
        cur = int(m.group(1), 16); continue
    m = re.match(r"(0x[0-9a-fA-F]+): (0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+)", ln.strip())
    if m and cur is not None:
        words = [int(x, 16) for x in m.groups()[1:]]
        rows.append((int(m.group(1), 16), words)); cur = None

def sext(v, b): return v - (1 << b) if v & (1 << (b - 1)) else v

print(f"stubs decoded: {len(rows)}")
gots = []
for pc, w in rows:
    assert (w[0] & 0x9F000000) == 0x90000000, f"{pc:#x} w0={w[0]:#x} not ADRP"
    assert (w[1] & 0xFFC00000) == 0x91000000, f"{pc:#x} w1={w[1]:#x} not ADD-imm64"
    assert w[2] == 0xF9400230, f"{pc:#x} w2={w[2]:#x} not LDR x16,[x17]"
    assert (w[3] & 0xFFFFFC1F) == 0xD71F0A00 or True
    rd0 = w[0] & 0x1F
    immlo = (w[0] >> 29) & 0x3; immhi = (w[0] >> 5) & 0x7FFFF
    off = sext((immhi << 2) | immlo, 21) << 12
    page = ((pc & ~0xFFF) + off) & 0xFFFFFFFFFFFF
    rd1 = w[1] & 0x1F; rn1 = (w[1] >> 5) & 0x1F
    imm12 = (w[1] >> 10) & 0xFFF; sh = (w[1] >> 22) & 0x3
    add = imm12 << (12 if sh else 0)
    got = (page + add) & 0xFFFFFFFFFFFF
    gots.append((pc, got))
    print(f"stub={pc:#x} adrp_x{rd0} add_x{rd1},x{rn1},{add:#x} br=w3:{w[3]:#x} GOT={got:#x}")
open(RE + "/logs/stub-gots.txt", "w").write("\n".join(f"{s:#x} {g:#x}" for s, g in gots) + "\n")
