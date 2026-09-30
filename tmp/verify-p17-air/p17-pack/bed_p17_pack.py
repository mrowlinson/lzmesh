#!/usr/bin/env python3
"""P17-pack count+timer beds: B-SPLIT (timers) + B-SB + B-ACC + B-G1 + B-SUF.
Usage: bed_p17_pack.py <lzmesh_enc.c>  (patches in place; asserts anchors).
Behavior-null: counters/timers + stderr destructor dump only. Bed build never ships.
"""
import sys

HDR = '''
/* P17-PACK BED (counts+timers; behavior-null; bed build only, never ships). */
#include <time.h>
static unsigned long long bed_now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (unsigned long long)ts.tv_sec * 1000000000ULL + (unsigned long long)ts.tv_nsec;
}
static unsigned long long bed_sp_calls, bed_sp_ntok, bed_sp_iters;
static unsigned long long bed_sp_arms, bed_sp_cuts, bed_sp_fillns;
static unsigned long long bed_sp_loopns, bed_sp_armsns, bed_sp_totalns;
static unsigned long long bed_sp_t0, bed_sp_lt0, bed_sp_at0;
static int bed_sp_on, bed_sp_inarms;
static void bed_tick(void) {
    unsigned long long t = bed_now();
    bed_sp_loopns += t - bed_sp_lt0;
    bed_sp_lt0 = t;
    bed_sp_iters++;
}
static unsigned long long bed_sb_calls, bed_sb0;
static unsigned long long bed_mtakes, bed_etakes;
static unsigned long long bed_acc_calls, bed_acc_n0, bed_acc_n4, bed_acc_n10;
static unsigned long long bed_acc_n32, bed_acc_nx, bed_acc_flush, bed_acc_room;
static unsigned long long bed_g1_calls, bed_g1_nsum, bed_g1_qq;
static unsigned long long bed_g1_s3ok, bed_g1_p1fb;
__attribute__((destructor)) static void bed_p17_dump(void) {
    fprintf(stderr, "BED-P17 split=%llu/ntok=%llu/iters=%llu/arms=%llu/cuts=%llu"
            " fillns=%llu loopns=%llu armsns=%llu totalns=%llu"
            " sb=%llu/sb0=%llu mt=%llu et=%llu"
            " acc=%llu/n0=%llu/n4=%llu/n10=%llu/n32=%llu/nx=%llu/fl=%llu/room=%llu"
            " g1=%llu/nsum=%llu/qq=%llu/s3=%llu/p1=%llu\\n",
            bed_sp_calls, bed_sp_ntok, bed_sp_iters, bed_sp_arms,
            bed_sp_cuts, bed_sp_fillns, bed_sp_loopns, bed_sp_armsns,
            bed_sp_totalns, bed_sb_calls, bed_sb0, bed_mtakes, bed_etakes,
            bed_acc_calls, bed_acc_n0, bed_acc_n4, bed_acc_n10,
            bed_acc_n32, bed_acc_nx, bed_acc_flush, bed_acc_room,
            bed_g1_calls, bed_g1_nsum, bed_g1_qq, bed_g1_s3ok,
            bed_g1_p1fb);
}
'''

EDITS = [
    ("#include <stdio.h>\n", "#include <stdio.h>\n" + HDR, 1),
    # A: split entry
    ("if (b == NULL || cost == NULL || esc == NULL)\n        goto fail;",
     "if (b == NULL || cost == NULL || esc == NULL)\n        goto fail;\n"
     "    bed_sp_on = 1; bed_sp_calls++; bed_sp_ntok += (unsigned long long)n_real;\n"
     "    bed_sp_t0 = bed_now();", 1),
    # FILL wrap
    ("    for (i = 0u; i < n_real; i++) {\n        int nw = toks[i].is_new ? 1 : 0;\n"
     "        esc[i] = lzmesh_h3_tok_esc(toks[i].litrun, toks[i].mlen, nw);\n"
     "        cost[i] = 1u + esc[i] + toks[i].litrun\n            + (nw ? 5u : 0u);\n    }",
     "    { unsigned long long bed_ft0 = bed_now();\n"
     "    for (i = 0u; i < n_real; i++) {\n        int nw = toks[i].is_new ? 1 : 0;\n"
     "        esc[i] = lzmesh_h3_tok_esc(toks[i].litrun, toks[i].mlen, nw);\n"
     "        cost[i] = 1u + esc[i] + toks[i].litrun\n            + (nw ? 5u : 0u);\n    }\n"
     "    bed_sp_fillns += bed_now() - bed_ft0; }", 1),
    # C: loop top
    ("    S = 1u;\n    for (i = 0u; i < n_real; i++) {",
     "    S = 1u;\n    bed_sp_lt0 = bed_now();\n    for (i = 0u; i < n_real; i++) {\n        bed_tick();", 1),
    # D: arms entry/exit/cuts
    ("            int firstcut = 1;",
     "            int firstcut = 1;\n            bed_sp_at0 = bed_now(); bed_sp_arms++; bed_sp_inarms = 1;", 1),
    ("        nwi = toks[i].is_new ? 1 : 0;",
     "        if (bed_sp_inarms) { bed_sp_armsns += bed_now() - bed_sp_at0; bed_sp_inarms = 0; }\n        nwi = toks[i].is_new ? 1 : 0;", 1),
    ("                firstcut = 0;",
     "                firstcut = 0; bed_sp_cuts++;", 1),
    # E: exits (tail: last iter + post-loop -> totalns; loopns tail too)
    ("    goto fail;\ndone:\n    free(cost);",
     "    goto fail;\ndone:\n    if (bed_sp_on) { unsigned long long bed_te = bed_now();"
     " bed_sp_loopns += bed_te - bed_sp_lt0; bed_sp_totalns += bed_te - bed_sp_t0; }\n"
     "    free(cost);", 1),
    ("    return nb;\nfail:",
     "    return nb;\nfail:\n    if (bed_sp_on) { unsigned long long bed_te = bed_now();"
     " bed_sp_loopns += bed_te - bed_sp_lt0; bed_sp_totalns += bed_te - bed_sp_t0;"
     " bed_sp_on = 0; }", 1),
    # SB
    ("    if (d <= 8u)\n        return 0u;",
     "    bed_sb_calls++; if (d <= 8u) { bed_sb0++; return 0u; }", 1),
    # takes (measure-class x2 incl twin; emit x1)
    ("            sufbits[slot % 8u] += sb;",
     "            sufbits[slot % 8u] += sb; bed_mtakes++;", 2),
    ("            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);",
     "            bed_etakes++;\n            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);", 1),
    # ACC
    ("static void lzmesh_u35_acc_put(lzmesh_u35_acc *a, unsigned *pos,\n"
     "                               unsigned val, unsigned n) {\n    uint64_t v;",
     "static void lzmesh_u35_acc_put(lzmesh_u35_acc *a, unsigned *pos,\n"
     "                               unsigned val, unsigned n) {\n    uint64_t v;\n"
     "    bed_acc_calls++; if (n == 0u) bed_acc_n0++;"
     " else if (n <= 4u) bed_acc_n4++; else if (n <= 10u) bed_acc_n10++; else if (n == 32u) bed_acc_n32++; else bed_acc_nx++;\n"
     "    if (a->nbits >= 32u) bed_acc_flush++; else if (a->nbits + n < 32u) bed_acc_room++;", 1),
    # G1
    ("    if (s == NULL || h == NULL || n == 0u || n > 65535u)\n        return 0;",
     "    if (s == NULL || h == NULL || n == 0u || n > 65535u)\n        return 0;\n"
     "    bed_g1_calls++; bed_g1_nsum += (unsigned long long)n;", 1),
    ("if (lzmesh_s3_huff(qfreq, 256u, h->lens) == 0\n"
     "                && lzmesh_pack1_solve(qfreq, 256u, 10u, h->lens) == 0u)\n"
     "                return 0;",
     "{ int bed_r0 = lzmesh_s3_huff(qfreq, 256u, h->lens);"
     " if (bed_r0 != 0) bed_g1_s3ok++; else { bed_g1_p1fb++;"
     " if (lzmesh_pack1_solve(qfreq, 256u, 10u, h->lens) == 0u) return 0; } }", 1),
    ("            qq <<= 1;",
     "            qq <<= 1; bed_g1_qq++;", 2),
]


def main():
    path = sys.argv[1]
    src = open(path).read()
    for anchor, repl, want in EDITS:
        n = src.count(anchor)
        if n != want:
            print(f"ANCHOR-FAIL want={want} got={n}: {anchor[:70]!r}")
            sys.exit(1)
        src = src.replace(anchor, repl)
    open(path, "w").write(src)
    print(f"BED-PATCHED {path} edits={len(EDITS)}")


main()
