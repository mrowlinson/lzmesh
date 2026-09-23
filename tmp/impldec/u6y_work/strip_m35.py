#!/usr/bin/env python3
"""u6y M35-recon: strip the 5 u6x hunks from a COPY of the lane decoder.
Produces dec_m35recon.c = M35-equivalent (pre-u6x) decoder for A/B proof.
Hunks (per DECISIONS-M36 + GAPLOG-u6x): H1(F7 Q1-51B pre-gate base, now
inside HUNK-A block) + HUNK-A (keyed N-only) + F9c (59/75 ctx-arm) +
H2 (F7 B1 modes) + HUNK-B (B1 tc==1). c19 + all else untouched.
Usage: strip_m35.py <workdir>
"""
import sys
W = sys.argv[1]
SRC = open(f"{W}/dec_m36.c").read()

def cut(start_anchor, end_anchor, name):
    global SRC
    i = SRC.find(start_anchor)
    j = SRC.find(end_anchor)
    assert i != -1 and j != -1 and i < j, name
    SRC = SRC[:i] + SRC[j:]
    print(f"cut {name}: {j - i} bytes")

cut("    /* FLUSH7 Q1-51B narrow: arm s01-signature only",
    "    /* FLUSH9 59/75 narrow:", "H1+HUNK-A")
cut("    /* FLUSH9 59/75 narrow: arm N-sensitive context only",
    "    want = (is51 != 0) ? 1 : 2;", "F9c")
cut("    /* FLUSH7 B1 narrow: arm all-RAW modes only",
    "    /* FLUSH10a8 B1 tc==1 narrow:", "H2")
cut("    /* FLUSH10a8 B1 tc==1 narrow:",
    "    br_len = bo - (uint32_t)9;", "HUNK-B")

open(f"{W}/dec_m35recon.c", "w").write(SRC)
print("M35RECON-OK")
