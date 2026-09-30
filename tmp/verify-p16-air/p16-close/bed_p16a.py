#!/usr/bin/env python3
"""p16-close rig A: P0/nparses/split2 + E3 + qlink + chain-timers + tc + k2.
Applies to an Air COPY of port/src/lzmesh_enc.c (never committed to port/).
Usage: python3 bed_p16a.py <enc.c path>. Asserts every anchor (fail-loud).
Env: P16A_FILE=<append-path> per-process one-line dump (destructor);
     P16A_STDERR=1 to dump on stderr instead. Unset = silent.
Forked from p15-close bed_patch.py (f1fail anchor fixed for P0 tree).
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
#include <sys/time.h> /* P16A */
static unsigned long long p16_p0calls = 0, p16_p0fires = 0;
static unsigned long long p16_p0skip_l9 = 0, p16_p0skip_oth = 0;
static unsigned long long p16_p0_l9dis = 0;
static unsigned long long p16_parses = 0, p16_splits = 0;
static unsigned long long p16_parse1_us = 0, p16_reparse_us = 0;
static unsigned long long p16_f1enter = 0, p16_f1it = 0, p16_f1conv = 0;
static unsigned long long p16_f1fail = 0, p16_tident = 0, p16_tdiff = 0;
static unsigned long long p16_slow = 0, p16_u36 = 0, p16_u36m = 0;
static unsigned long long p16_m6n = 0, p16_m6t = 0, p16_mmn = 0, p16_mmt = 0;
static unsigned long long p16_m35n = 0, p16_m35t = 0;
static unsigned long long p16_u27n = 0, p16_u27t = 0;
static unsigned long long p16_qlink_c = 0, p16_qlink_w = 0;
static unsigned long long p16_tc_c = 0, p16_tc_f = 0;
static unsigned long long p16_k_dr = 0, p16_k_en = 0, p16_k_pm = 0;
static unsigned long long p16_k_span = 0, p16_k_wok = 0, p16_k_winf = 0;
static unsigned long long p16_k_win2 = 0, p16_k_g6 = 0;
static unsigned long long p16_bt0 = 0;
static unsigned long long p16_now_us(void) {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (unsigned long long)tv.tv_sec * 1000000ull +
           (unsigned long long)tv.tv_usec;
}
__attribute__((destructor)) static void p16_dump(void) {
    const char *p = getenv("P16A_FILE");
    FILE *f = NULL;
    if (p != NULL && *p != 0)
        f = fopen(p, "a");
    else if (getenv("P16A_STDERR") != NULL)
        f = stderr;
    if (f == NULL)
        return;
    fprintf(f, "P16A p0c=%llu p0f=%llu sk9=%llu sk5=%llu dis9=%llu parse=%llu split=%llu p1us=%llu rpus=%llu f1e=%llu f1i=%llu f1c=%llu f1f=%llu tid=%llu tdf=%llu slow=%llu u36=%llu u36m=%llu m6=%llu/%llu mm=%llu/%llu m35=%llu/%llu u27=%llu/%llu qc=%llu qw=%llu tcc=%llu tcf=%llu kdr=%llu ken=%llu kpm=%llu ksp=%llu kwok=%llu kwin=%llu kwin2=%llu kg6=%llu wall=%llu\\n",
            p16_p0calls, p16_p0fires, p16_p0skip_l9, p16_p0skip_oth,
            p16_p0_l9dis, p16_parses, p16_splits, p16_parse1_us,
            p16_reparse_us, p16_f1enter, p16_f1it, p16_f1conv, p16_f1fail,
            p16_tident, p16_tdiff, p16_slow, p16_u36, p16_u36m,
            p16_m6n, p16_m6t, p16_mmn, p16_mmt, p16_m35n, p16_m35t,
            p16_u27n, p16_u27t, p16_qlink_c, p16_qlink_w, p16_tc_c,
            p16_tc_f, p16_k_dr, p16_k_en, p16_k_pm, p16_k_span,
            p16_k_wok, p16_k_winf, p16_k_win2, p16_k_g6,
            p16_bt0 ? p16_now_us() - p16_bt0 : 0ull);
    if (f != stderr)
        fclose(f);
}
'''
rep(HDR, HDR_NEW, 1, "hdr")

# P0: calls + fires
rep("""static int p15_p0_fire(const lzmesh_u37_tok *toks, size_t ntok,
                       const p15_p0cuts_t *s, size_t ncut) {""",
    """static int p15_p0_fire(const lzmesh_u37_tok *toks, size_t ntok,
                       const p15_p0cuts_t *s, size_t ncut) {
    p16_p0calls++;""",
    1, "p0calls")
rep("""        return 0; /* lit-gap cut: reset/trunc live, must re-parse */
    }
    return 1;
}""",
    """        return 0; /* lit-gap cut: reset/trunc live, must re-parse */
    }
    p16_p0fires++;
    return 1;
}""",
    1, "p0fires")

# P0: skips (L9 adopt vs L5/L1) + L9 disagree
rep("""                                h3n = p0n2;
                                p0skip = 1;""",
    """                                h3n = p0n2;
                                p16_p0skip_l9++;
                                p0skip = 1;""",
    1, "sk9")
rep("""                         * takes ident => it0-conv guaranteed. */
                        p0skip = 1;""",
    """                         * takes ident => it0-conv guaranteed. */
                        p16_p0skip_oth++;
                        p0skip = 1;""",
    1, "sk5")
rep("""                                p0skip = 1;
                            } else {
                                free(p0b2);
                            }""",
    """                                p0skip = 1;
                            } else {
                                p16_p0_l9dis++;
                                free(p0b2);
                            }""",
    1, "dis9")

# parses + splits + build wall
rep("""                               size_t ncut) {
    uint32_t recent[4];""",
    """                               size_t ncut) {
    p16_parses++;
    uint32_t recent[4];""",
    1, "parses")
rep("""                              lzmesh_h3_blk **out, int f1mid) {
    lzmesh_h3_blk *b = NULL;""",
    """                              lzmesh_h3_blk **out, int f1mid) {
    p16_splits++;
    lzmesh_h3_blk *b = NULL;""",
    1, "splits")
rep("""static size_t lzmesh_u37_build(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level) {
    int32_t *head = NULL, *prev = NULL;""",
    """static size_t lzmesh_u37_build(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level) {
    if (!p16_bt0)
        p16_bt0 = p16_now_us();
    int32_t *head = NULL, *prev = NULL;""",
    1, "bt0")

# F1: pass-1 timer
P1_OLD = """    ntok = lzmesh_u37_parse(src, size, head, prev, big, small, hb, toks,
                            size, vis, level, NULL, 0u);"""
P1_NEW = """    { unsigned long long _t0 = p16_now_us();
    ntok = lzmesh_u37_parse(src, size, head, prev, big, small, hb, toks,
                            size, vis, level, NULL, 0u);
    p16_parse1_us += p16_now_us() - _t0; }"""
rep(P1_OLD, P1_NEW, 1, "pass1")

# F1: enter + iter counter
rep("        if (f1 && h3n > 1u) {",
    "        if (f1 && h3n > 1u) p16_f1enter++;\n        if (f1 && h3n > 1u) {",
    1, "f1enter")
rep("            for (it = 0; it < 2 && !conv; it++) {",
    "            for (it = 0; it < 2 && !conv; it++) {\n                p16_f1it++;",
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
RP_NEW = """                    { unsigned long long _t0 = p16_now_us();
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
                    p16_reparse_us += p16_now_us() - _t0; }"""
rep(RP_OLD, RP_NEW, 1, "reparse")

# F1: conv/fail + takes-ident (P0-aware f1fail anchor)
rep("""            if (!conv) {
                ntok = ntok0;""",
    """            if (!conv) {
                p16_f1fail++;
                ntok = ntok0;""",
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
                p16_f1conv++;
                if (toks0 != NULL && ntok == ntok0 &&
                    memcmp(toks, toks0, ntok * sizeof *toks) == 0)
                    p16_tident++;
                else if (toks0 != NULL)
                    p16_tdiff++;
            }"""
rep(FS_OLD, FS_NEW, 1, "takes")

# E3: TRY slow entries + u36/u36m fallback fires
rep("    /* Slow: emit-build failed. Recover want verdict (rare). */",
    "    /* Slow: emit-build failed. Recover want verdict (rare). */\n    p16_slow++;",
    1, "slow")
rep("    w = lzmesh_u36_emit(dst, dst_capacity, src, size, 0);",
    "    p16_u36++;\n    w = lzmesh_u36_emit(dst, dst_capacity, src, size, 0);",
    1, "u36")
rep("    return lzmesh_u36m_emit(dst, dst_capacity, src, size, 0);",
    "    p16_u36m++;\n    return lzmesh_u36m_emit(dst, dst_capacity, src, size, 0);",
    1, "u36m")

# S2-chain: u35m6/u35m/u35/u27 want timers in p11_arm
rep("""        if (lzmesh_u35m6_want(src, size, level))
            return P11_U35M6;""",
    """        { unsigned long long _t0 = p16_now_us();
        int _r = lzmesh_u35m6_want(src, size, level);
        p16_m6t += p16_now_us() - _t0; p16_m6n++;
        if (_r)
            return P11_U35M6; }""",
    1, "m6")
rep("""        if (lzmesh_u35m_want(src, size, level))
            return P11_U35M;""",
    """        { unsigned long long _t0 = p16_now_us();
        int _r = lzmesh_u35m_want(src, size, level);
        p16_mmt += p16_now_us() - _t0; p16_mmn++;
        if (_r)
            return P11_U35M; }""",
    1, "mm")
rep("""        if (lzmesh_u35_want(src, size, level))
            return P11_U35;""",
    """        { unsigned long long _t0 = p16_now_us();
        int _r = lzmesh_u35_want(src, size, level);
        p16_m35t += p16_now_us() - _t0; p16_m35n++;
        if (_r)
            return P11_U35; }""",
    1, "m35")
rep("""        if (lzmesh_u27_want(src, size, level))
            return P11_U27;""",
    """        { unsigned long long _t0 = p16_now_us();
        int _r = lzmesh_u27_want(src, size, level);
        p16_u27t += p16_now_us() - _t0; p16_u27n++;
        if (_r)
            return P11_U27; }""",
    1, "u27")

# qlink traffic choke point
rep("""static void lzmesh_w9_prev_record(uint32_t *qlink, uint32_t cur, size_t i) {
    if (qlink != NULL && cur != (uint32_t)i)
        qlink[i] = cur;
}""",
    """static void lzmesh_w9_prev_record(uint32_t *qlink, uint32_t cur, size_t i) {
    p16_qlink_c++;
    if (qlink != NULL && cur != (uint32_t)i) {
        p16_qlink_w++;
        qlink[i] = cur;
    }
}""",
    1, "qlink")

# tc_skip calls + fires
rep("""                              const unsigned char *i5ts) {
    int tc = lzmesh_veb_tc();""",
    """                              const unsigned char *i5ts) {
    int tc = lzmesh_veb_tc();
    p16_tc_c++;""",
    1, "tcc")
rep("""    if ((tc & 1) && is_int1)
        return 1;""",
    """    if ((tc & 1) && is_int1) {
        p16_tc_f++;
        return 1;
    }""",
    1, "tcf1")
rep("""    if ((tc & 2) && ts_near)
        return 1;""",
    """    if ((tc & 2) && ts_near) {
        p16_tc_f++;
        return 1;
    }""",
    1, "tcf2")
rep("""        && (src[i] == 0u || src[i + 1u] == 0u || src[i + 2u] == 0u))
        return 1;""",
    """        && (src[i] == 0u || src[i + 1u] == 0u || src[i + 2u] == 0u)) {
        p16_tc_f++;
        return 1;
    }""",
    1, "tcf4")

# k2 (L5): drain/entries + i4 arms + windows volumes
rep("    for (i = 0u; i < q->n; i++)\n        lzmesh_i4_flush(head, prev, big, small, vis, src, size, hb,",
    "    p16_k_dr++;\n    p16_k_en += (unsigned long long)q->n;\n    for (i = 0u; i < q->n; i++)\n        lzmesh_i4_flush(head, prev, big, small, vis, src, size, hb,",
    1, "kdr")
rep("    if (p->pmok) {\n        lzmesh_u37_g6_store(big, small, src, size, p->pm, hb);",
    "    if (p->pmok) {\n        p16_k_pm++;\n        p16_k_g6++;\n        lzmesh_u37_g6_store(big, small, src, size, p->pm, hb);",
    1, "kpm")
rep("    if (p->pok) {\n        for (i = p->plo; i < p->phi; i++)",
    "    if (p->pok) {\n        p16_k_span += (unsigned long long)((p->phi > p->plo) ? p->phi - p->plo : 0u);\n        for (i = p->plo; i < p->phi; i++)",
    1, "kspan")
rep("        for (i = p->plo; i < p->phi; i++)\n            lzmesh_u37_g6_store(big, small, src, size, i, hb);",
    "        for (i = p->plo; i < p->phi; i++) {\n            p16_k_g6++;\n            lzmesh_u37_g6_store(big, small, src, size, i, hb);\n        }",
    1, "kg6")
rep("    if (p->wok) {\n        lzmesh_i4_windows(head, prev, big, vis, src, size, p->wlo,",
    "    if (p->wok) {\n        p16_k_wok++;\n        lzmesh_i4_windows(head, prev, big, vis, src, size, p->wlo,",
    1, "kwok")
rep("                              size_t ins, size_t m, unsigned hb) {\n    size_t v = ins, i, nextv;",
    "                              size_t ins, size_t m, unsigned hb) {\n    p16_k_winf += (unsigned long long)((m > ins) ? m - ins : 0u);\n    size_t v = ins, i, nextv;",
    1, "kwinf")
rep("        else if (nextv - i <= (size_t)(LZMESH_H1_WIN_GEN - 1u))\n            lzmesh_u37_g6_store_big(big, src, size, i, hb);",
    "        else if (nextv - i <= (size_t)(LZMESH_H1_WIN_GEN - 1u)) {\n            p16_k_win2++;\n            lzmesh_u37_g6_store_big(big, src, size, i, hb);\n        }",
    1, "kwin2")

open(P, "w").write(src)
print("BED-P16A-OK anchors=%d" % NTOT[0])