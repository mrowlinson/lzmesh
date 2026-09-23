#!/usr/bin/env python3
"""probe_q1_swapmap — R8R1-base: all adjacent swaps + bytes28,29 value sweeps."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict
import hashlib

QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'
base = open(QP + 'R8R1-base.bin', 'rb').read()
assert len(base) == 51
_, _, base_out = verdict(base, 0xe00, 100)
print("base:", "ok" if base_out else "REFUSED??", len(base_out))

# 1) all 50 adjacent swaps
print("\n== swap map (pos: status ret outlen same-as-base?)")
ref = []
for i in range(50):
    b = bytearray(base)
    b[i], b[i + 1] = b[i + 1], b[i]
    st, ret, out = verdict(bytes(b), 0xe00, 100)
    flag = "SAME" if out == base_out else ("DIFF-%dB" % len(out) if out else "refused")
    if st == "refused":
        ref.append(i)
    print(f"swap@{i:02d} ({base[i]:02x}{base[i+1]:02x}->{b[i]:02x}{b[i+1]:02x}): {st} ret={ret} {flag}")
print("refused swaps:", ref)

# 2) byte 28,29 x256 sweeps
for pos in (28, 29):
    print(f"\n== byte{pos} sweep (base 0x{base[pos]:02x})")
    acc = rej = 0
    rejvals = []
    diffs = 0
    for v in range(256):
        b = bytearray(base)
        b[pos] = v
        st, ret, out = verdict(bytes(b), 0xe00, 100)
        if st == "refused":
            rej += 1
            rejvals.append(v)
        else:
            acc += 1
            if out != base_out:
                diffs += 1
    print(f"byte{pos}: accept={acc} refused={rej} accept-but-diff-output={diffs}")
    print("refused vals:", " ".join("0x%02x" % v for v in rejvals[:64]), "..." if len(rejvals) > 64 else "")
