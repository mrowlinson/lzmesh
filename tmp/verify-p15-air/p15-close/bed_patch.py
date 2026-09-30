#!/usr/bin/env python3
"""p15-close bed patch: counters+timers for E1/E3/F1/S2/W7/W10/qlink/g6.
Applies to an Air COPY of port/src/lzmesh_enc.c (never committed to port/).
Usage: python3 bed_patch.py <enc.c path>. Asserts every anchor (fail-loud).
Env: P15BED_FILE=<append-path> per-process one-line dump (destructor);
     P15BED_STDERR=1 to dump on stderr instead. Unset = silent.
"""
import sys

P = sys.argv[1]
src = open(P).read()

NTOT = [0]


def rep(old, new, expect=1, tag=""):
    global src
    n = src.count(old)
    assert n == expect, "anchor %s: found %d, want %d\n---\n%s" % (tag, n, expect, old[:300])
    src = src.replace(old, new)
    NTOT[0] += 1


HDR = '''#include <stdlib.h>
'''
HDR_NEW = '''#include <stdlib.h>
#include <sys/time.h> /* P15BED */
static unsigned long long p15_owned = 0, p15_lengths = 0;
static unsigned long long p15_est_n = 0, p15_est_us = 0;
static unsigned long long p15_try_slow = 0, p15_u36 = 0, p15_u36m = 0;
static unsigned long long p15_f1enter = 0, p15_f1skip = 0, p15_f1it = 0;
static unsigned long long p15_f1conv = 0, p15_f1fail = 0;
static unsigned long long p15_tident = 0, p15_tdiff = 0;
static unsigned long long p15_parse1_us = 0, p15_reparse_us = 0;
static unsigned long long p15_m6n = 0, p15_m6t = 0, p15_mmn = 0, p15_mmt = 0;
static unsigned long long p15_m35n = 0, p15_m35t = 0;
static unsigned long long p15_qlink_c = 0, p15_qlink_w = 0;
static unsigned long long p15_u27n = 0, p15_u27t = 0;
static unsigned long long p15_tc_c = 0, p15_tc_f = 0;
static unsigned long long p15_now_us(void) {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (unsigned long long)tv.tv_sec * 1000000ull +
           (unsigned long long)tv.tv_usec;
}
__attribute__((destructor)) static void p15_dump(void) {
    const char *p = getenv("P15BED_FILE");
    FILE *f = NULL;
    if (p != NULL && *p != 0)
        f = fopen(p, "a");
    else if (getenv("P15BED_STDERR") != NULL)
        f = stderr;
    if (f == NULL)
        return;
    fprintf(f, "P15BED owned=%llu lengths=%llu est_n=%llu est_us=%llu slow=%llu u36=%llu u36m=%llu f1enter=%llu f1skip=%llu f1it=%llu f1conv=%llu f1fail=%llu tident=%llu tdiff=%llu parse1_us=%llu reparse_us=%llu m6n=%llu m6_us=%llu mmn=%llu mm_us=%llu m35n=%llu m35_us=%llu u27n=%llu u27_us=%llu qlink_c=%llu qlink_w=%llu tc_c=%llu tc_f=%llu\\n",
            p15_owned, p15_lengths, p15_est_n, p15_est_us, p15_try_slow,
            p15_u36, p15_u36m, p15_f1enter, p15_f1skip, p15_f1it, p15_f1conv,
            p15_f1fail, p15_tident, p15_tdiff, p15_parse1_us, p15_reparse_us,
            p15_m6n, p15_m6t, p15_mmn, p15_mmt, p15_m35n, p15_m35t,
            p15_u27n, p15_u27t, p15_qlink_c, p15_qlink_w, p15_tc_c, p15_tc_f);
    if (f != stderr)
        fclose(f);
}
'''
rep(HDR, HDR_NEW, 1, "hdr")

# W7: owned calls (def choke point)
rep("static int lzmesh_u37_owned(const uint8_t *src, size_t size) {",
    "static int lzmesh_u37_owned(const uint8_t *src, size_t size) {\n    p15_owned++;",
    1, "owned")

# W10: lengths calls (def choke point)
rep("""                              uint64_t *ctot, unsigned ncap) {
    uint32_t freq[256];""",
    """                              uint64_t *ctot, unsigned ncap) {
    p15_lengths++;
    uint32_t freq[256];""",
    1, "lengths")

# E1: est timers at 3 exclusive call sites
EST_OLD = """            est_total = lzmesh_f2_est_total(lit, li, tok, ti, len, eni,
                                            dsym, di, toks, ntok, distc);"""
EST_NEW = """            { unsigned long long _t0 = p15_now_us();
            est_total = lzmesh_f2_est_total(lit, li, tok, ti, len, eni,
                                            dsym, di, toks, ntok, distc);
            p15_est_us += p15_now_us() - _t0; p15_est_n++; }"""
rep(EST_OLD, EST_NEW, 3, "est")

# E3: TRY slow entries + u36/u36m fallback fires
rep("    /* Slow: emit-build failed. Recover want verdict (rare). */",
    "    /* Slow: emit-build failed. Recover want verdict (rare). */\n    p15_try_slow++;",
    1, "slow")
rep("    w = lzmesh_u36_emit(dst, dst_capacity, src, size, 0);",
    "    p15_u36++;\n    w = lzmesh_u36_emit(dst, dst_capacity, src, size, 0);",
    1, "u36")
rep("    return lzmesh_u36m_emit(dst, dst_capacity, src, size, 0);",
    "    p15_u36m++;\n    return lzmesh_u36m_emit(dst, dst_capacity, src, size, 0);",
    1, "u36m")

# F1: pass-1 timer
P1_OLD = """    ntok = lzmesh_u37_parse(src, size, head, prev, big, small, hb, toks,
                            size, vis, level, NULL, 0u);"""
P1_NEW = """    { unsigned long long _t0 = p15_now_us();
    ntok = lzmesh_u37_parse(src, size, head, prev, big, small, hb, toks,
                            size, vis, level, NULL, 0u);
    p15_parse1_us += p15_now_us() - _t0; }"""
rep(P1_OLD, P1_NEW, 1, "pass1")

# F1: enter/skip + iter counter
rep("        if (f1 && h3n > 1u) {",
    "        if (f1 && h3n > 1u) p15_f1enter++; else p15_f1skip++;\n        if (f1 && h3n > 1u) {",
    1, "f1enter")
rep("            for (it = 0; it < 2 && !conv; it++) {",
    "            for (it = 0; it < 2 && !conv; it++) {\n                p15_f1it++;",
    1, "f1it")

# F1: re-parse timer (full 11-line call)
RP_OLD = """                    nn = lzmesh_u37_parse(src, size, head, prev, big,
                                          small, hb, toks, size, vis,
                                          level,
                                          (level == 1
                                           && lzmesh_ze01_l1cut_on())
                                              ? (use_fresh ? l1fresh : l1cuts)
                                              : cuts,
                                          (level == 1
                                           && lzmesh_ze01_l1cut_on())
                                              ? (use_fresh ? l1nfresh : l1ncut)
                                              : h3n - 1u);"""
RP_NEW = """                    { unsigned long long _t0 = p15_now_us();
                    nn = lzmesh_u37_parse(src, size, head, prev, big,
                                          small, hb, toks, size, vis,
                                          level,
                                          (level == 1
                                           && lzmesh_ze01_l1cut_on())
                                              ? (use_fresh ? l1fresh : l1cuts)
                                              : cuts,
                                          (level == 1
                                           && lzmesh_ze01_l1cut_on())
                                              ? (use_fresh ? l1nfresh : l1ncut)
                                              : h3n - 1u);
                    p15_reparse_us += p15_now_us() - _t0; }"""
rep(RP_OLD, RP_NEW, 1, "reparse")

# F1: conv/fail + takes-ident (conv path only; fail-safe restores by motion)
rep("            if (!conv) {",
    "            if (!conv) {\n                p15_f1fail++;",
    1, "f1fail")
FS_OLD = """                if (h3n == 0u || h3b == NULL) {
                    if (h3b != NULL)
                        free(h3b);
                    free(toks0);
                    goto out;
                }
            }"""
FS_NEW = """                if (h3n == 0u || h3b == NULL) {
                    if (h3b != NULL)
                        free(h3b);
                    free(toks0);
                    goto out;
                }
            } else {
                p15_f1conv++;
                if (toks0 != NULL && ntok == ntok0 &&
                    memcmp(toks, toks0, ntok * sizeof *toks) == 0)
                    p15_tident++;
                else if (toks0 != NULL)
                    p15_tdiff++;
            }"""
rep(FS_OLD, FS_NEW, 1, "takes")

# S2: u35m6/u35m/u35 want timers in p11_arm
rep("""        if (lzmesh_u35m6_want(src, size, level))
            return P11_U35M6;""",
    """        { unsigned long long _t0 = p15_now_us();
        int _r = lzmesh_u35m6_want(src, size, level);
        p15_m6t += p15_now_us() - _t0; p15_m6n++;
        if (_r)
            return P11_U35M6; }""",
    1, "m6")
rep("""        if (lzmesh_u35m_want(src, size, level))
            return P11_U35M;""",
    """        { unsigned long long _t0 = p15_now_us();
        int _r = lzmesh_u35m_want(src, size, level);
        p15_mmt += p15_now_us() - _t0; p15_mmn++;
        if (_r)
            return P11_U35M; }""",
    1, "mm")
rep("""        if (lzmesh_u35_want(src, size, level))
            return P11_U35;""",
    """        { unsigned long long _t0 = p15_now_us();
        int _r = lzmesh_u35_want(src, size, level);
        p15_m35t += p15_now_us() - _t0; p15_m35n++;
        if (_r)
            return P11_U35; }""",
    1, "m35")

# qlink traffic choke point
rep("""static void lzmesh_w9_prev_record(uint32_t *qlink, uint32_t cur, size_t i) {
    if (qlink != NULL && cur != (uint32_t)i)
        qlink[i] = cur;
}""",
    """static void lzmesh_w9_prev_record(uint32_t *qlink, uint32_t cur, size_t i) {
    p15_qlink_c++;
    if (qlink != NULL && cur != (uint32_t)i) {
        p15_qlink_w++;
        qlink[i] = cur;
    }
}""",
    1, "qlink")

# S2-extra: u27_want timer (pack handoff: u27 2-5% chain on e01)
rep("""        if (lzmesh_u27_want(src, size, level))
            return P11_U27;""",
    """        { unsigned long long _t0 = p15_now_us();
        int _r = lzmesh_u27_want(src, size, level);
        p15_u27t += p15_now_us() - _t0; p15_u27n++;
        if (_r)
            return P11_U27; }""",
    1, "u27")

# tc_skip calls + fires (memo routed, bed-only; 386K calls cited)
rep("""                              const unsigned char *i5ts) {
    int tc = lzmesh_veb_tc();""",
    """                              const unsigned char *i5ts) {
    int tc = lzmesh_veb_tc();
    p15_tc_c++;""",
    1, "tcc")
rep("""    if ((tc & 1) && is_int1)
        return 1;""",
    """    if ((tc & 1) && is_int1) {
        p15_tc_f++;
        return 1;
    }""",
    1, "tcf1")
rep("""    if ((tc & 2) && ts_near)
        return 1;""",
    """    if ((tc & 2) && ts_near) {
        p15_tc_f++;
        return 1;
    }""",
    1, "tcf2")
rep("""        && (src[i] == 0u || src[i + 1u] == 0u || src[i + 2u] == 0u))
        return 1;""",
    """        && (src[i] == 0u || src[i + 1u] == 0u || src[i + 2u] == 0u)) {
        p15_tc_f++;
        return 1;
    }""",
    1, "tcf4")

open(P, "w").write(src)
print("BED-PATCH-OK anchors=%d" % NTOT[0])
