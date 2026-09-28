#!/usr/bin/env python3
"""Insert P8 probe counters into probebuild lzmesh_enc.c (scratch only)."""
import sys
p = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-p8-w7remeasure/tmp/p8-w7remeasure/probebuild/src/lzmesh_enc.c"
s = open(p).read()
edits = [
    # raw entry counters
    ("int lzmesh_u12_period(const uint8_t *src, size_t size) {\n    unsigned p;",
     "int lzmesh_u12_period(const uint8_t *src, size_t size) {\n    lzmesh_p8prb_c.raw12++;\n    unsigned p;"),
    ("int lzmesh_u18_period(const uint8_t *src, size_t size) {\n    unsigned p;",
     "int lzmesh_u18_period(const uint8_t *src, size_t size) {\n    lzmesh_p8prb_c.raw18++;\n    unsigned p;"),
    ("unsigned lzmesh_u19_runs(const uint8_t *src, size_t size, unsigned *minr) {\n    unsigned k, cur, mn;",
     "unsigned lzmesh_u19_runs(const uint8_t *src, size_t size, unsigned *minr) {\n    lzmesh_p8prb_c.rawruns++;\n    unsigned k, cur, mn;"),
    ("int lzmesh_u19_gate(const uint8_t *src, size_t size, unsigned *k,\n                    unsigned *mn) {\n    unsigned kk, cur, m;",
     "int lzmesh_u19_gate(const uint8_t *src, size_t size, unsigned *k,\n                    unsigned *mn) {\n    lzmesh_p8prb_c.rawgate++;\n    unsigned kk, cur, m;"),
    ("static int lzmesh_u37_owned_stock(const uint8_t *src, size_t size) {",
     "static int lzmesh_u37_owned_stock(const uint8_t *src, size_t size) {\n    lzmesh_p8prb_c.ostock++;"),
    ("static int lzmesh_u37_owned_fast(const uint8_t *src, size_t size) {",
     "static int lzmesh_u37_owned_fast(const uint8_t *src, size_t size) {\n    lzmesh_p8prb_c.ofast++;"),
    # wrapper calls
    ("static int lzmesh_p7w7_u12(const uint8_t *src, size_t size) {\n    if (!lzmesh_p7w7_fast())",
     "static int lzmesh_p7w7_u12(const uint8_t *src, size_t size) {\n    lzmesh_p8prb_c.w12++;\n    if (!lzmesh_p7w7_fast())"),
    ("static int lzmesh_p7w7_u18(const uint8_t *src, size_t size) {\n    if (!lzmesh_p7w7_fast())",
     "static int lzmesh_p7w7_u18(const uint8_t *src, size_t size) {\n    lzmesh_p8prb_c.w18++;\n    if (!lzmesh_p7w7_fast())"),
    ("static unsigned lzmesh_p7w7_runs(const uint8_t *src, size_t size,\n                                 unsigned *minr) {\n    unsigned k, mn;",
     "static unsigned lzmesh_p7w7_runs(const uint8_t *src, size_t size,\n                                 unsigned *minr) {\n    unsigned k, mn;\n    lzmesh_p8prb_c.wr++;"),
    ("static int lzmesh_p7w7_gate(const uint8_t *src, size_t size, unsigned *k,\n                            unsigned *mn) {\n    unsigned kk, mm;",
     "static int lzmesh_p7w7_gate(const uint8_t *src, size_t size, unsigned *k,\n                            unsigned *mn) {\n    unsigned kk, mm;\n    lzmesh_p8prb_c.wg++;"),
    ("static int lzmesh_p7w7_owned(const uint8_t *src, size_t size) {\n    int v;",
     "static int lzmesh_p7w7_owned(const uint8_t *src, size_t size) {\n    int v;\n    lzmesh_p8prb_c.wo++;"),
    # hits
    ("&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_P12) != 0u)\n        return lzmesh_p7w7_p12;",
     "&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_P12) != 0u) {\n        lzmesh_p8prb_c.h12++;\n        return lzmesh_p7w7_p12;\n    }"),
    ("&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_P18) != 0u)\n        return lzmesh_p7w7_p18;",
     "&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_P18) != 0u) {\n        lzmesh_p8prb_c.h18++;\n        return lzmesh_p7w7_p18;\n    }"),
    ("&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_RUNS) != 0u) {\n        if (minr != NULL)",
     "&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_RUNS) != 0u) {\n        lzmesh_p8prb_c.hr++;\n        if (minr != NULL)"),
    ("&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_RUNS) != 0u) {\n        if (lzmesh_p7w7_k >= 2u",
     "&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_RUNS) != 0u) {\n        lzmesh_p8prb_c.dg++;\n        if (lzmesh_p7w7_k >= 2u"),
    ("&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_OWNED) != 0u)\n        return lzmesh_p7w7_owned_v;",
     "&& (lzmesh_p7w7_have & LZMESH_P7W7_HAVE_OWNED) != 0u) {\n        lzmesh_p8prb_c.ho++;\n        return lzmesh_p7w7_owned_v;\n    }"),
    # misses
    ("    lzmesh_p7w7_key_fill(src, size);\n    lzmesh_p7w7_p12 =",
     "    lzmesh_p8prb_c.m12++;\n    lzmesh_p7w7_key_fill(src, size);\n    lzmesh_p7w7_p12 ="),
    ("    lzmesh_p7w7_key_fill(src, size);\n    lzmesh_p7w7_p18 =",
     "    lzmesh_p8prb_c.m18++;\n    lzmesh_p7w7_key_fill(src, size);\n    lzmesh_p7w7_p18 ="),
    ("    k = lzmesh_u19_runs(src, size, &mn);",
     "    lzmesh_p8prb_c.mr++;\n    k = lzmesh_u19_runs(src, size, &mn);"),
    ("    g = lzmesh_u19_gate(src, size, &kk, &mm);",
     "    lzmesh_p8prb_c.mg++;\n    g = lzmesh_u19_gate(src, size, &kk, &mm);"),
    ("    v = lzmesh_u37_owned_fast(src, size);",
     "    lzmesh_p8prb_c.mo++;\n    v = lzmesh_u37_owned_fast(src, size);"),
]
for i, (old, new) in enumerate(edits):
    n = s.count(old)
    assert n == 1, f"edit {i}: count={n} :: {old[:70]!r}"
    s = s.replace(old, new)
open(p, "w").write(s)
print(f"PROBE-PATCH-OK {len(edits)} edits")
