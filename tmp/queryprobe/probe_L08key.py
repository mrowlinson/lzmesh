#!/usr/bin/env python3
"""probe_L08key — L0[8]-set context key: L2 vs L0[6] transplant + s04 full sweep (oracle-only)."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
b01 = open(QP + 'R8R1-base.bin', 'rb').read()

print("== s01 transplants x L0[8] in {01,03,05} (s01-set={1,2,4,a,c} s02-set={2,3,4,5,9,a,c})")
for nm, ch in (("base", {}), ("L2->0001", {23: 0x00, 24: 0x01}), ("L0[6]->80", {17: 0x80})):
    row = []
    for v in (0x01, 0x03, 0x05):
        m = bytearray(b01)
        for k, x in ch.items():
            m[k] = x
        m[19] = v
        st, _, _ = verdict(bytes(m), 0xe00, 100)
        row.append('OK' if st == 'ok' else '..')
    print(f"  {nm}: {row} (cols 01,03,05)")

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "REVERSE_ASYM" and r["input"] == 's04-n63-sparse':
            m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
            rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
            b = bytearray(m)
            i = rng.randrange(len(m) - 1); b[i], b[i + 1] = b[i + 1], b[i]
            b = bytes(b)
acc = []
for v in range(256):
    m = bytearray(b); m[19] = v
    st, _, _ = verdict(bytes(m), 0xe00, 63)
    if st == "ok":
        acc.append(v)
los = sorted(set(v & 15 for v in acc))
print(f"s04 L0[8] n={len(acc)} lo-nibs={los} (s01:L2=0400,L0[6]=08 s02:L2=0001,L0[6]=80 s04:L2=0000,L0[6]=80)")
