#!/usr/bin/env python3
# mkdec11.py -- generate dec_census11.c (counter-instrumented COPY of
# dec-base.c 5fa2dea5, pre-patch; take VALUES are patch-invariant, bytes
# IDENT) + build census11_cli. Copy-only; port/ untouched.
# Byte-gate: census11_cli stdout == port_cli stdout (same cap).
# R11 scope: Q-r10-textdec-2 NEED-(b): per-PATH match-take distribution
# (fast-vs-generic incl. cap-hit leg) on exact-cap + n+1024.
# FAIL legs uncounted (valid blobs never fail; WROTE==n gate).
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SRC = os.environ.get("DEC_SRC", os.path.join(ROOT, "port", "src",
                                             "lzmesh_dec.c"))
DST = os.path.join(HERE, "dec_census11.c")
MAIN = os.path.join(HERE, "census11_cli.c")
BIN = os.path.join(HERE, "census11_cli")

HDR = '''#include <stdio.h>
/* R10TEXTDEC census counters (copy-only). F = fast loop, G = generic. */
static unsigned long long R10C_FAST_ENTER = 0, R10C_GEN_ENTER = 0;
static unsigned long long R10C_TOK_F = 0, R10C_TOK_G = 0;
static unsigned long long R10C_TOK_FILL = 0, R10C_TOK_PTR = 0, R10C_TOK_SLOW = 0;
static unsigned long long R10C_LIT_SHORT_F = 0, R10C_LIT_ESC_F = 0;
static unsigned long long R10C_RUN0 = 0, R10C_RUN1 = 0, R10C_RUN2 = 0, R10C_RUN3 = 0;
static unsigned long long R10C_RUN47 = 0, R10C_RUN831 = 0, R10C_RUN32 = 0;
static unsigned long long R10C_LITCLAMP_F = 0;
static unsigned long long R10C_LIT_T3 = 0, R10C_LIT_MEMCPY = 0;
static unsigned long long R10C_REP_F = 0, R10C_NEW_F = 0;
static unsigned long long R10C_REPSEL_F[4] = {0,0,0,0};
static unsigned long long R10C_SB_F[32] = {0};
static unsigned long long R10C_SSH0SB8_F = 0, R10C_U64_F = 0, R10C_SBFETCH_F = 0;
static unsigned long long R10C_MLSHORT_F = 0, R10C_MLESC_F = 0;
static unsigned long long R10C_MCLAMP_F = 0;
static unsigned long long R10C_MT_B[6] = {0,0,0,0,0,0};
static unsigned long long R10C_MT_DGE_B[6] = {0,0,0,0,0,0};
static unsigned long long R10C_MC_F = 0;
static unsigned long long R10C_RREP_F = 0, R10C_RPUSH_F = 0;
/* R11MEMO add: generic-path match-take buckets + cap legs. */
static unsigned long long R11C_MT_G_B[6] = {0,0,0,0,0,0};
static unsigned long long R11C_MT_G_DGE_B[6] = {0,0,0,0,0,0};
static unsigned long long R11C_MCLAMP_G = 0, R11C_MC_G = 0;
static unsigned long long R11C_CAP_G_HIT = 0, R11C_CAP_G_TAKE = 0;
static unsigned long long R11C_CAP_G_ROOM = 0;
static unsigned long long R11C_CAP_G_LIT = 0, R11C_CAP_G_LITNN = 0;
static unsigned long long R11C_CAP_G_ROOMLIT = 0, R11C_CAP_G_ROOMMATCH = 0;
static void r10c_mtbkt(unsigned long long nn, int dge) {
    unsigned bi = (nn == 0) ? 0 : ((nn <= 3) ? 1 : ((nn <= 8) ? 2 : ((nn <= 16) ? 3 : ((nn <= 31) ? 4 : 5))));
    R10C_MT_B[bi]++;
    if (dge) { R10C_MT_DGE_B[bi]++; }
}
static void r11c_mtbkt_g(unsigned long long nn, int dge) {
    unsigned bi = (nn == 0) ? 0 : ((nn <= 3) ? 1 : ((nn <= 8) ? 2 : ((nn <= 16) ? 3 : ((nn <= 31) ? 4 : 5))));
    R11C_MT_G_B[bi]++;
    if (dge) { R11C_MT_G_DGE_B[bi]++; }
}
void r10c_dump(void) {
    int i;
    fprintf(stderr,
        "FAST_ENTER=%llu GEN_ENTER=%llu TOK_F=%llu TOK_G=%llu\\n"
        "TOK_FILL=%llu TOK_PTR=%llu TOK_SLOW=%llu\\n"
        "LIT_SHORT_F=%llu LIT_ESC_F=%llu RUN=%llu/%llu/%llu/%llu/%llu/%llu/%llu\\n"
        "LITCLAMP_F=%llu LIT_T3=%llu LIT_MEMCPY=%llu\\n"
        "REP_F=%llu NEW_F=%llu REPSEL_F=%llu/%llu/%llu/%llu\\n"
        "SSH0SB8_F=%llu U64_F=%llu SBFETCH_F=%llu\\n"
        "MLSHORT_F=%llu MLESC_F=%llu MCLAMP_F=%llu\\n"
        "MT_B=%llu/%llu/%llu/%llu/%llu/%llu\\n"
        "MT_DGE_B=%llu/%llu/%llu/%llu/%llu/%llu\\n"
        "MC_F=%llu RREP_F=%llu RPUSH_F=%llu\\n",
        R10C_FAST_ENTER, R10C_GEN_ENTER, R10C_TOK_F, R10C_TOK_G,
        R10C_TOK_FILL, R10C_TOK_PTR, R10C_TOK_SLOW,
        R10C_LIT_SHORT_F, R10C_LIT_ESC_F, R10C_RUN0, R10C_RUN1, R10C_RUN2, R10C_RUN3,
        R10C_RUN47, R10C_RUN831, R10C_RUN32,
        R10C_LITCLAMP_F, R10C_LIT_T3, R10C_LIT_MEMCPY,
        R10C_REP_F, R10C_NEW_F, R10C_REPSEL_F[0], R10C_REPSEL_F[1], R10C_REPSEL_F[2], R10C_REPSEL_F[3],
        R10C_SSH0SB8_F, R10C_U64_F, R10C_SBFETCH_F,
        R10C_MLSHORT_F, R10C_MLESC_F, R10C_MCLAMP_F,
        R10C_MT_B[0], R10C_MT_B[1], R10C_MT_B[2], R10C_MT_B[3], R10C_MT_B[4], R10C_MT_B[5],
        R10C_MT_DGE_B[0], R10C_MT_DGE_B[1], R10C_MT_DGE_B[2], R10C_MT_DGE_B[3], R10C_MT_DGE_B[4], R10C_MT_DGE_B[5],
        R10C_MC_F, R10C_RREP_F, R10C_RPUSH_F);
    fprintf(stderr, "SB_F=");
    for (i = 0; i < 32; i++) { fprintf(stderr, "%s%llu", i ? "/" : "", R10C_SB_F[i]); }
    fprintf(stderr, "\\n");
}
void r11c_dump(void) {
    fprintf(stderr,
        "MT_G_B=%llu/%llu/%llu/%llu/%llu/%llu\\n"
        "MT_G_DGE_B=%llu/%llu/%llu/%llu/%llu/%llu\\n"
        "MCLAMP_G=%llu MC_G=%llu CAP_G_HIT=%llu CAP_G_TAKE=%llu CAP_G_ROOM=%llu\\n"
        "CAP_G_LIT=%llu CAP_G_LITNN=%llu CAP_G_ROOMLIT=%llu CAP_G_ROOMMATCH=%llu\\n",
        R11C_MT_G_B[0], R11C_MT_G_B[1], R11C_MT_G_B[2], R11C_MT_G_B[3], R11C_MT_G_B[4], R11C_MT_G_B[5],
        R11C_MT_G_DGE_B[0], R11C_MT_G_DGE_B[1], R11C_MT_G_DGE_B[2], R11C_MT_G_DGE_B[3], R11C_MT_G_DGE_B[4], R11C_MT_G_DGE_B[5],
        R11C_MCLAMP_G, R11C_MC_G, R11C_CAP_G_HIT, R11C_CAP_G_TAKE, R11C_CAP_G_ROOM,
        R11C_CAP_G_LIT, R11C_CAP_G_LITNN, R11C_CAP_G_ROOMLIT, R11C_CAP_G_ROOMMATCH);
}
'''

MAIN_SRC = '''#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
void r10c_dump(void);
void r11c_dump(void);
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
    r10c_dump();
    r11c_dump();
    return 0;
}
'''

# (anchor, replacement, expected_count)
PATCHES = [
    ('#include "lzmesh.h"',
     '#include "lzmesh.h"\n' + HDR, 1),
    # loop entries: fast (8sp for, guarded) vs generic (4sp for, else leg)
    ('        lanes != NULL && room > (size_t)ds) {\n        for (ti = 0; ti < ss[0].n; ti++) {',
     '        lanes != NULL && room > (size_t)ds) {\n        R10C_FAST_ENTER++;\n        for (ti = 0; ti < ss[0].n; ti++) {\n            R10C_TOK_F++;', 1),
    ('    } else {\n    for (ti = 0; ti < ss[0].n; ti++) {',
     '    } else {\n    R10C_GEN_ENTER++;\n    for (ti = 0; ti < ss[0].n; ti++) {\n        R10C_TOK_G++;', 1),
    # tok legs (12sp tok_p line shared by both loops)
    ('            t = tok_p[ti];',
     '            t = tok_p[ti];\n            R10C_TOK_PTR++;', 2),
    ('            t = tok_fill;',
     '            t = tok_fill;\n            R10C_TOK_FILL++;', 1),
    ('        } else if (lz_u3_ss_byte(&ss[0], ti, &t) != LZ_U3_OK) {',
     '        R10C_TOK_SLOW++;\n        } else if (lz_u3_ss_byte(&ss[0], ti, &t) != LZ_U3_OK) {', 1),
    # lit-len short/escape (fast 12sp)
    ('            if (lit_f != (uint32_t)3) {',
     '            R10C_LIT_SHORT_F += (lit_f != (uint32_t)3) ? 1 : 0;\n            if (lit_f != (uint32_t)3) {', 1),
    ('                lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);',
     '                lok = lz_u3_lit_run(lit_f, &ss[1], &len_used, &run);\n                R10C_LIT_ESC_F++;', 1),
    # run hist (fast 12sp take=run)
    ('            take = (size_t)run;',
     '            take = (size_t)run;\n            if (run == (uint32_t)0) { R10C_RUN0++; }\n            else if (run == (uint32_t)1) { R10C_RUN1++; }\n            else if (run == (uint32_t)2) { R10C_RUN2++; }\n            else if (run == (uint32_t)3) { R10C_RUN3++; }\n            else if (run <= (uint32_t)7) { R10C_RUN47++; }\n            else if (run <= (uint32_t)31) { R10C_RUN831++; }\n            else { R10C_RUN32++; }', 1),
    # lit clamp trip + lit inline/memcpy split (fast-only take<=3)
    ('            if (take > (size_t)ds - wblk) {\n                take = (size_t)ds - wblk;\n            }\n            if (lit_used > lit_n ||',
     '            R10C_LITCLAMP_F += (take > (size_t)ds - wblk) ? 1 : 0;\n            if (take > (size_t)ds - wblk) {\n                take = (size_t)ds - wblk;\n            }\n            if (lit_used > lit_n ||', 1),
    ('            if (take <= (size_t)3) {',
     '            R10C_LIT_T3 += (take <= (size_t)3) ? 1 : 0;\n            R10C_LIT_MEMCPY += (take <= (size_t)3) ? 0 : 1;\n            if (take <= (size_t)3) {', 1),
    # dist rep/new + repsel (fast dist leg, 2-line anchor)
    ('            if (sel <= (uint32_t)3) {\n                d = recent[sel];',
     '            R10C_REP_F += (sel <= (uint32_t)3) ? 1 : 0;\n            R10C_NEW_F += (sel <= (uint32_t)3) ? 0 : 1;\n            if (sel <= (uint32_t)3) {\n                d = recent[sel];\n                R10C_REPSEL_F[sel & (uint32_t)3]++;', 1),
    # sb hist + ssh0sb8 + u64/sbfetch (fast indents)
    ('                sb = (uint32_t)dsym >> 3;',
     '                sb = (uint32_t)dsym >> 3;\n                R10C_SB_F[sb & (uint32_t)31]++;', 1),
    ('                    ssh = (uint32_t)(spos & (size_t)7);',
     '                    ssh = (uint32_t)(spos & (size_t)7);\n                    R10C_SSH0SB8_F += (sb == (uint32_t)8 && ssh == (uint32_t)0) ? 1 : 0;', 1),
    ('                        uint64_t w64 = lz_u3_mc_ld64(lane_p[lk] + sbyte);',
     '                        R10C_U64_F++;\n                        uint64_t w64 = lz_u3_mc_ld64(lane_p[lk] + sbyte);', 1),
    ('                    } else if (lz_u3_suffix_bits(&lanes->l[lk], sb,',
     '                    R10C_SBFETCH_F++;\n                    } else if (lz_u3_suffix_bits(&lanes->l[lk], sb,', 1),
    # match-len short/escape (fast 12sp)
    ('            if (ml_short != ml_esc) {',
     '            R10C_MLSHORT_F += (ml_short != ml_esc) ? 1 : 0;\n            if (ml_short != ml_esc) {', 1),
    ('                lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);',
     '                lok = lz_u3_match_len(sel, len_f, &ss[1], &len_used, &mlen);\n                R10C_MLESC_F++;', 1),
    # match clamp trip + match take buckets/dge split at memcpy branch
    ('            take = (size_t)mlen;\n            if (take > (size_t)ds - wblk) {',
     '            take = (size_t)mlen;\n            R10C_MCLAMP_F += (take > (size_t)ds - wblk) ? 1 : 0;\n            if (take > (size_t)ds - wblk) {', 1),
    ('            if (take != (size_t)0 && (size_t)d >= take) {',
     '            r10c_mtbkt((unsigned long long)take, (take != (size_t)0 && (size_t)d >= take) ? 1 : 0);\n            if (take != (size_t)0 && (size_t)d >= take) {', 1),
    ('                lz_u3_match_copy(dst, w_tot + wblk, d, take);',
     '                R10C_MC_F++;\n                lz_u3_match_copy(dst, w_tot + wblk, d, take);', 1),
    # recents rep/push (fast 16sp)
    ('                lz_u3_recents_rep(recent, sel);',
     '                R10C_RREP_F++;\n                lz_u3_recents_rep(recent, sel);', 1),
    ('                lz_u3_recents_push(recent, d);',
     '                R10C_RPUSH_F++;\n                lz_u3_recents_push(recent, d);', 1),
    # ---- R11 add: generic-path match takes (8sp) ----
    ('        take = (size_t)mlen;\n        if (take > (size_t)ds - wblk) {',
     '        take = (size_t)mlen;\n        R11C_MCLAMP_G += (take > (size_t)ds - wblk) ? 1 : 0;\n        if (take > (size_t)ds - wblk) {', 1),
    ('        if (take > room - wblk) {\n            take = room - wblk;\n            lz_u3_match_copy(dst, w_tot + wblk, d, take);',
     '        if (take > room - wblk) {\n            take = room - wblk;\n            R11C_CAP_G_HIT++;\n            R11C_CAP_G_TAKE = (unsigned long long)take;\n            r11c_mtbkt_g((unsigned long long)take, 0);\n            lz_u3_match_copy(dst, w_tot + wblk, d, take);', 1),
    ('         * the match_copy fast path; C13 above gives d>=1, d<=w). */\n        if (take != (size_t)0 && (size_t)d >= take) {',
     '         * the match_copy fast path; C13 above gives d>=1, d<=w). */\n        r11c_mtbkt_g((unsigned long long)take, (take != (size_t)0 && (size_t)d >= take) ? 1 : 0);\n        if (take != (size_t)0 && (size_t)d >= take) {', 1),
    ('            lz_u3_match_copy(dst, w_tot + wblk, d, take);\n        }\n        wblk += take;',
     '            R11C_MC_G++;\n            lz_u3_match_copy(dst, w_tot + wblk, d, take);\n        }\n        wblk += take;', 1),
    # ---- R11 add: generic lit cap-hit + room-stop legs ----
    ('        if (take > room - wblk) {\n            size_t nn = room - wblk;',
     '        if (take > room - wblk) {\n            size_t nn = room - wblk;\n            R11C_CAP_G_LIT++;\n            R11C_CAP_G_LITNN = (unsigned long long)nn;', 1),
    ('return LZ_U3_FAIL; /* overruns lit stream: C18-class */\n        }\n        if (wblk >= room) {',
     'return LZ_U3_FAIL; /* overruns lit stream: C18-class */\n        }\n        R11C_CAP_G_ROOMLIT += (wblk >= room) ? 1 : 0;\n        if (wblk >= room) {', 1),
    ('take = (size_t)ds - wblk;\n        }\n        if (wblk >= room) {',
     'take = (size_t)ds - wblk;\n        }\n        R11C_CAP_G_ROOMMATCH += (wblk >= room) ? 1 : 0;\n        if (wblk >= room) {', 1),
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
