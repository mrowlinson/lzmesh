#!/usr/bin/env python3
"""probe_q1_m2 — L0[4] exclusion-vs-collapse matrix + s07p actives + L0[8] full set (oracle-only)."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()

print("== Matrix2: L2[0] x L0[4] (active@L5 s01-context)")
print("   cols: 02 06 0A 0C 18 42")
for l2v in (0x00, 0x04, 0x08, 0x0C):
    row = []
    for v in (0x02, 0x06, 0x0A, 0x0C, 0x18, 0x42):
        m = bytearray(b01); m[23] = l2v; m[15] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  L2={l2v:#04x}: {row}")

print("\n== s01 L0[8] full accept set")
acc = []
for v in range(256):
    m = bytearray(b01); m[19] = v
    st, _, _ = verdict(bytes(m), 0xe00, 100)
    if st == "ok":
        acc.append(v)
print(f"  n={len(acc)}")
print('  ' + ' '.join('0x%02x' % v for v in acc))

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

def sweep(b, pos, raw):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, raw)
        if st == "ok":
            acc.append(v)
    h = [sum(1 for v in acc if (v & 3) == k) for k in range(4)]
    return f"n={len(acc)} hist={h}"

b07, r07 = rev_base('s07-n128-period')
print("\n== s07p remaining heads (L3=[28,31) L5=[34,37) L7=[40,43))")
for pos, nm in ((28, 'L3[0]'), (34, 'L5[0]'), (40, 'L7[0]')):
    print(f"  s07p {nm}@{pos} base=0x{b07[pos]:02x}: {sweep(b07, pos, r07)}")
