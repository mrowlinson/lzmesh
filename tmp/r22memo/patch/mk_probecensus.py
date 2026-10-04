#!/usr/bin/env python3
"""mk_probecensus.py: count h3_probe T-loop guard fires + denominators.

Usage: mk_probecensus.py <portdir> <outdir>
Writes <outdir>/lzmesh_enc_probe.c. Counters via destructor to stderr:
PROBE new <n> calls <n> g_sb28 <n> g_dist0 <n> g_suf <n>
"""
import sys

portdir, outdir = sys.argv[1], sys.argv[2]
src = open(f"{portdir}/src/lzmesh_enc.c").read()

prelude = r'''
/* PROBE census prelude (bed-only, never merged). */
#include <stdio.h>
static unsigned long pr_new, pr_calls, pr_sb28, pr_dist0, pr_suf;
static unsigned long b6_new, b6_calls, b6_sb28, b6_suf, b6_dist0;
__attribute__((destructor)) static void pr_dump(void){
    fprintf(stderr,"PROBE new=%lu calls=%lu g_sb28=%lu g_dist0=%lu g_suf=%lu\n",
        pr_new,pr_calls,pr_sb28,pr_dist0,pr_suf);
    fprintf(stderr,"BUILD6 new=%lu calls=%lu g_sb28=%lu g_suf=%lu g_dist0=%lu\n",
        b6_new,b6_calls,b6_sb28,b6_suf,b6_dist0);
}
'''

# hook h3_probe entry: count calls (match its definition line)
old_def = "static int lzmesh_h3_probe(const uint8_t *src,"
assert src.count(old_def) == 1
# find opening brace of the definition: first '{' after it (def spans lines)
i = src.index(old_def)
j = src.index("{", i)
src = src[:j+1] + "\n    pr_calls++;" + src[j+1:]

# hook NEW-leg entry: count nw tokens (match 'if (nw) {' inside h3_probe region only:
# use the unique context 'unsigned sb, low;\n            uint32_t suf;')
old_nw = "        if (nw) {\n            unsigned sb, low;"
assert src.count(old_nw) == 1
src = src.replace(old_nw, "        if (nw) {\n            pr_new++;\n            unsigned sb, low;", 1)

# hook guards (unique strings)
old_g1 = "            if (sb > 28u || dist == 0u)\n                return 0;"
assert src.count(old_g1) == 1
src = src.replace(old_g1,
    "            if (sb > 28u) { pr_sb28++; return 0; }\n"
    "            if (dist == 0u) { pr_dist0++; return 0; }\n", 1)
old_g2 = "            if (sb < 31u && suf >= (1u << sb))\n                return 0;"
assert src.count(old_g2) == 1
src = src.replace(old_g2,
    "            if (sb < 31u && suf >= (1u << sb)) { pr_suf++; return 0; }\n", 1)

# S6 copy in u37_build (goto-out form; note: no sb<31 short-circuit, equivalent)
old_b6 = ("static size_t lzmesh_u37_build(const uint8_t *src, size_t size,")
assert src.count(old_b6) == 2  # prototype + definition
i6 = src.rindex(old_b6)  # definition is the later one
j6 = src.index("{", i6)
src = src[:j6+1] + "\n    b6_calls++;" + src[j6+1:]
old_b6nw = "        if (toks[t].is_new) {\n            unsigned sb, low;"
assert src.count(old_b6nw) == 1
src = src.replace(old_b6nw,
    "        if (toks[t].is_new) {\n            b6_new++;\n            unsigned sb, low;", 1)
old_b6g = ("            if (sb > 28u || suf >= (sb >= 31u ? 0xFFFFFFFFu : (1u << sb))\n"
           "                || toks[t].dist == 0u)\n"
           "                goto out;")
assert src.count(old_b6g) == 1
src = src.replace(old_b6g,
    "            if (sb > 28u) { b6_sb28++; goto out; }\n"
    "            if (suf >= (sb >= 31u ? 0xFFFFFFFFu : (1u << sb))) { b6_suf++; goto out; }\n"
    "            if (toks[t].dist == 0u) { b6_dist0++; goto out; }\n", 1)

# NOTE: splitting `sb>28 || dist==0` into two ifs changes short-circuit shape
# but NOT semantics (both arms return 0; no side effects between). bytes must
# still verify EXACT (done by caller over 12 recon cases + battery DETERM).

lines = src.split("\n")
ins = 0
for i, ln in enumerate(lines):
    if ln.startswith("#include"):
        ins = i + 1
lines.insert(ins, prelude)
open(f"{outdir}/lzmesh_enc_probe.c", "w").write("\n".join(lines))
print("instrumented h3_probe guards")
