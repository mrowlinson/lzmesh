#!/usr/bin/env python3
"""p17-close rig C: E3 + S2-row/W9 + want-chain census + tc + split2/seacut.
Applies to an Air COPY of port/src/lzmesh_enc.c (never committed to port/).
Usage: python3 bed_p17_close.py <enc.c path>. Asserts every anchor (fail-loud).
Env: P17CLOSE_FILE=<append-path> per-process dump (destructor); unset = silent.
Counters only; bed must be byte-identical to base (12/12 verify on Air).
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
/* P17C */
static unsigned long long p17_slow = 0, p17_u36 = 0, p17_u36m = 0;
static unsigned long long p17_wprobes = 0;
static unsigned long long p17_wwin[9] = {0}, p17_wloss[9] = {0};
static unsigned long long p17_wexh[9] = {0};
static unsigned long long p17_sprobes = 0;
static unsigned long long p17_swin[9] = {0}, p17_sd3[9] = {0};
static unsigned long long p17_sexh[9] = {0}, p17_sk5 = 0;
static unsigned long long p17_swln[8] = {0};
static unsigned long long p17_wc[8] = {0}, p17_wf[8] = {0};
static unsigned long long p17_u27lay = 0;
static unsigned long long p17_tc_c = 0, p17_tc_f = 0;
static unsigned long long p17_sp0 = 0, p17_sp1 = 0, p17_sp2 = 0, p17_spx = 0;
static unsigned long long p17_sea5 = 0, p17_sea1 = 0, p17_sea9 = 0;
static unsigned long long p17_p2n = 0, p17_p2off = 0, p17_p2full = 0, p17_p2dis = 0;
static int p17_bin(size_t d) {
    if (d <= 1) return 0;
    if (d == 2) return 1;
    if (d <= 4) return 2;
    if (d <= 8) return 3;
    if (d <= 16) return 4;
    if (d <= 32) return 5;
    if (d <= 64) return 6;
    if (d <= 256) return 7;
    return 8;
}
static int p17_lbin(unsigned ln) {
    if (ln <= 2) return 0;
    if (ln == 3) return 1;
    if (ln <= 5) return 2;
    if (ln <= 7) return 3;
    if (ln <= 15) return 4;
    if (ln <= 31) return 5;
    if (ln <= 63) return 6;
    return 7;
}
static int p17_fw(int v, int w) {
    p17_wc[w]++;
    if (v)
        p17_wf[w]++;
    return v;
}
__attribute__((destructor)) static void p17_dump(void) {
    const char *p = getenv("P17CLOSE_FILE");
    FILE *f = NULL;
    int i;
    if (p == NULL || *p == 0)
        return;
    f = fopen(p, "a");
    if (f == NULL)
        return;
    fprintf(f, "P17C slow=%llu u36=%llu u36m=%llu", p17_slow, p17_u36, p17_u36m);
    fprintf(f, " wprobes=%llu", p17_wprobes);
    for (i = 0; i < 9; i++)
        fprintf(f, " ww%d=%llu", i, p17_wwin[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " wl%d=%llu", i, p17_wloss[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " we%d=%llu", i, p17_wexh[i]);
    fprintf(f, " sprobes=%llu", p17_sprobes);
    for (i = 0; i < 9; i++)
        fprintf(f, " sw%d=%llu", i, p17_swin[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " sd%d=%llu", i, p17_sd3[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " se%d=%llu", i, p17_sexh[i]);
    for (i = 0; i < 8; i++)
        fprintf(f, " sln%d=%llu", i, p17_swln[i]);
    fprintf(f, " sk5=%llu", p17_sk5);
    for (i = 0; i < 8; i++)
        fprintf(f, " wc%d=%llu", i, p17_wc[i]);
    for (i = 0; i < 8; i++)
        fprintf(f, " wf%d=%llu", i, p17_wf[i]);
    fprintf(f, " u27lay=%llu", p17_u27lay);
    fprintf(f, " tcc=%llu tcf=%llu", p17_tc_c, p17_tc_f);
    fprintf(f, " sp0=%llu sp1=%llu sp2=%llu spx=%llu", p17_sp0, p17_sp1, p17_sp2, p17_spx);
    fprintf(f, " sea5=%llu sea1=%llu sea9=%llu", p17_sea5, p17_sea1, p17_sea9);
    fprintf(f, " p2n=%llu p2off=%llu p2full=%llu p2dis=%llu\\n", p17_p2n, p17_p2off, p17_p2full, p17_p2dis);
    fclose(f);
}
'''
rep(HDR, HDR_NEW, 1, "hdr")

# --- E3: slow entries + u36/u36m fallback fires ---
rep("    /* Slow: emit-build failed. Recover want verdict (rare). */",
    "    /* Slow: emit-build failed. Recover want verdict (rare). */\n    p17_slow++;",
    1, "slow")
rep("    w = lzmesh_u36_emit(dst, dst_capacity, src, size, 0);",
    "    p17_u36++;\n    w = lzmesh_u36_emit(dst, dst_capacity, src, size, 0);",
    1, "u36")
rep("    return lzmesh_u36m_emit(dst, dst_capacity, src, size, 0);",
    "    p17_u36m++;\n    return lzmesh_u36m_emit(dst, dst_capacity, src, size, 0);",
    1, "u36m")

# --- W9 walk entry ---
rep("""            uint32_t c = sprev[q];
            size_t steps = 0u;""",
    """            uint32_t c = sprev[q];
            size_t steps = 0u;
            p17_wprobes++;""",
    1, "wentry")

# --- W9 loss-fail (E4 miss, 20-space indent = in-walk) ---
rep("""                    if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))
                        return 0;""",
    """                    if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0)) {
                        p17_wloss[p17_bin(steps)]++;
                        return 0;
                    }""",
    1, "wloss")

# --- W9 win ---
rep("""                    if (lzmesh_w9_taketrace_on())
                        fprintf(stderr, "W9TAKE pos=%u young=%u win=%u depth=%u len=%u\\n",
                                (unsigned)pos, q, c, (unsigned)steps,
                                ln);
                    return 1;""",
    """                    if (lzmesh_w9_taketrace_on())
                        fprintf(stderr, "W9TAKE pos=%u young=%u win=%u depth=%u len=%u\\n",
                                (unsigned)pos, q, c, (unsigned)steps,
                                ln);
                    p17_wwin[p17_bin(steps)]++;
                    return 1;""",
    1, "wwin")

# --- W9 exhaust (loop exit, qtrace-contextualized) ---
rep("""                c = sprev[c];
            }
        }
        if ((long)pos == lzmesh_w9_qtrace()) {""",
    """                c = sprev[c];
            }
            p17_wexh[p17_bin(steps)]++;
        }
        if ((long)pos == lzmesh_w9_qtrace()) {""",
    1, "wexh")

# --- S2: link counter decl + probes ---
rep("""        int p11_hide = (level == 1 && pos == last_end);""",
    """        int p11_hide = (level == 1 && pos == last_end);
        size_t p17d = 0u;
        p17_sprobes++;""",
    1, "sdecl")
rep("""        while (q >= 0) { /* J1: uncapped (deep writers visible) */""",
    """        while (q >= 0) { /* J1: uncapped (deep writers visible) */
            p17d++;""",
    1, "siter")

# --- S2: D3-shadow stop ---
rep("""        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD))
            return 0; /* D3 shadow: non-verifying blocks older */""",
    """        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD)) {
            p17_sd3[p17_bin(p17d)]++;
            return 0; /* D3 shadow: non-verifying blocks older */
        }""",
    1, "sd3")

# --- S2: win + exhaust ---
rep("""        *blen = ln;
        *bdist = dist;
        return 1;
        }
    }""",
    """        p17_swin[p17_bin(p17d)]++;
        p17_swln[p17_lbin(ln)]++;
        *blen = ln;
        *bdist = dist;
        return 1;
        }
        p17_sexh[p17_bin(p17d)]++;
    }""",
    1, "swin")

# --- S2: K5 fallback win ---
rep("""        *blen = k5_flen;
        *bdist = k5_fdist;
        return 1;""",
    """        p17_sk5++;
        *blen = k5_flen;
        *bdist = k5_fdist;
        return 1;""",
    1, "sk5")

# --- want-chain wrappers: 0=u27 1=m6 2=mm 3=m35 4=u29 5=u30 6=u32 7=h6 ---
rep("lzmesh_u27_want(src, size, level)", "p17_fw(lzmesh_u27_want(src, size, level), 0)", 2, "w27")
rep("lzmesh_u35m6_want(src, size, level)", "p17_fw(lzmesh_u35m6_want(src, size, level), 1)", 3, "wm6")
rep("lzmesh_u35m_want(src, size, level)", "p17_fw(lzmesh_u35m_want(src, size, level), 2)", 3, "wmm")
rep("lzmesh_u35_want(src, size, level)", "p17_fw(lzmesh_u35_want(src, size, level), 3)", 3, "wm35")
rep("lzmesh_u29_want(src, size, level)", "p17_fw(lzmesh_u29_want(src, size, level), 4)", 2, "w29")
rep("lzmesh_u30_want(src, size, level)", "p17_fw(lzmesh_u30_want(src, size, level), 5)", 2, "w30")
rep("lzmesh_u32_want(src, size, level)", "p17_fw(lzmesh_u32_want(src, size, level), 6)", 2, "w32")
rep("lzmesh_h6_has_fresh6(src, size)", "p17_fw(lzmesh_h6_has_fresh6(src, size), 7)", 2, "wh6")

# --- u27_layout entry ---
rep("""int lzmesh_u27_layout(const uint8_t *src, size_t size, uint32_t *tokc,
                      uint32_t *litc, uint32_t *lenC, uint32_t *lenB,
                      uint32_t *modes, uint32_t *bo, uint32_t *fo,
                      uint32_t *minLong) {
    size_t pos, j;""",
    """int lzmesh_u27_layout(const uint8_t *src, size_t size, uint32_t *tokc,
                      uint32_t *litc, uint32_t *lenC, uint32_t *lenB,
                      uint32_t *modes, uint32_t *bo, uint32_t *fo,
                      uint32_t *minLong) {
    p17_u27lay++;
    size_t pos, j;""",
    1, "u27lay")

# --- tc calls + fires ---
rep("""                              const unsigned char *i5ts) {
    int tc = lzmesh_veb_tc();""",
    """                              const unsigned char *i5ts) {
    int tc = lzmesh_veb_tc();
    p17_tc_c++;""",
    1, "tcc")
rep("""    if ((tc & 1) && is_int1)
        return 1;""",
    """    if ((tc & 1) && is_int1) {
        p17_tc_f++;
        return 1;
    }""",
    1, "tcf1")
rep("""    if ((tc & 2) && ts_near)
        return 1;""",
    """    if ((tc & 2) && ts_near) {
        p17_tc_f++;
        return 1;
    }""",
    1, "tcf2")
rep("""        && (src[i] == 0u || src[i + 1u] == 0u || src[i + 2u] == 0u))
        return 1;""",
    """        && (src[i] == 0u || src[i + 1u] == 0u || src[i + 2u] == 0u)) {
        p17_tc_f++;
        return 1;
    }""",
    1, "tcf4")

# --- split calls by f1mid ---
rep("""                              lzmesh_h3_blk **out, int f1mid) {
    lzmesh_h3_blk *b = NULL;""",
    """                              lzmesh_h3_blk **out, int f1mid) {
    if (f1mid == 0)
        p17_sp0++;
    else if (f1mid == 1)
        p17_sp1++;
    else if (f1mid == 2)
        p17_sp2++;
    else
        p17_spx++;
    lzmesh_h3_blk *b = NULL;""",
    1, "spc")

# --- seacut arms: L9 FIRST (trailer disambiguates), then L5 / L1 ---
rep("""                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN)
                seacut = 1;
            if (Cb_new >= B) {""",
    """                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN) {
                p17_sea9++;
                seacut = 1;
            }
            if (Cb_new >= B) {""",
    1, "sea9")
rep("""                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN)
                seacut = 1;""",
    """                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_H3_SPLITMIN) {
                p17_sea5++;
                seacut = 1;
            }""",
    1, "sea5")
rep("""                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_YQUAD_L1REMAIN)
                seacut = 1;""",
    """                && (size_t)B - (size_t)Cb_new
                    >= (size_t)LZMESH_YQUAD_L1REMAIN) {
                p17_sea1++;
                seacut = 1;
            }""",
    1, "sea1")

# --- pass-2 agree: off-agree + full-struct agree ---
rep("""                    if (h3n2 == h3n) {
                        conv = 1;
                        for (j = 0u; j < h3n; j++) {
                            if (h3b2[j].off != h3b[j].off) {
                                conv = 0;
                                break;
                            }
                        }
                    }""",
    """                    p17_p2n++;
                    if (h3n2 == h3n) {
                        conv = 1;
                        for (j = 0u; j < h3n; j++) {
                            if (h3b2[j].off != h3b[j].off) {
                                conv = 0;
                                break;
                            }
                        }
                        if (conv) {
                            size_t _k;
                            int _full = 1;
                            p17_p2off++;
                            for (_k = 0u; _k < h3n; _k++) {
                                if (h3b2[_k].bs != h3b[_k].bs
                                    || h3b2[_k].start != h3b[_k].start
                                    || h3b2[_k].end != h3b[_k].end
                                    || h3b2[_k].term_run != h3b[_k].term_run) {
                                    _full = 0;
                                    break;
                                }
                            }
                            if (_full)
                                p17_p2full++;
                        } else {
                            p17_p2dis++;
                        }
                    } else {
                        p17_p2dis++;
                    }""",
    1, "p2agree")

open(P, "w").write(src)
print("BED-P17C-OK anchors=%d" % NTOT[0])
