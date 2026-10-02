#!/usr/bin/env python3
# t2fuse.py — T2-fusion variant (S3 h3_probe + S6 u37_build): fuse dist-bitc
# loop into T-loop NEW leg, sb reused from split_nc. usage: cp enc.c OUT; ./this OUT
import sys

src = open(sys.argv[1]).read()

# --- S3: h3_probe slice ------------------------------------------------
j0 = src.index("static int lzmesh_h3_probe(")
j1 = src.index("static size_t p16_huf_measure(")
sl = src[j0:j1]
# (i) hoist bitc-zero before T-loop (dslot declared at fn scope below)
a = "    for (t = start; t < end; t++) {\n        uint32_t run = toks[t].litrun;"
assert sl.count(a) == 1, ("S3-T", sl.count(a))
sl = sl.replace(a, "    for (k = 0u; k < 8u; k++)\n        bitc[k] = 0u; /* T2FUSE: hoisted zero */\n" + a)
# declare dslot next to bitc decl
d0 = "    unsigned bitc[8], laneb[8], k;"
assert sl.count(d0) == 1
sl = sl.replace(d0, d0 + "\n    uint32_t dslot = 0u; /* T2FUSE */")
# (ii) accumulate in NEW leg after dsym store (sb in hand from split_nc)
b = "            dsym[di++] = (uint8_t)((sb << 3) | (low & 7u));"
assert sl.count(b) == 1, ("S3-dsym", sl.count(b))
sl = sl.replace(b, b + "\n            bitc[dslot % 8u] += sb; /* T2FUSE */\n            dslot++;")
# (iii) delete T2 loop, keep distc check on dslot
c = ("    {\n        uint32_t slot = 0u;\n"
     "        for (t = start; t < end; t++) {\n"
     "            if (!toks[t].is_new)\n"
     "                continue;\n"
     "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);\n"
     "            slot++;\n        }\n"
     "        if (slot != distc)\n            return 0;\n    }")
assert sl.count(c) == 1, ("S3-T2", sl.count(c))
sl = sl.replace(c, "    if (dslot != distc) /* T2FUSE: check kept */\n        return 0;")
# (iv) old zero-site: laneb-only (bitc already accumulated)
e = ("    for (k = 0u; k < 8u; k++) {\n        bitc[k] = 0u;\n"
     "        laneb[k] = 0u;\n    }")
assert sl.count(e) == 1, ("S3-zero", sl.count(e))
sl = sl.replace(e, "    for (k = 0u; k < 8u; k++)\n        laneb[k] = 0u; /* T2FUSE: bitc kept */")
src = src[:j0] + sl + src[j1:]

# --- S6: u37_build slice ------------------------------------------------
m0 = src.rindex("static size_t lzmesh_u37_build(")
m1 = src.rindex("int lzmesh_u37_want(")
sl = src[m0:m1]
# find bitc decl in build (declare dslot beside it)
import re
mm = re.search(r"    unsigned bitc\[8\], laneb\[8\], k;", sl)
assert mm, "S6-bitcdecl"
sl = sl[:mm.end()] + "\n    uint32_t dslot = 0u; /* T2FUSE */" + sl[mm.end():]
# (i) hoist zero before T-loop (2-line anchor)
a6 = "    for (t = 0u; t < ntok; t++) {\n        uint32_t run = toks[t].litrun;"
assert sl.count(a6) == 1, ("S6-T", sl.count(a6))
sl = sl.replace(a6, "    for (k = 0u; k < 8u; k++)\n        bitc[k] = 0u; /* T2FUSE: hoisted zero */\n" + a6)
# (ii) NEW-leg accumulate
b6 = "            dsym[di++] = (uint8_t)((sb << 3) | (low & 7u));"
assert sl.count(b6) == 1, ("S6-dsym", sl.count(b6))
sl = sl.replace(b6, b6 + "\n            bitc[dslot % 8u] += sb; /* T2FUSE */\n            dslot++;")
# (iii) delete T2, keep check (goto-out variant)
c6 = ("        uint32_t slot = 0u;\n"
      "        for (t = 0u; t < ntok; t++) {\n"
      "            if (!toks[t].is_new)\n"
      "                continue;\n"
      "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);\n"
      "            slot++;\n        }\n"
      "        if (slot != distc)\n            goto out;")
assert sl.count(c6) == 1, ("S6-T2", sl.count(c6))
sl = sl.replace(c6, "        if (dslot != distc) /* T2FUSE: check kept */\n            goto out;")
# (iv) old zero-site laneb-only
e6 = ("    for (k = 0u; k < 8u; k++) {\n        bitc[k] = 0u;\n"
      "        laneb[k] = 0u;\n    }")
assert sl.count(e6) == 1, ("S6-zero", sl.count(e6))
sl = sl.replace(e6, "    for (k = 0u; k < 8u; k++)\n        laneb[k] = 0u; /* T2FUSE: bitc kept */")
src = src[:m0] + sl + src[m1:]

open(sys.argv[1], "w").write(src)
print("t2fuse patched OK")
