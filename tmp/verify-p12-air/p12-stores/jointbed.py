#!/usr/bin/env python3
"""P12-STORES bed-only: joint-pass i5m distribution (D5c-hoist gate).
Usage: jointbed.py <src/enc.c> <dst/enc.c>"""
import sys
src = open(sys.argv[1]).read()
hdr = ("#include <arm_neon.h> /* P3-N1: u37_extend vector path only */\n#endif\n",
       "#include <arm_neon.h> /* P3-N1: u37_extend vector path only */\n#endif\n"
       "static unsigned long P12_J, P12_J0;\n"
       '__attribute__((destructor)) static void p12_jdump(void){ fprintf(stderr,"JOINT pass %lu i5m0 %lu\\n",P12_J,P12_J0); }\n')
j = ("                && lzmesh_i5_heq(src, size, cur, i, 3u)) {",
     "                && lzmesh_i5_heq(src, size, cur, i, 3u)) {\n"
     "                { P12_J++; if (!i5m[cur]) P12_J0++; }")
for a, r in (hdr, j):
    assert src.count(a) == 1, f"ANCHOR x{src.count(a)}: {a[:60]!r}"
    src = src.replace(a, r, 1)
open(sys.argv[2], "w").write(src)
print("jointbed OK")
