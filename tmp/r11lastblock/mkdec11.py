#!/usr/bin/env python3
# mkdec11.py -- generate dec_census11.c (counter-instrumented COPY of
# port/src/lzmesh_dec.c @tip) + build census11_cli. Copy-only; port/ untouched.
# Byte-gate: census11_cli stdout == port_cli dec stdout (exact cap).
# R11 scope: room==ds last-block generic census (entries by room class,
# guard-fail clauses, per-path take buckets = Q2(b), cap-exit sites).
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "port", "src", "lzmesh_dec.c")
DST = os.path.join(HERE, "dec_census11.c")
MAIN = os.path.join(HERE, "census11_cli.c")
BIN = os.path.join(HERE, "census11_cli")

HDR = '''#include <stdio.h>
/* R11LASTBLOCK census counters (copy-only). F = fast, GEQ = generic room==ds. */
static unsigned long long R11_ENTER = 0, R11_GT = 0, R11_EQ = 0, R11_LT = 0;
static unsigned long long R11_EQ_DS_SUM = 0;
static unsigned long long R11_F_TOKMODE = 0, R11_F_TOKP = 0, R11_F_LITMODE = 0;
static unsigned long long R11_F_LITP = 0, R11_F_DISTMODE = 0, R11_F_DISTP = 0;
static unsigned long long R11_F_LANES = 0, R11_F_ROOM = 0;
static unsigned long long R11_FAST_ENTER = 0, R11_GEN_ENTER = 0;
static unsigned long long R11_TOK_F = 0, R11_TOK_G = 0, R11_TOK_GEQ = 0;
static unsigned long long R11_CAP_L1 = 0, R11_CAP_L2 = 0;
static unsigned long long R11_CAP_M1 = 0, R11_CAP_M2 = 0;
static unsigned long long R11_CAP_L1_EQ = 0, R11_CAP_L2_EQ = 0;
static unsigned long long R11_CAP_M1_EQ = 0, R11_CAP_M2_EQ = 0;
static unsigned long long R11_END_F = 0, R11_END_GEQ = 0, R11_END_GOTHER = 0;
static unsigned long long R11_REP_F = 0, R11_NEW_F = 0;
static unsigned long long R11_REP_GEQ = 0, R11_NEW_GEQ = 0;
static unsigned long long R11_MT_F[6] = {0,0,0,0,0,0};
static unsigned long long R11_MT_FDGE[6] = {0,0,0,0,0,0};
static unsigned long long R11_MT_GEQ[6] = {0,0,0,0,0,0};
static unsigned long long R11_MT_GEQDGE[6] = {0,0,0,0,0,0};
static int R11_G_IS_EQ = 0;
static int R11_PATH = 0;
static void r11_bkt(unsigned long long nn, int dge, int geq) {
    unsigned bi = (nn == 0) ? 0 : ((nn <= 3) ? 1 : ((nn <= 8) ? 2 : ((nn <= 16) ? 3 : ((nn <= 31) ? 4 : 5))));
    if (geq < 0) { R11_MT_F[bi]++; if (dge) { R11_MT_FDGE[bi]++; } }
    else if (geq > 0) { R11_MT_GEQ[bi]++; if (dge) { R11_MT_GEQDGE[bi]++; } }
}
void r11_dump(void) {
    int i;
    fprintf(stderr,
        "ENTER=%llu GT=%llu EQ=%llu LT=%llu EQ_DS_SUM=%llu\\n"
        "GFAIL_TOKMODE=%llu TOKP=%llu LITMODE=%llu LITP=%llu DISTMODE=%llu DISTP=%llu LANES=%llu ROOM=%llu\\n"
        "FAST_ENTER=%llu GEN_ENTER=%llu TOK_F=%llu TOK_G=%llu TOK_GEQ=%llu\\n"
        "CAP_L1=%llu L2=%llu M1=%llu M2=%llu CAPEQ_L1=%llu L2=%llu M1=%llu M2=%llu\\n"
        "END_F=%llu END_GEQ=%llu END_GOTHER=%llu\\n"
        "REP_F=%llu NEW_F=%llu REP_GEQ=%llu NEW_GEQ=%llu\\n",
        R11_ENTER, R11_GT, R11_EQ, R11_LT, R11_EQ_DS_SUM,
        R11_F_TOKMODE, R11_F_TOKP, R11_F_LITMODE, R11_F_LITP, R11_F_DISTMODE, R11_F_DISTP, R11_F_LANES, R11_F_ROOM,
        R11_FAST_ENTER, R11_GEN_ENTER, R11_TOK_F, R11_TOK_G, R11_TOK_GEQ,
        R11_CAP_L1, R11_CAP_L2, R11_CAP_M1, R11_CAP_M2, R11_CAP_L1_EQ, R11_CAP_L2_EQ, R11_CAP_M1_EQ, R11_CAP_M2_EQ,
        R11_END_F, R11_END_GEQ, R11_END_GOTHER,
        R11_REP_F, R11_NEW_F, R11_REP_GEQ, R11_NEW_GEQ);
    fprintf(stderr, "MT_F=");
    for (i = 0; i < 6; i++) { fprintf(stderr, "%s%llu", i ? "/" : "", R11_MT_F[i]); }
    fprintf(stderr, "\\nMT_FDGE=");
    for (i = 0; i < 6; i++) { fprintf(stderr, "%s%llu", i ? "/" : "", R11_MT_FDGE[i]); }
    fprintf(stderr, "\\nMT_GEQ=");
    for (i = 0; i < 6; i++) { fprintf(stderr, "%s%llu", i ? "/" : "", R11_MT_GEQ[i]); }
    fprintf(stderr, "\\nMT_GEQDGE=");
    for (i = 0; i < 6; i++) { fprintf(stderr, "%s%llu", i ? "/" : "", R11_MT_GEQDGE[i]); }
    fprintf(stderr, "\\n");
}
'''

MAIN_SRC = '''#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
void r11_dump(void);
int main(int argc, char **argv) {
    FILE *f;
    uint8_t *blob = NULL, *dst = NULL;
    size_t cap = 0, n = 0, got = 0, w = 0;
    if (argc != 4) {
        fprintf(stderr, "usage: census11_cli <blob> <cap> <out>\\n");
        return 2;
    }
    cap = (size_t)strtoull(argv[2], NULL, 10);
    f = fopen(argv[1], "rb");
    if (f == NULL) { return 2; }
    fseek(f, 0, SEEK_END);
    n = (size_t)ftell(f);
    fseek(f, 0, SEEK_SET);
    blob = (uint8_t *)malloc(n > 0 ? n : 1);
    dst = (uint8_t *)malloc(cap > 0 ? cap : 1);
    if (blob == NULL || dst == NULL) { return 2; }
    got = fread(blob, 1, n, f);
    fclose(f);
    if (got != n) { return 2; }
    w = lzmesh_decode(dst, cap, blob, n, NULL);
    f = fopen(argv[3], "wb");
    if (f == NULL) { return 2; }
    if (w > 0) {
        if (fwrite(dst, 1, w, f) != w) { fclose(f); return 2; }
    }
    fclose(f);
    fprintf(stderr, "WROTE=%lu\\n", (unsigned long)w);
    r11_dump();
    return 0;
}
'''

# (anchor, replacement, expected_count)
PATCHES = [
    ('#include "lzmesh.h"',
     '#include "lzmesh.h"\n' + HDR, 1),
    # replay entry: room class + failing-clause census (all-clause count)
    ('    if (tok_mode != (uint32_t)1 && tok_p != NULL &&',
     '    R11_ENTER++;\n'
     '    if (room > (size_t)ds) { R11_GT++; } else if (room == (size_t)ds) { R11_EQ++; R11_EQ_DS_SUM += ds; } else { R11_LT++; }\n'
     '    R11_F_TOKMODE += (tok_mode == (uint32_t)1) ? 1 : 0;\n'
     '    R11_F_TOKP += (tok_mode != (uint32_t)1 && tok_p == NULL) ? 1 : 0;\n'
     '    R11_F_LITMODE += (lit_mode == (uint32_t)1) ? 1 : 0;\n'
     '    R11_F_LITP += (lit_mode != (uint32_t)1 && lit_p == NULL) ? 1 : 0;\n'
     '    R11_F_DISTMODE += (dist_mode == (uint32_t)1) ? 1 : 0;\n'
     '    R11_F_DISTP += (dist_mode != (uint32_t)1 && dist_p == NULL) ? 1 : 0;\n'
     '    R11_F_LANES += (lanes == NULL) ? 1 : 0;\n'
     '    R11_F_ROOM += (room <= (size_t)ds) ? 1 : 0;\n'
     '    if (tok_mode != (uint32_t)1 && tok_p != NULL &&', 1),
    # fast loop entry + per-token
    ('        for (ti = 0; ti < ss[0].n; ti++) {\n            uint8_t t;',
     '        R11_FAST_ENTER++;\n        R11_PATH = 0;\n        for (ti = 0; ti < ss[0].n; ti++) {\n            R11_TOK_F++;\n            uint8_t t;', 1),
    # generic loop entry + per-token (+EQ split)
    ('    } else {\n    for (ti = 0; ti < ss[0].n; ti++) {',
     '    } else {\n    R11_GEN_ENTER++;\n    R11_G_IS_EQ = (room == (size_t)ds) ? 1 : 0;\n    R11_PATH = R11_G_IS_EQ ? 1 : 2;\n    for (ti = 0; ti < ss[0].n; ti++) {\n        R11_TOK_G++;\n        if (R11_G_IS_EQ != 0) { R11_TOK_GEQ++; }', 1),
    # lit cap1 (anchored via preceding C18 FAIL)
    ('            return LZ_U3_FAIL; /* overruns lit stream: C18-class */\n        }\n        if (wblk >= room) {',
     '            return LZ_U3_FAIL; /* overruns lit stream: C18-class */\n        }\n'
     '        R11_CAP_L1 += (wblk >= room) ? 1 : 0;\n'
     '        if (R11_G_IS_EQ != 0) { R11_CAP_L1_EQ += (wblk >= room) ? 1 : 0; }\n'
     '        if (wblk >= room) {', 1),
    # lit cap2
    ('        if (take > room - wblk) {\n            size_t nn = room - wblk;',
     '        R11_CAP_L2 += (take > room - wblk) ? 1 : 0;\n'
     '        if (R11_G_IS_EQ != 0) { R11_CAP_L2_EQ += (take > room - wblk) ? 1 : 0; }\n'
     '        if (take > room - wblk) {\n            size_t nn = room - wblk;', 1),
    # match cap1 (anchored via term-clamp)
    ('        take = (size_t)mlen;\n        if (take > (size_t)ds - wblk) {\n            take = (size_t)ds - wblk;\n        }\n        if (wblk >= room) {',
     '        take = (size_t)mlen;\n        if (take > (size_t)ds - wblk) {\n            take = (size_t)ds - wblk;\n        }\n'
     '        R11_CAP_M1 += (wblk >= room) ? 1 : 0;\n'
     '        if (R11_G_IS_EQ != 0) { R11_CAP_M1_EQ += (wblk >= room) ? 1 : 0; }\n'
     '        if (wblk >= room) {', 1),
    # match cap2
    ('        if (take > room - wblk) {\n            take = room - wblk;',
     '        R11_CAP_M2 += (take > room - wblk) ? 1 : 0;\n'
     '        if (R11_G_IS_EQ != 0) { R11_CAP_M2_EQ += (take > room - wblk) ? 1 : 0; }\n'
     '        if (take > room - wblk) {\n            take = room - wblk;', 1),
    # fast rep/new (v2 sel leg)
    ('            if (sel <= (uint32_t)3) {\n                if (sel == (uint32_t)0) {',
     '            R11_REP_F += (sel <= (uint32_t)3) ? 1 : 0;\n'
     '            R11_NEW_F += (sel <= (uint32_t)3) ? 0 : 1;\n'
     '            if (sel <= (uint32_t)3) {\n                if (sel == (uint32_t)0) {', 1),
    # generic rep/new (+GEQ split)
    ('        if (sel <= (uint32_t)3) {\n            d = recent[sel];',
     '        if (R11_G_IS_EQ != 0) { R11_REP_GEQ += (sel <= (uint32_t)3) ? 1 : 0; R11_NEW_GEQ += (sel <= (uint32_t)3) ? 0 : 1; }\n'
     '        if (sel <= (uint32_t)3) {\n            d = recent[sel];', 1),
    # fast match buckets (v2 d>=take dispatch; take/d in scope)
    ('            if ((size_t)d >= take) {',
     '            r11_bkt((unsigned long long)take, ((size_t)d >= take) ? 1 : 0, -1);\n'
     '            if ((size_t)d >= take) {', 1),
    # generic match buckets
    ('        if (take != (size_t)0 && (size_t)d >= take) {',
     '        r11_bkt((unsigned long long)take, (take != (size_t)0 && (size_t)d >= take) ? 1 : 0, (R11_G_IS_EQ != 0) ? 1 : 0);\n'
     '        if (take != (size_t)0 && (size_t)d >= take) {', 1),
    # end-check reach by path
    ('    /* End checks C17..C21 in numeric order after full replay. */',
     '    if (R11_PATH == 0) { R11_END_F++; } else if (R11_PATH == 1) { R11_END_GEQ++; } else { R11_END_GOTHER++; }\n'
     '    /* End checks C17..C21 in numeric order after full replay. */', 1),
]


def main():
    with open(SRC, "r") as f:
        src = f.read()
    for anchor, repl, want in PATCHES:
        got = src.count(anchor)
        if got != want:
            print("ANCHOR %r: want %d got %d" % (anchor[:60], want, got))
            return 1
        src = src.replace(anchor, repl)
    with open(DST, "w") as f:
        f.write(src)
    with open(MAIN, "w") as f:
        f.write(MAIN_SRC)
    cc = os.environ.get("CC", "cc")
    inc = os.path.join(ROOT, "port", "include")
    enc = os.path.join(ROOT, "port", "src", "lzmesh_enc.c")
    r = subprocess.run([cc, "-O2", "-std=c11", "-Wall", "-Wextra", "-I" + inc,
                        "-o", BIN, DST, MAIN, enc])
    if r.returncode != 0:
        return r.returncode
    print("built %s" % BIN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
