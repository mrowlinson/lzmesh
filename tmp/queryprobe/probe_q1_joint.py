#!/usr/bin/env python3
"""probe_q1_joint — within-lane headxtail joints + L0[4] full sweep@L2 + s11/s07p heads (oracle-only)."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()

def sweep(b, pos, raw):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, raw)
        if st == "ok":
            acc.append(v)
    return acc

def summ(acc):
    h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    return f"n={len(acc)} hist={h}"

print("== s01 L5 joint: b30=T fixed, sweep b29")
for T in (0x00, 0x01, 0x02, 0x03, 0xFF):
    m = bytearray(b01); m[30] = T
    print(f"  L5[1]={T:#04x}: b29 {summ(sweep(bytes(m), 29, 100))}")
print("== s01 L4 joint: b28=T fixed, sweep b27")
for T in (0x00, 0x01, 0x02):
    m = bytearray(b01); m[28] = T
    print(f"  L4[1]={T:#04x}: b27 {summ(sweep(bytes(m), 27, 100))}")

print("== active@L2 full L0[4] sweep (base s01 + L5=00,L2[0]=02)")
m = bytearray(b01); m[29] = 0x00; m[23] = 0x02
acc = sweep(bytes(m), 15, 100)
print(f"  n={len(acc)} vals:{' '.join('0x%02x' % v for v in acc)}")

print("== swap-active + L0[4]=06?")
m = bytearray(b01); m[27] = 0x02; m[29] = 0x00; m[15] = 0x06
st, _, _ = verdict(bytes(m), 0xe00, 100)
print(f"  (L4=02,L5=00,L0[4]=06): {st}")

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def rev_base(want):
    for sh in range(8):
        for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
            r = json.loads(line)
            if r.get("bucket") == "REVERSE_ASYM" and r["input"] == want:
                m = bytearray(open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read())
                rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
                b = bytearray(m)
                if r["mut"] == "swap2":
                    i = rng.randrange(len(m) - 1); b[i], b[i + 1] = b[i + 1], b[i]
                elif r["mut"] == "bit3":
                    for s in sorted(rng.sample(range(len(m) * 8), 3)):
                        b[s // 8] ^= (1 << (s % 8))
                return bytes(b), r["raw_len"]

b11, r11 = rev_base('s11-n256-alphabet')
for pos, nm in ((24, 'L1[0]'), (39, 'L4[0]'), (34, 'L3[0]'), (44, 'L5[0]'), (49, 'L6[0]')):
    print(f"  s11 {nm}@{pos} base=0x{b11[pos]:02x}: {summ(sweep(b11, pos, r11))}")
b07, r07 = rev_base('s07-n128-period')
print(f"  s07p L2[0]@25 base=0x{b07[25]:02x}: {summ(sweep(b07, 25, r07))} (control)")
print(f"  s07p L4[0]@31 base=0x{b07[31]:02x}: {summ(sweep(b07, 31, r07))} (control)")
