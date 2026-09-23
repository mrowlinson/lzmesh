#!/usr/bin/env python3
"""probe_unified — extended-hi=02 joint cells (unified length rule closer, oracle-only)."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

e = encode(b'A' * 513, 0xe00)
print("n=513 base rep:", list(e[9:16]), "(L=0x01FD=509=ds-4, ALIGNcap=540=0x21C)")
print("predict: (02,00..1C)->OK  (02,1D+)->ref  (03,00)->ref")
for b13, b12 in ((0x02, 0x00), (0x02, 0x04), (0x02, 0x1C), (0x02, 0x1D), (0x02, 0xFD),
                 (0x03, 0x00), (0x01, 0x00), (0x00, 0xFD)):
    m = bytearray(e); m[13] = b13; m[12] = b12
    L = b12 + 256 * b13
    st, ret, _ = verdict(bytes(m), 0xe00, 513)
    print(f"  L=0x{L:04x}({L}) byte13={b13:#04x} byte12={b12:#04x}: {st}/{ret}")
