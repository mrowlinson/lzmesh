#!/usr/bin/env python3
"""gen_z259.py — own extra sweep: 250..270 zeros (len 1B->5B step E00@D259 vs E01@D265)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "inputs")
for n in range(250, 271):
    open(os.path.join(IN, "Z259_fuzz_n%d_zeros.bin" % n), "wb").write(b"\x00" * n)
print("done z259")
