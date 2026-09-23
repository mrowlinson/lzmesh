#!/usr/bin/env python3
"""ladder: mutate block2 region byte-by-byte to walk total across IN and IN+6.
Base: 60k A=251 data (kept mixed R+C+R, total just under IN).
Mutate positions in block2 [16385,49153) to value 255 (new symbol) or 0.
Report kept/discarded + totals at each k."""
import os, subprocess, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
IND = os.path.join(HERE, "inputs_ladder")
os.makedirs(IND, exist_ok=True)

def run(sel, data: bytes, tag):
    p = os.path.join(IND, tag + ".bin")
    open(p, "wb").write(data)
    r = subprocess.run([os.path.join(HERE, "enc_probe"), sel, p, tag],
                       capture_output=True, text=True)
    return r.stdout.strip()

def short(line):
    # compact: TAG ENC D_IN D_RAW1 NB SR BLOCKS(summary)
    d = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    bl = d.get("BLOCKS", "")
    # trim block detail to ds/bl per block
    return (f"{d.get('TAG')} ENC={d.get('ENC')} D_IN={d.get('D_IN')} "
            f"D_RAW1={d.get('D_RAW1')} NB={d.get('NB')} SR={d.get('SINGLERAW')} {bl}")

A, seed, SEL = 251, 6, sys.argv[1] if len(sys.argv) > 1 else "e00"
MODE = sys.argv[2] if len(sys.argv) > 2 else "new255"  # new255 | tozero | new255_sparse
KMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 25

rnd = random.Random(1000 + A * 77 + seed)
base = bytearray(rnd.randrange(A) for _ in range(60000))
B2S, B2E = 16385, 49153
# fixed mutation positions: spread across block2
import hashlib
pos = []
i = 0
while len(pos) < KMAX:
    h = hashlib.sha256(f"pos{i}".encode()).digest()
    p = B2S + (int.from_bytes(h[:4], "little") % (B2E - B2S))
    if p not in pos:
        pos.append(p)
    i += 1

for k in range(KMAX + 1):
    data = bytearray(base)
    for j in range(k):
        if MODE == "new255":
            data[pos[j]] = 255
        elif MODE == "tozero":
            data[pos[j]] = 0
        elif MODE == "dup":
            data[pos[j]] = data[pos[j] - 1] if pos[j] > B2S else 0
    line = run(SEL, bytes(data), f"L{SEL}_{MODE}_k{k}")
    print(short(line))
