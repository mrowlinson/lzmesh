#!/usr/bin/env python3
"""M1b: dc=2 same symbol (REPEAT symbols) + M4: dc=17 all-RAW attempt (batch-16 boundary)."""
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from craft_multi import craft, encode, analyze


def sym_of(dd):
    v = dd + 7
    return ((v.bit_length() - 1 - 3) << 3) | (v & 7)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "m1b"):
        # D=100 (sym 0x1b) and D=108 (sym 0x1b): same symbol, distinct D, distinct suffix
        print("sym100=", hex(sym_of(100)), "sym108=", hex(sym_of(108)))
        dl = [100, 108]
        data, P, hz = craft(dl, [64, 64], B=256)
        print("M1b hazards:", hz or "none")
        enc, line = encode(data, "m1b")
        print(" ", line)
        analyze(enc, dl, "M1b dc=2 REPEAT-sym")
    if which in ("all", "m4"):
        # 17 distinct symbols: sb3 x8 (D 64..71) + sb4 x8 (D 121..128) + sb5 x1 (D 249)
        dl = [64, 65, 66, 67, 68, 69, 70, 71,
              121, 122, 123, 124, 125, 126, 127, 128, 249]
        assert len({sym_of(d) for d in dl}) == 17, [hex(sym_of(d)) for d in dl]
        ll = list(range(9, 26))  # L=9..25 distinct -> tokens varied
        data, P, hz = craft(dl, ll, B=313)
        print("M4 hazards:", hz or "none")
        enc, line = encode(data, "m4")
        print(" ", line)
        analyze(enc, dl, "M4 dc=17 batch-boundary")
