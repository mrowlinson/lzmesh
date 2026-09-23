#!/usr/bin/env python3
"""probe_q1_L0 — L0 byte sweeps (11..20) on s01-base + offset15 on s11-base (oracle-only)."""
import sys, hashlib, random, json
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()
_, _, OUT01 = verdict(b01, 0xe00, 100)

def sweep(b, pos, raw):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, ret, out = verdict(bytes(m), 0xe00, raw)
        if st == "ok":
            acc.append((v, ret, out))
    return acc

print("== s01-base L0 sweeps (pos: base, n_acc, low2hist, outlen-set, base-out-keep?)")
for pos in range(11, 21):
    acc = sweep(b01, pos, 100)
    vs = [v for v, _, _ in acc]
    h = [sum(1 for v in vs if (v & 3) == k) for k in range(4)]
    lens = sorted(set(r for _, r, _ in acc))
    same = sum(1 for _, _, o in acc if o == OUT01)
    show = ' '.join('0x%02x' % v for v in vs[:20]) + ('...' if len(vs) > 20 else '')
    print(f"@{pos} base=0x{b01[pos]:02x} n={len(vs)} hist={h} retlens={lens} same-out={same} vals:{show}")

# s11 base offset15 sweep (base 0x12)
def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "REVERSE_ASYM" and r["input"] == 's11-n256-alphabet':
            m = bytearray(open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read())
            rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
            b = bytearray(m)
            for s in sorted(rng.sample(range(len(m) * 8), 3)):
                b[s // 8] ^= (1 << (s % 8))
            b11 = bytes(b)
acc = sweep(b11, 15, 256)
vs = [v for v, _, _ in acc]
h = [sum(1 for v in vs if (v & 3) == k) for k in range(4)]
print(f"\n== s11-base @15 base=0x{b11[15]:02x} n={len(vs)} hist={h}")
print('vals:', ' '.join('0x%02x' % v for v in vs[:40]), '...' if len(vs) > 40 else '')
