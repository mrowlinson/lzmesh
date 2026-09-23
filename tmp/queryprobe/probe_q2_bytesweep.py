#!/usr/bin/env python3
"""probe_q2_bytesweep — R8R2-base ('A'*33 e00): bytes 9,10,11 x256 sweeps."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
base = encode(b'A' * 33, 0xe00)
assert len(base) == 23, len(base)
st, ret, base_out = verdict(base, 0xe00, 33)
print("base:", st, ret, base_out == b'A' * 33, base.hex())
open(QP + 'R8R2-base.bin', 'wb').write(base)

for pos in (9, 10, 11):
    acc = rej = 0
    rejvals = []
    outset = {}
    for v in range(256):
        b = bytearray(base)
        b[pos] = v
        st2, ret2, out = verdict(bytes(b), 0xe00, 33)
        if st2 == "refused":
            rej += 1
            rejvals.append(v)
        else:
            acc += 1
            outset.setdefault((ret2, out), []).append(v)
    print(f"\n== byte{pos} (base 0x{base[pos]:02x}): accept={acc} refused={rej}")
    if rejvals:
        print("  refused vals:", " ".join("0x%02x" % v for v in rejvals))
    print(f"  distinct (ret,out) among accepts: {len(outset)}")
    for (r, o), vs in sorted(outset.items(), key=lambda kv: -len(kv[1]))[:8]:
        same = "SAME-as-base" if o == base_out else ("len%d head=%s" % (len(o), o[:8].hex()))
        show = " ".join("0x%02x" % v for v in vs[:12]) + (" ...+%d" % (len(vs) - 12) if len(vs) > 12 else "")
        print(f"  n={len(vs):3d} ret={r} {same} vals: {show}")
