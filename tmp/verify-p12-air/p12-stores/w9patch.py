#!/usr/bin/env python3
"""P12-STORES bed-only: add W9 walk counter to an enc.c COPY (stderr only).
Usage: w9patch.py <src/enc.c> <dst/enc.c>"""
import sys
src = open(sys.argv[1]).read()
hdr = ("#include <arm_neon.h> /* P3-N1: u37_extend vector path only */\n#endif\n",
       "#include <arm_neon.h> /* P3-N1: u37_extend vector path only */\n#endif\n"
       "static unsigned long P12_W9W;\n"
       '__attribute__((destructor)) static void p12_w9dump(void){ fprintf(stderr,"W9W %lu\\n",P12_W9W); }\n')
walk = ("            uint32_t c = sprev[q];\n            size_t steps = 0u;",
        "            uint32_t c = sprev[q];\n            size_t steps = 0u;\n            P12_W9W++;")
for a, r in (hdr, walk):
    assert src.count(a) == 1, f"ANCHOR x{src.count(a)}: {a[:60]!r}"
    src = src.replace(a, r, 1)
open(sys.argv[2], "w").write(src)
print("w9patch OK")
