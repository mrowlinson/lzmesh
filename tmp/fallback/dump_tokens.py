#!/usr/bin/env python3
# terminator token hunt: dump last token for COMP blocks with token mode RAW/REPEAT
import subprocess, os, random, re, struct
os.chdir('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback')

def get_enc_bytes(data):
    # use probe to get enclen, but need raw bytes: write own dumper
    open('_t.bin','wb').write(data)
    # use python compression via ctypes? Simpler: use probe's hex? No, need full bytes.
    # Write a small C dumper that writes enc to file
    return None

# We'll write a C tool to dump enc to file + walk
