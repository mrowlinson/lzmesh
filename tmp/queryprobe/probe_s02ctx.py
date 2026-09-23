#!/usr/bin/env python3
"""probe_s02ctx — s02-base L0[8]+L0[4] sweeps (context-stability, oracle-only)."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "REVERSE_ASYM" and r["input"] == 's02-n65-sparse':
            m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
            rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
            b = bytearray(m)
            i = rng.randrange(len(m) - 1); b[i], b[i + 1] = b[i + 1], b[i]
            b = bytes(b)
print(f"s02 base L0={b[11:21].hex()} L2={b[23:25].hex()} (L2[0]=0x{b[23]:02x} bit2-clear -> predict L0[4]=all-even)")
for pos, nm in ((19, 'L0[8]'), (15, 'L0[4]')):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, _, _ = verdict(bytes(m), 0xe00, 65)
        if st == "ok":
            acc.append(v)
    print(f"s02 {nm}@{pos} base=0x{b[pos]:02x} n={len(acc)}")
    print('  ' + ' '.join('0x%02x' % v for v in acc[:130]) + ('...' if len(acc) > 130 else ''))
