#!/usr/bin/env python3
"""QA-joint — runs100 count-vs-pinned joints + content-key dump (parse-only).
Oracle-only. Writes res_qa_joint.txt."""
import sys, struct, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

ND = [0]
def dec(blob, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, 0xe00, ds)
    return st, ret, out

def parse_lanes(e):
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    ib = e[fo - 1] >> 3
    idxs = max(4, (7 * ib + 12) >> 3)
    idx = e[fo - idxs:fo]
    u = int.from_bytes((idx + b'\0\0\0')[:4], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, idx, fs + [pay - sum(fs)]

out = []
# --- runs100 joints ---
e = encode(bytes(65 if i < 50 else 66 for i in range(100)), 0xe00)
ds, bo, fo, ib, idx, lanes = parse_lanes(e)
base_out = dec(e, ds)[2]
out.append(f"runs100 ds={ds} bo={bo} fo={fo} ib={ib} idx={idx.hex()} L0={lanes[0]} lanes={lanes[1:]}")
out.append(f"  L0={e[bo:bo+lanes[0]].hex()}")
cur = bo + lanes[0]
hpos = []
for k in range(1, 8):
    hpos.append(cur)
    out.append(f"  L{k}@[{cur},{cur+lanes[k]})={e[cur:cur+lanes[k]].hex()}")
    cur += lanes[k]
def t(name, mods):
    m = bytearray(e)
    for p, v in mods:
        m[p] = v
    st, ret, o = dec(bytes(m), ds)
    extra = ""
    if st == "ok":
        extra = " SAME" if o == base_out else " DIFF"
    out.append(f"  {name}: {st} ret={ret}{extra}")
L = hpos
t("base", [])
t("L1 even (01->00)", [(L[0], 0x00)])                 # count 2->1?
t("L3 odd (80->81)", [(L[2], 0x81)])                  # count 2->3?
t("swap L1even+L3odd", [(L[0], 0x00), (L[2], 0x81)])  # count stays 2?
t("swap L2even+L7odd", [(L[1], 0x80), (L[6], 0x81)])  # move odd to L7?
t("L1 01->03 (11-tag)", [(L[0], 0x03)])               # 11-tag in count?
t("L1 01->11 (11+bit4)", [(L[0], 0x11)])
t("L3 80->82 (10-tag)", [(L[2], 0x82)])               # 10-tag even: ok?
t("L3 80->83 (11-tag)", [(L[2], 0x83)])               # 11-tag odd: ref?
t("all-odd L1L2L3 (3 odds)", [(L[0], 0x01), (L[1], 0x81), (L[2], 0x81)])
t("one-odd L1only (L2->80)", [(L[1], 0x80)])
# tail-key probe: L1 tail byte?
out.append(f"  L1 tail candidates: L1={e[L[0]:L[0]+2].hex()} L2={e[L[1]:L[1]+2].hex()} L3={e[L[2]:L[2]+2].hex()}")

# --- content-key dump for all shapes (parse only, 0 decodes) ---
rng = random.Random(7)
cands = {
    "R8R1": open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read(),
    "runs100": e,
    "ab100": encode(bytes(b"AB"[i % 2] for i in range(100)), 0xe00),
    "sparse128": encode(bytes((i * 53 + 3) % 97 == 0 and (i % 5 + 1) or 0 for i in range(128)), 0xe00),
    "abc100": encode(bytes(b"ABC"[i % 3] for i in range(100)), 0xe00),
    "mix128": encode(bytes(rng.choice(b"ABC") for _ in range(128)), 0xe00),
    "period4-100": encode(bytes((i % 4) + 65 for i in range(100)), 0xe00),
    "period12-120": encode(bytes((i % 12) + 65 for i in range(120)), 0xe00),
    "period16-128": encode(bytes((i % 16) + 65 for i in range(128)), 0xe00),
    "period100": encode(bytes((i % 8) + 65 for i in range(100)), 0xe00),
    "period150": encode(bytes((i % 8) + 65 for i in range(150)), 0xe00),
}
L1CLASS = {"R8R1": "00-inactive(N=1,low2)", "runs100": "odd", "ab100": "odd",
           "sparse128": "even", "abc100": "tag=01", "mix128": "tag=11",
           "period4-100": "odd", "period12-120": "bit1=1", "period16-128": "!=00&bit2=0",
           "period100": "active{01,10}", "period150": "active{01,10}"}
for nm, b in cands.items():
    ds, bo, fo, ib, idx, lanes = parse_lanes(b)
    L1pos = bo + lanes[0]
    L1 = b[L1pos:L1pos + lanes[1]]
    out.append(f"{nm}: L1class={L1CLASS[nm]} idx={idx.hex()} L0={b[bo:bo+lanes[0]].hex()} L1={L1.hex()} L1len={lanes[1]}")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_joint.txt', 'w').write(txt + '\n')
print(txt)
