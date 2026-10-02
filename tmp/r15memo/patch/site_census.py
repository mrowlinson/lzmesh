#!/usr/bin/env python3
# site_census.py — T2 live-site census (S1-S6) + probe (start,end) log.
# usage: cp lzmesh_enc.c OUT; ./site_census.py OUT; build loop; run; read R15S stderr.
import sys

src = open(sys.argv[1]).read()

# --- global counters -------------------------------------------------
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long s1e,s1t,s1n,s2e,s3e,s3t,s3n,s4e,s5t,s6t,s6n,bld;
  long s3s[64],s3e2[64]; int s3x; } R15_S;
__attribute__((destructor)) static void r15s_dump(void) {
  int i;
  fprintf(stderr,"R15S bld=%ld s1e=%ld s1t=%ld s1n=%ld s2e=%ld s3e=%ld s3t=%ld s3n=%ld s4e=%ld s5t=%ld s6t=%ld s6n=%ld\\n",
    R15_S.bld,R15_S.s1e,R15_S.s1t,R15_S.s1n,R15_S.s2e,R15_S.s3e,R15_S.s3t,R15_S.s3n,R15_S.s4e,R15_S.s5t,R15_S.s6t,R15_S.s6n);
  for(i=0;i<R15_S.s3x;i++)
    fprintf(stderr,"R15S probe[%d] start=%ld end=%ld\\n",i,R15_S.s3s[i],R15_S.s3e2[i]);
}''')

# --- u37_build entry --------------------------------------------------
a = "                               int level) {\n    int32_t *head = NULL, *prev = NULL;"
assert src.count(a) == 1
src = src.replace(a, a + "\n    R15_S.bld++;")

# --- S1: f2_est_total slice -------------------------------------------
i0 = src.index("static size_t lzmesh_f2_est_total(")
i1 = src.index("static int lzmesh_g1_build(")
sl = src[i0:i1]
b = "    for (t = 0u; t < ntok; t++) {\n        if (!toks[t].is_new)"
assert sl.count(b) == 1, sl.count(b)
sl = sl.replace(b, "    for (t = 0u; t < ntok; t++) {\n        R15_S.s1t++;\n        if (!toks[t].is_new)")
c = "        bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);"
assert sl.count(c) == 1
sl = sl.replace(c, c + "\n        R15_S.s1n++;")
src = src[:i0] + sl + src[i1:]
d = "est_total = lzmesh_f2_est_total("
assert src.count(d) == 3, src.count(d)
src = src.replace(d, "R15_S.s1e++, est_total = lzmesh_f2_est_total(")

# --- S3: h3_probe slice ------------------------------------------------
j0 = src.index("static int lzmesh_h3_probe(")
j1 = src.index("static size_t p16_huf_measure(")
sl = src[j0:j1]
e = "        for (t = start; t < end; t++) {\n            if (!toks[t].is_new)"
assert sl.count(e) == 1, sl.count(e)
sl = sl.replace(e, "        for (t = start; t < end; t++) {\n            R15_S.s3t++;\n            if (!toks[t].is_new)")
f = "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);"
assert sl.count(f) == 1
sl = sl.replace(f, f + "\n            R15_S.s3n++;")
src = src[:j0] + sl + src[j1:]
g1 = "        int is_comp = lzmesh_h3_probe(src, toks, blks[i].start,"
assert src.count(g1) == 1
src = src.replace(g1, "        R15_S.s3e++; " + g1.replace("        int is_comp", "int is_comp")
    + " R15_S.s3s[R15_S.s3x]=blks[i].start;", 1) if False else src.replace(
    g1, "{ R15_S.s3e++; if (R15_S.s3x < 64) { R15_S.s3s[R15_S.s3x] = (long)blks[i].start; R15_S.s3e2[R15_S.s3x] = (long)blks[i].end; R15_S.s3x++; } }\n" + g1)
g2 = "                is_comp = lzmesh_h3_probe(src, toks, blks[i].start,"
assert src.count(g2) == 1
src = src.replace(g2, "{ R15_S.s3e++; if (R15_S.s3x < 64) { R15_S.s3s[R15_S.s3x] = (long)blks[i].start; R15_S.s3e2[R15_S.s3x] = (long)blks[i].end; R15_S.s3x++; } }\n" + g2)

# --- S4: measure call sites --------------------------------------------
h1 = "    size_t hsz = p16_huf_measure(lit, li, tok, ti, len, eni, dsym, di,"
assert src.count(h1) == 1, src.count(h1)
src = src.replace(h1, "    R15_S.s4e++; " + h1.strip()[:0] + h1.replace("    size_t hsz", "size_t hsz", 1) if False else "    R15_S.s4e++;\n" + h1)
h2 = "                size_t hsz = p16_huf_measure(lit, (size_t)litc, tok,"
assert src.count(h2) == 1
src = src.replace(h2, "                R15_S.s4e++;\n" + h2)

# --- S5: verify loop ----------------------------------------------------
k = "                        for (tt = blks[i].start; tt < blks[i].end;\n                             tt++) {"
assert src.count(k) == 1, src.count(k)
src = src.replace(k, k + "\n                            R15_S.s5t++;")

# --- S6 + S2: u37_build slice -------------------------------------------
m0 = src.rindex("static size_t lzmesh_u37_build(")
m1 = src.rindex("int lzmesh_u37_want(")
sl = src[m0:m1]
n = ("        for (t = 0u; t < ntok; t++) {\n"
     "            if (!toks[t].is_new)\n"
     "                continue;\n"
     "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);")
assert sl.count(n) == 1, sl.count(n)
sl = sl.replace(n, "        for (t = 0u; t < ntok; t++) {\n"
     "            R15_S.s6t++;\n"
     "            if (!toks[t].is_new)\n"
     "                continue;\n"
     "            bitc[slot % 8u] += lzmesh_u3_sb_of(toks[t].dist);\n"
     "            R15_S.s6n++;")
# S2 call sites inside slice (comma trick for expr stmts, stmt insert for decls)
assert sl.count("vw = lzmesh_g1_emit(") == 2, sl.count("vw = lzmesh_g1_emit(")
sl = sl.replace("vw = lzmesh_g1_emit(", "R15_S.s2e++, vw = lzmesh_g1_emit(")
assert sl.count("size_t w = lzmesh_g1_emit(") == 2
sl = sl.replace("size_t w = lzmesh_g1_emit(", "R15_S.s2e++;\n        size_t w = lzmesh_g1_emit(")
src = src[:m0] + sl + src[m1:]

open(sys.argv[1], "w").write(src)
print("site census patched OK")
