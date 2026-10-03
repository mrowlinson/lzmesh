#!/usr/bin/env python3
# autopsy_census.py — T2+S4 dynamic-cut census (R16 pricing autopsy).
# usage: cp enc_<stack|ship>.c OUT; ./autopsy_census.py OUT <stack|ship>; build loop; run; read R16A stderr.
# stack: counts DELETED work (T2 iters/NEW x S3,S6; S4 stock walk iters/NEW/sbb-stores + S4 entries).
# ship: counts ADDED work (fused accumulates x S3,S6; S4 memo entries + distc sum + stock-fallback entries).
import sys

path, mode = sys.argv[1], sys.argv[2]
assert mode in ("stack", "ship")
src = open(path).read()

h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long t2s3t,t2s3n,t2s6t,t2s6n,s4e,s4t,s4n,s4st;
  long fus3,fus6,s4m,s4md,s4s; } R16_A;
__attribute__((destructor)) static void r16a_dump(void) {
  fprintf(stderr,"R16A t2s3t=%ld t2s3n=%ld t2s6t=%ld t2s6n=%ld s4e=%ld s4t=%ld s4n=%ld s4st=%ld fus3=%ld fus6=%ld s4m=%ld s4md=%ld s4s=%ld\\n",
    R16_A.t2s3t,R16_A.t2s3n,R16_A.t2s6t,R16_A.t2s6n,R16_A.s4e,R16_A.s4t,R16_A.s4n,R16_A.s4st,R16_A.fus3,R16_A.fus6,R16_A.s4m,R16_A.s4md,R16_A.s4s);
}''')

if mode == "stack":
    # --- S3-T2 (h3_probe slice): iters + NEW -------------------------
    j0 = src.index("static int lzmesh_h3_probe(")
    j1 = src.index("static size_t p16_huf_measure(")
    sl = src[j0:j1]
    e = "        for (t = start; t < end; t++) {\n            if (!toks[t].is_new)"
    assert sl.count(e) == 1, ("S3T2hdr", sl.count(e))
    sl = sl.replace(e, "        for (t = start; t < end; t++) {\n            R16_A.t2s3t++;\n            if (!toks[t].is_new)")
    f = "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);"
    assert sl.count(f) == 1
    sl = sl.replace(f, f + "\n            R16_A.t2s3n++;")
    src = src[:j0] + sl + src[j1:]
    # --- S6-T2 (u37_build slice) --------------------------------------
    m0 = src.rindex("static size_t lzmesh_u37_build(")
    m1 = src.rindex("int lzmesh_u37_want(")
    sl = src[m0:m1]
    n = ("        for (t = 0u; t < ntok; t++) {\n"
         "            if (!toks[t].is_new)\n"
         "                continue;\n"
         "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);")
    assert sl.count(n) == 1, ("S6T2", sl.count(n))
    sl = sl.replace(n, "        for (t = 0u; t < ntok; t++) {\n"
         "            R16_A.t2s6t++;\n"
         "            if (!toks[t].is_new)\n"
         "                continue;\n"
         "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);\n"
         "            R16_A.t2s6n++;")
    src = src[:m0] + sl + src[m1:]
    # --- S4 stock walk (p16 slice): entries + iters + NEW + sbb -------
    p0 = src.index("static size_t p16_huf_measure(")
    p1 = src.index("static size_t lzmesh_h3_huf_block(")
    sl = src[p0:p1]
    w = "        for (t = start; t < end; t++) {\n            unsigned sb;"
    assert sl.count(w) == 1, ("S4hdr", sl.count(w))
    sl = sl.replace(w, "        R16_A.s4e++;\n" + w.replace("{", "{\n            R16_A.s4t++;", 1))
    sb = "            sb = lzmesh_u3_sb_of(toks[t].dist);"
    assert sl.count(sb) == 1
    sl = sl.replace(sb, sb + "\n            R16_A.s4n++;")
    st = "                ctx->sbb[slot] = (uint8_t)sb;"
    assert sl.count(st) == 1
    sl = sl.replace(st, st + "\n                R16_A.s4st++;")
    src = src[:p0] + sl + src[p1:]
else:
    # --- fused accumulates (both sites share the stmt; count per site) -
    j0 = src.index("static int lzmesh_h3_probe(")
    j1 = src.index("static size_t p16_huf_measure(")
    sl = src[j0:j1]
    f3 = "            bitc[dslot % 8u] += sb;"
    assert sl.count(f3) == 1, ("FUS3", sl.count(f3))
    sl = sl.replace(f3, f3 + "\n            R16_A.fus3++;")
    src = src[:j0] + sl + src[j1:]
    m0 = src.rindex("static size_t lzmesh_u37_build(")
    m1 = src.rindex("int lzmesh_u37_want(")
    sl = src[m0:m1]
    f6 = "            bitc[dslot % 8u] += sb;"
    assert sl.count(f6) == 1, ("FUS6", sl.count(f6))
    sl = sl.replace(f6, f6 + "\n            R16_A.fus6++;")
    src = src[:m0] + sl + src[m1:]
    # --- S4 memo vs stock entries + distc ------------------------------
    p0 = src.index("static size_t p16_huf_measure(")
    p1 = src.index("static size_t lzmesh_h3_huf_block(")
    sl = src[p0:p1]
    me = "    if (memo_bitc != NULL) {"
    assert sl.count(me) == 1, ("S4M", sl.count(me))
    sl = sl.replace(me, me + "\n        R16_A.s4m++; R16_A.s4md += (long)distc;")
    se = ("                ctx->sbb[j] = (uint8_t)(dsym[j] >> 3);\n"
          "        }\n    } else {")
    assert sl.count(se) == 1, ("S4S", sl.count(se))
    sl = sl.replace(se, se + "\n        R16_A.s4s++;")
    src = src[:p0] + sl + src[p1:]

open(path, "w").write(src)
print("autopsy census patched OK", mode)
