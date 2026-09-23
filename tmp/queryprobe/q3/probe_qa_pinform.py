#!/usr/bin/env python3
"""QA-pinform — pinned-vs-count joints (abc/mix/p12/p16/sparse/p4) + L0 key bisection.
Oracle-only. Writes res_qa_pinform.txt."""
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
    u = int.from_bytes((idx + b'\0' * 8)[:8], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, idx, fs + [pay - sum(fs)]

def heads(e, lanes, bo):
    cur = bo + lanes[0]; hp = []
    for k in range(1, 8):
        hp.append(cur); cur += lanes[k]
    return hp

out = []
def joint(nm, e, mods):
    ds, bo, fo, ib, idx, lanes = parse_lanes(e)
    hp = heads(e, lanes, bo)
    m = bytearray(e)
    for (lane1, v) in mods:
        p = hp[lane1 - 1]; m[p] = (m[p] & 0xFC) | (v & 3)
    st, ret, o = dec(bytes(m), ds)
    s0, _, o0 = dec(e, ds)
    extra = (" SAME" if o == o0 else " DIFF") if st == "ok" else ""
    out.append(f"{nm} {mods}: {st}{extra}")

rng = random.Random(7)
A = encode(bytes(b"ABC"[i % 3] for i in range(100)), 0xe00)       # abc100
M = encode(bytes(rng.choice(b"ABC") for _ in range(128)), 0xe00)  # mix128
P12 = encode(bytes((i % 12) + 65 for i in range(120)), 0xe00)
P16 = encode(bytes((i % 16) + 65 for i in range(128)), 0xe00)
S = encode(bytes((i * 53 + 3) % 97 == 0 and (i % 5 + 1) or 0 for i in range(128)), 0xe00)
P4 = encode(bytes((i % 4) + 65 for i in range(100)), 0xe00)
out.append("--- abc100 base tags (01,11,11,10,10,00,10) ---")
joint("abc", A, [(1, 0), (4, 1)])   # move L1-01 to L4?
joint("abc", A, [(2, 0), (4, 3)])   # move L2-11 to L4?
joint("abc", A, [(1, 3)])           # L1 01->11 (bit0 preserved)
joint("abc", A, [(6, 2)])           # L6 00->10 (bit1 add)
joint("abc", A, [(6, 1)])           # L6 00->01 (odd add)
joint("abc", A, [(1, 0), (2, 0), (3, 0)])  # all bit0=0
out.append("--- mix128 base tags (11,11,01,10,10,00,10) ---")
joint("mix", M, [(3, 0), (4, 1)])
joint("mix", M, [(1, 1)])
joint("mix", M, [(1, 0), (2, 0), (3, 0)])
out.append("--- period12-120 base all-10; L1-4 pin10, L5-7 {01,10} ---")
joint("p12", P12, [(5, 1), (6, 1)])  # two 01s
joint("p12", P12, [(5, 1), (6, 1), (7, 1)])  # three 01s
joint("p12", P12, [(1, 1), (5, 0)])  # move 01 to L1?
joint("p12", P12, [(5, 1), (1, 0)])  # 01 at L5 + L1 to 00?
joint("p12", P12, [(5, 0)])          # L5 to 00 (bit1 drop)
out.append("--- period16-128 base all-11 ---")
joint("p16", P16, [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)])  # all->01
joint("p16", P16, [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2)])  # all->10
joint("p16", P16, [(1, 1)])          # single 01
joint("p16", P16, [(1, 1), (2, 1)])  # two 01s
out.append("--- sparse128 (sole odd L5) ---")
joint("sp", S, [(5, 0)])             # kill sole odd
joint("sp", S, [(5, 0), (1, 1)])     # move odd L5->L1
joint("sp", S, [(5, 3)])             # L5 01->11
out.append("--- period4-100 (4 odds L1-4?) ---")
joint("p4", P4, [(1, 0)])            # kill one odd
joint("p4", P4, [(1, 0), (5, 1)])    # move odd L1->L5
joint("p4", P4, [(1, 0), (2, 0)])    # kill two odds
# --- key bisection: single L0 bytes R8R1 -> runs100 ---
r8 = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read()
ru = encode(bytes(65 if i < 50 else 66 for i in range(100)), 0xe00)
ds, bo, fo, ib, idx, lanes = parse_lanes(ru)
_, bo8, _, _, _, _ = parse_lanes(r8)
hp = heads(ru, lanes, bo)
out.append("--- bisection: R8R1 L0[j] -> runs100, then tell (L2even test) ---")
for j in [4, 5, 6, 8, 9]:
    m = bytearray(ru); m[bo + j] = r8[bo8 + j]
    st, _, _ = dec(bytes(m), ds)
    if st == "ok":
        # regime kept bit0/N=2? probe L1 class
        m2 = bytearray(m); m2[hp[0]] = 0x00
        st2, _, _ = dec(bytes(m2), ds)
        out.append(f"L0[{j}] 0x{ru[bo+j]:02x}->0x{r8[bo8+j]:02x}: base-ok; +L1even: {st2} (=ref keeps N=2-bit0)")
    else:
        m2 = bytearray(m); m2[hp[1]] = 0x80
        st2, _, _ = dec(bytes(m2), ds)
        out.append(f"L0[{j}] 0x{ru[bo+j]:02x}->0x{r8[bo8+j]:02x}: base-ref; +L2even: {st2} (=ok means flipped to N=1-low2)")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_pinform.txt', 'w').write(txt + '\n')
print(txt)
