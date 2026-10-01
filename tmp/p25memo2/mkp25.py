#!/usr/bin/env python3
"""p25-memo pin-cell sweep probe builder (p24probe + P25 knobs).

Builds tmp/p25memo/p25probe from COPIES of port sources (port/ untouched):
  enc_prov.c : lzmesh_enc.c + writer-class tags on big/small slots,
               per-slot store/read counts, win log to $LZMESH_PROV,
               duel-stage census + L9 r0-force short-circuit knob
               (LZMESH_P24_SHORTCUT=1), counters to $LZMESH_COUNT.
  dec_dump.c : lzmesh_dec.c + per-token take log to $LZMESH_DUMP.
Links both with port/src/port_cli.c (unchanged).

Writer classes: 0 NONE, 1 D_POS0, 2 D_LAZYPRE, 3 D_N2LIT, 4 D_PEEK,
5 D_SKIP, 6 D_TAKEM, 7 D_DRAINPM, 8 SPAN, 9 FLOOD, 10 SKIPBACK, 11 WIN2,
12 G6DIR, 13 G6SPAN, 14 G6WIN, 15 G6PM.

Byte-identity gate: p24probe enc/dec bytes must equal port_cli on all beds
(shortcut OFF); SHORTCUT=1 run must also be byte-identical (equivalence bed).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENC_SRC = os.path.join(WT, "port", "src", "lzmesh_enc.c")
DEC_SRC = os.path.join(WT, "port", "src", "lzmesh_dec.c")
CLI_SRC = os.path.join(WT, "port", "src", "port_cli.c")
INC = os.path.join(WT, "port", "include")
ENC_CP = os.path.join(HERE, "enc_p25.c")
DEC_CP = os.path.join(HERE, "dec_p25.c")
PROBE = os.path.join(HERE, "p25probe")


def rep1(src, old, new, tag):
    n = src.count(old)
    assert n == 1, f"{tag}: anchor x{n}, want 1"
    return src.replace(old, new, 1)


def repN(src, old, new, want, tag):
    n = src.count(old)
    assert n == want, f"{tag}: anchor x{n}, want {want}"
    return src.replace(old, new)


def spanof(src, start_anchor, end_anchor, tag):
    a = src.index(start_anchor)
    b = src.index(end_anchor, a + len(start_anchor))
    return a, b, src[a:b]


def main():
    enc = open(ENC_SRC).read()
    dec = open(DEC_SRC).read()

    # ---------- dec_dump.c ----------
    dec = rep1(dec, '#include "lzmesh.h"',
               '#include "lzmesh.h"\n#include <stdio.h>\n#include <stdlib.h>',
               "dec-includes")
    dec = rep1(dec, '/* P3-N2: NEON match-copy fast path switch.',
               'static FILE *lz_dump_f = NULL;\n'
               '__attribute__((constructor)) static void lz_dump_open(void) {\n'
               '    const char *p = getenv("LZMESH_DUMP");\n'
               '    if (p != NULL && *p != \'\\0\') lz_dump_f = fopen(p, "w");\n'
               '}\n'
               '__attribute__((destructor)) static void lz_dump_close(void) {\n'
               '    if (lz_dump_f != NULL) fclose(lz_dump_f);\n'
               '}\n'
               '/* P3-N2: NEON match-copy fast path switch.',
               "dec-globals")
    dec = rep1(dec,
               "                               int is_first_block, int *cap_hit) {\n"
               "    uint32_t modes;",
               "                               int is_first_block, int *cap_hit) {\n"
               "    uint32_t modes;\n"
               "    if (lz_dump_f != NULL)\n"
               '        fprintf(lz_dump_f, "B %lu %u\\n", (unsigned long)w_tot, ds);',
               "dec-blockhdr")
    dec = rep1(dec,
               "        lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
               "        wblk += take;\n"
               "        /* u6i DEC-MTF",
               "        { size_t wpre = wblk;\n"
               "        lz_u3_match_copy(dst, w_tot + wblk, d, take);\n"
               "        if (lz_dump_f != NULL)\n"
               '            fprintf(lz_dump_f, "M %lu %lu %u %lu %u\\n",\n'
               "                    (unsigned long)w_tot, (unsigned long)wpre,\n"
               "                    d, (unsigned long)take, sel);\n"
               "        wblk += take; }\n"
               "        /* u6i DEC-MTF",
               "dec-matchlog")
    open(DEC_CP, "w").write(dec)

    # ---------- enc_prov.c globals ----------
    enc = rep1(enc, '#include <stdlib.h>',
               '#include <stdlib.h>\n'
               '/* P24-PROV: writer-class tags + provenance (memo-owned). */\n'
               'static unsigned char p24_tb[(size_t)1 << 21];\n'
               'static unsigned char p24_ts[1 << 12];\n'
               'static unsigned p24_nb[(size_t)1 << 21];\n'
               'static unsigned p24_ns[1 << 12];\n'
               'static unsigned p24_rb[(size_t)1 << 21];\n'
               'static unsigned p24_rs[1 << 12];\n'
               'static unsigned p24_wcls = 0u;\n'
               'static unsigned p24_hblast = 0u;\n'
               'static int p24_cw1 = 0;\n'
               'static int p24_shortcut = 0;\n'
               'static int p25_nopeek = 0;\n'
               'static int p25_nopeek_cw = 0;\n'
               'static int p25_nopeek_nc = 0;\n'
               'static int p25_wonly = 0;\n'
               'static unsigned long long p24_st[16];\n'
               'static unsigned long long p24_rd[16];\n'
               'static unsigned long long p24_hit[16][4];\n'
               'static unsigned long long p24_sfail[4];\n'
               'static unsigned long long p24_w9win = 0;\n'
               'static unsigned long long p24_lazy = 0, p24_r0h = 0;\n'
               'static unsigned long long p24_hh = 0, p24_r0w = 0;\n'
               'static unsigned long long p24_hw = 0, p24_n2w = 0;\n'
               'static unsigned long long p24_skipped = 0;\n'
               'static unsigned long long p24_tceval = 0, p24_tcskip = 0;\n'
               'static unsigned long long p24_tcfire = 0;\n'
               'static FILE *p24_logf = NULL;\n'
               '__attribute__((constructor)) static void p24_open(void) {\n'
               '    const char *p = getenv("LZMESH_PROV");\n'
               '    if (p != NULL && *p != \'\\0\') p24_logf = fopen(p, "w");\n'
               '    { const char *e = getenv("LZMESH_P24_SHORTCUT");\n'
               '      p24_shortcut = (e != NULL && *e != \'\\0\'\n'
               '                      && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P25_NOPEEK");\n'
               '      p25_nopeek = (e != NULL && *e != \'\\0\'\n'
               '                    && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P25_NOPEEK_CW");\n'
               '      p25_nopeek_cw = (e != NULL && *e != \'\\0\'\n'
               '                       && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P25_NOPEEK_NC");\n'
               '      p25_nopeek_nc = (e != NULL && *e != \'\\0\'\n'
               '                       && atoi(e) != 0) ? 1 : 0; }\n'
               '    { const char *e = getenv("LZMESH_P25_WONLY");\n'
               '      p25_wonly = (e != NULL && *e != \'\\0\'\n'
               '                   && atoi(e) != 0) ? 1 : 0; }\n'
               '}\n'
               'static void p24_tagB(unsigned s, unsigned cls, unsigned ins) {\n'
               '    p24_tb[s] = (unsigned char)cls; p24_nb[s]++;\n'
               '    if (cls < 16u) p24_st[cls]++;\n'
               '    if (p24_logf != NULL && !p25_wonly) fprintf(p24_logf, "S 1 %u %u %u\\n", s, cls, ins); }\n'
               'static void p24_tagS(unsigned s, unsigned cls, unsigned ins) {\n'
               '    p24_ts[s] = (unsigned char)cls; p24_ns[s]++;\n'
               '    if (cls < 16u) p24_st[cls]++;\n'
               '    if (p24_logf != NULL && !p25_wonly) fprintf(p24_logf, "S 0 %u %u %u\\n", s, cls, ins); }\n'
               'static void p24_rdB(unsigned s) {\n'
               '    unsigned c = p24_tb[s]; p24_rb[s]++;\n'
               '    if (c < 16u) p24_rd[c]++;\n'
               '    if (p24_logf != NULL && !p25_wonly) fprintf(p24_logf, "R 1 %u\\n", s); }\n'
               'static void p24_rdS(unsigned s) {\n'
               '    unsigned c = p24_ts[s]; p24_rs[s]++;\n'
               '    if (c < 16u) p24_rd[c]++;\n'
               '    if (p24_logf != NULL && !p25_wonly) fprintf(p24_logf, "R 0 %u\\n", s); }\n'
               'static void p24_hitB(unsigned s, unsigned leg, unsigned pos,\n'
               '                     unsigned q, unsigned ln, unsigned dist,\n'
               '                     int relax) {\n'
               '    unsigned c = p24_tb[s];\n'
               '    if (c < 16u && leg < 4u) p24_hit[c][leg]++;\n'
               '    if (p24_logf != NULL) fprintf(p24_logf, "W %u %u %u %u '
               '%u %u %d\\n", pos, leg, c, q, ln, dist, relax); }\n'
               'static void p24_hitS(unsigned s, unsigned leg, unsigned pos,\n'
               '                     unsigned q, unsigned ln, unsigned dist,\n'
               '                     int relax) {\n'
               '    unsigned c = p24_ts[s];\n'
               '    if (c < 16u && leg < 4u) p24_hit[c][leg]++;\n'
               '    if (p24_logf != NULL) fprintf(p24_logf, "W %u %u %u %u '
               '%u %u %d\\n", pos, leg, c, q, ln, dist, relax); }\n'
               'static void p24_reset_tags(void) {\n'
               '    if (p24_logf != NULL && !p25_wonly) fprintf(p24_logf, "C\\n");\n'
               '    memset(p24_tb, 0, sizeof p24_tb);\n'
               '    memset(p24_ts, 0, sizeof p24_ts);\n'
               '    memset(p24_nb, 0, sizeof p24_nb);\n'
               '    memset(p24_ns, 0, sizeof p24_ns);\n'
               '    memset(p24_rb, 0, sizeof p24_rb);\n'
               '    memset(p24_rs, 0, sizeof p24_rs); }\n'
               '__attribute__((destructor)) static void p24_dump(void) {\n'
               '    const char *p = getenv("LZMESH_COUNT");\n'
               '    FILE *f; unsigned u, c;\n'
               '    unsigned long long sl[16] = {0}, rd[16] = {0};\n'
               '    size_t nb = (p24_hblast > 0u && p24_hblast < 32u)\n'
               '        ? ((size_t)1u << p24_hblast) : 0u;\n'
               '    for (u = 0; u < nb; u++)\n'
               '        if (p24_nb[u] > 0u) {\n'
               '            c = p24_tb[u]; if (c < 16u) {\n'
               '                sl[c]++; if (p24_rb[u] > 0u) rd[c]++; } }\n'
               '    for (u = 0; u < (1u << 12); u++)\n'
               '        if (p24_ns[u] > 0u) {\n'
               '            c = p24_ts[u]; if (c < 16u) {\n'
               '                sl[c]++; if (p24_rs[u] > 0u) rd[c]++; } }\n'
               '    if (p24_logf != NULL) fclose(p24_logf);\n'
               '    if (p == NULL || *p == \'\\0\') return;\n'
               '    f = fopen(p, "w"); if (f == NULL) return;\n'
               '    for (c = 0; c < 16u; c++)\n'
               '        fprintf(f, "st\\t%u\\t%llu\\n", c, p24_st[c]);\n'
               '    for (c = 0; c < 16u; c++)\n'
               '        fprintf(f, "rd\\t%u\\t%llu\\n", c, p24_rd[c]);\n'
               '    for (c = 0; c < 16u; c++) { unsigned l;\n'
               '        for (l = 1; l < 4u; l++)\n'
               '            fprintf(f, "hit\\t%u\\t%u\\t%llu\\n", c, l,\n'
               '                    p24_hit[c][l]); }\n'
               '    for (c = 1; c < 4u; c++)\n'
               '        fprintf(f, "sfail\\t%u\\t%llu\\n", c, p24_sfail[c]);\n'
               '    for (c = 0; c < 16u; c++)\n'
               '        fprintf(f, "scan\\t%u\\t%llu\\t%llu\\n", c, sl[c],\n'
               '                rd[c]);\n'
               '    fprintf(f, "duel\\t%llu\\t%llu\\t%llu\\t%llu\\t%llu\\t'
               '%llu\\t%llu\\t%llu\\n", p24_lazy, p24_r0h, p24_hh,\n'
               '            p24_r0w, p24_hw, p24_n2w, p24_w9win,\n'
               '            p24_skipped);\n'
               '    fprintf(f, "tc\\t%llu\\t%llu\\t%llu\\n", p24_tceval,\n'
               '            p24_tcskip, p24_tcfire);\n'
               '    fclose(f); }\n',
               "enc-globals")

    # ---------- tag reset at table init ----------
    enc = rep1(enc,
               "        memset(small, 0xFF,\n"
               "               (size_t)LZMESH_U2_H3SIZE * sizeof *small);",
               "        memset(small, 0xFF,\n"
               "               (size_t)LZMESH_U2_H3SIZE * sizeof *small);\n"
               "        p24_hblast = hb; p24_reset_tags();",
               "enc-tagreset")

    # ---------- i5_direct: tag writes with p24_wcls ----------
    a, b, dsp = spanof(enc, "static void lzmesh_i5_direct",
                       "/* YF fwd decl", "dspan")
    dsp = rep1(dsp, "        small[s3] = (uint32_t)pos;",
               "        { small[s3] = (uint32_t)pos; p24_tagS(s3, p24_wcls, (unsigned)pos); }",
               "ddir-s3")
    dsp = rep1(dsp, "        big[s] = (uint32_t)pos;",
               "        { big[s] = (uint32_t)pos; p24_tagB(s, p24_wcls, (unsigned)pos); }",
               "ddir-s")
    dsp = rep1(dsp, "        big[s1] = (uint32_t)pos;",
               "        { big[s1] = (uint32_t)pos; p24_tagB(s1, p24_wcls, (unsigned)pos); }",
               "ddir-s1")
    enc = enc[:a] + dsp + enc[b:]

    # ---------- i5_span: class 8 ----------
    a, b, ssp = spanof(enc, "static void lzmesh_i5_span",
                       "/* I5 flood (L9)", "sspan")
    ssp = rep1(ssp, "            small[s] = (uint32_t)i;",
               "            { small[s] = (uint32_t)i; p24_tagS(s, 8u, (unsigned)i); }",
               "span-s")
    ssp = rep1(ssp, "            big[s] = (uint32_t)i;",
               "            { big[s] = (uint32_t)i; p24_tagB(s, 8u, (unsigned)i); }",
               "span-b")
    ssp = rep1(ssp, "                big[s1] = (uint32_t)i;",
               "                { big[s1] = (uint32_t)i; p24_tagB(s1, 8u, (unsigned)i); }",
               "span-b1")
    enc = enc[:a] + ssp + enc[b:]

    # ---------- i5_flood: class 9 ----------
    a, b, fsp = spanof(enc, "static size_t lzmesh_i5_flood",
                       "/* I5 walk-skip backfill", "fspan")
    fsp = rep1(fsp, "                small[s] = (uint32_t)i;",
               "                { small[s] = (uint32_t)i; p24_tagS(s, 9u, (unsigned)i); }",
               "flood-s")
    fsp = repN(fsp, "                big[s] = (uint32_t)i;",
               "                { big[s] = (uint32_t)i; p24_tagB(s, 9u, (unsigned)i); }",
               2, "flood-b")
    enc = enc[:a] + fsp + enc[b:]

    # ---------- i5_skipback: class 10 ----------
    a, b, ksp = spanof(enc, "static void lzmesh_i5_skipback",
                       "/* I5 catchup (L9)", "kspan")
    ksp = repN(ksp, "            big[s] = (uint32_t)i;",
               "            { big[s] = (uint32_t)i; p24_tagB(s, 10u, (unsigned)i); }",
               2, "skip-b")
    enc = enc[:a] + ksp + enc[b:]

    # ---------- i5_catchup win2: class 11 ----------
    a, b, wsp = spanof(enc, "static void lzmesh_i5_catchup",
                       "/* === T4 L9 span-lag", "wspan")
    wsp = rep1(wsp, "                big[s] = (uint32_t)i;",
               "                { big[s] = (uint32_t)i; p24_tagB(s, 11u, (unsigned)i); }",
               "win2-b")
    enc = enc[:a] + wsp + enc[b:]

    # ---------- g6_store / g6_store_big: tag with p24_wcls ----------
    a, b, gsp = spanof(enc, "static void lzmesh_u37_g6_store(uint32_t",
                       "/* H1 big-only store", "gspan")
    gsp = rep1(gsp,
               "        small[lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu))] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu));"
               " small[p24_s] = (uint32_t)ins; p24_tagS(p24_s, p24_wcls, (unsigned)ins); }",
               "g6-s-fast")
    gsp = rep1(gsp,
               "        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6-b2-fast")
    gsp = rep1(gsp,
               "        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6-b1-fast")
    gsp = rep1(gsp,
               "        small[lzmesh_u2_h3(\n"
               "            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(src + ins, 3u));"
               " small[p24_s] = (uint32_t)ins; p24_tagS(p24_s, p24_wcls, (unsigned)ins); }",
               "g6-s-tail")
    gsp = rep1(gsp,
               "        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n"
               "                         hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u), hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6-b2-tail")
    gsp = rep1(gsp,
               "        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n"
               "                         hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u), hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6-b1-tail")
    enc = enc[:a] + gsp + enc[b:]

    a, b, gbsp = spanof(enc, "static void lzmesh_u37_g6_store_big",
                        "/* S2 MX chain link", "gbspan")
    gbsp = rep1(gbsp,
               "        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6b-b2-fast")
    gbsp = rep1(gbsp,
               "        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6b-b1-fast")
    gbsp = rep1(gbsp,
               "        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n"
               "                         hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u), hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6b-b2-tail")
    gbsp = rep1(gbsp,
               "        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n"
               "                         hb)] = (uint32_t)ins;",
               "        { uint32_t p24_s = lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u), hb);"
               " big[p24_s] = (uint32_t)ins; p24_tagB(p24_s, p24_wcls, (unsigned)ins); }",
               "g6b-b1-tail")
    enc = enc[:a] + gbsp + enc[b:]

    # ---------- writer-class sets at i5_direct call sites (L9) ----------
    enc = rep1(enc, "lzmesh_i5_direct(big, small, src, size, p->pm, hb, 0u, md,",
               "p24_wcls = 7u, lzmesh_i5_direct(big, small, src, size, p->pm, hb, 0u, md,",
               "cs-drainpm")
    enc = rep1(enc, "lzmesh_i5_direct(big, small, src, size, 0u, hb, 0u, &i5md,",
               "p24_wcls = 1u, lzmesh_i5_direct(big, small, src, size, 0u, hb, 0u, &i5md,",
               "cs-pos0")
    enc = rep1(enc, "lzmesh_i5_direct(big, small, src, size, pos, hb, 0u,",
               "p24_wcls = 2u, lzmesh_i5_direct(big, small, src, size, pos, hb, 0u,",
               "cs-lazypre")
    enc = rep1(enc, "lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,",
               "p24_wcls = 3u, lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,",
               "cs-n2lit")
    enc = rep1(enc, "                lzmesh_i5_direct(big, small, src, size, f3_pp, hb, f3_le,\n"
               "                                 &i5md, i5m, i5ts);",
               "                if (!p25_nopeek && !(p25_nopeek_cw && chal_win)\n"
               "                    && !(p25_nopeek_nc && !chal_win)) {\n"
               "                    p24_wcls = 4u;\n"
               "                    lzmesh_i5_direct(big, small, src, size, f3_pp, hb, f3_le,\n"
               "                                     &i5md, i5m, i5ts);\n"
               "                }",
               "cs-peek")
    enc = rep1(enc, "lzmesh_i5_direct(big, small, src, size, pos, hb, last_end,",
               "p24_wcls = 5u, lzmesh_i5_direct(big, small, src, size, pos, hb, last_end,",
               "cs-skip")
    enc = repN(enc, "lzmesh_i5_direct(big, small, src, size, m, hb, 0u,",
               "p24_wcls = 6u, lzmesh_i5_direct(big, small, src, size, m, hb, 0u,",
               2, "cs-takem")

    # ---------- writer-class sets at g6 call sites (L5) ----------
    enc = rep1(enc, "lzmesh_u37_g6_store(big, small, src, size, pos, hb);",
               "p24_wcls = 12u, lzmesh_u37_g6_store(big, small, src, size, pos, hb);",
               "cs-g6dir")
    enc = repN(enc, "lzmesh_u37_g6_store(big, small, src, size, i, hb);",
               "p24_wcls = 13u, lzmesh_u37_g6_store(big, small, src, size, i, hb);",
               2, "cs-g6span")
    enc = rep1(enc, "lzmesh_u37_g6_store(big, small, src, size, p->pm, hb);",
               "p24_wcls = 15u, lzmesh_u37_g6_store(big, small, src, size, p->pm, hb);",
               "cs-g6pm")
    enc = repN(enc, "lzmesh_u37_g6_store_big(big, src, size, i, hb);",
               "p24_wcls = 14u, lzmesh_u37_g6_store_big(big, src, size, i, hb);",
               2, "cs-g6win")
    # T2 SPAN40 pm-immediate (two-line call, x3 identical)
    t2old = ("lzmesh_u37_g6_store(big, small, src, size,\n"
             "                                                k2e.pm, hb);")
    n_t2 = enc.count(t2old)
    if n_t2 != 3:
        # fall back: show actual shapes
        import re
        shapes = sorted(set(re.findall(
            r"lzmesh_u37_g6_store\(big, small, src, size,\n\s*k2e\.pm, hb\);",
            enc)))
        raise AssertionError(f"cs-t2pm: shapes={shapes}")
    enc = enc.replace(t2old, "p24_wcls = 12u, " + t2old)

    # ---------- slot_best read hooks ----------
    a, b, ssp = spanof(enc, "static int lzmesh_u37_slot_best(",
                       "static int lzmesh_u37_best(", "rspan")
    t12 = ("            *blen = ln;\n            *bdist = dist;\n"
           "            return 1;")
    assert ssp.count(t12) == 2, f"h1/h2 wins x{ssp.count(t12)}"
    i1 = ssp.index(t12)
    ssp = (ssp[:i1]
           + "            { uint32_t p24_h = lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)"
           " : lzmesh_u2_load_n(src + pos, 7u), hb);"
           " p24_hitB(p24_h, 1u, (unsigned)pos, q, ln, dist, relax); }\n"
           + ssp[i1:])
    i2 = ssp.index(t12, i1 + len(t12) + 200)
    ssp = (ssp[:i2]
           + "            { uint32_t p24_h = lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)"
           " : lzmesh_u2_load_n(src + pos, 5u), hb);"
           " p24_hitB(p24_h, 2u, (unsigned)pos, q, ln, dist, relax); }\n"
           + ssp[i2:])
    t3 = ("                *blen = ln;\n                *bdist = dist;\n"
          "                return 1;")
    ssp = rep1(ssp, t3,
               "                { p24_hitS(s, 3u, (unsigned)pos, q, ln, dist, relax); }\n"
               + t3, "r-h3win")
    sf = "return 0; /* strict: winner fail = miss */"
    assert ssp.count(sf) == 2, f"sfail x{ssp.count(sf)}"
    j1 = ssp.index(sf)
    ssp = (ssp[:j1] + "{ p24_sfail[1u]++; return 0; } /* strict: winner fail = miss */"
           + ssp[j1 + len(sf):])
    j2 = ssp.index(sf, j1 + 10)
    ssp = (ssp[:j2] + "{ p24_sfail[2u]++; return 0; } /* strict: winner fail = miss */"
           + ssp[j2 + len(sf):])
    ssp = rep1(ssp,
               "            if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))\n"
               "                return 0;",
               "            if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))\n"
               "                { p24_sfail[3u]++; return 0; }",
               "r-h3sfail")
    ssp = rep1(ssp,
               "                    *bdist = dist;\n"
               "                    if (lzmesh_w9_taketrace_on())",
               "                    *bdist = dist;\n"
               "                    { p24_w9win++; }\n"
               "                    if (lzmesh_w9_taketrace_on())",
               "r-w9win")
    # leg-read hooks (every slot examination, wins AND miss-continues)
    ssp = rep1(ssp,
               "        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n"
               "                                       : lzmesh_u2_load_n(src + pos, 7u),\n"
               "                             hb)];",
               "        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)\n"
               "                                       : lzmesh_u2_load_n(src + pos, 7u),\n"
               "                             hb)];\n"
               "        { uint32_t p24_r = lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)"
               " : lzmesh_u2_load_n(src + pos, 7u), hb); p24_rdB(p24_r); }",
               "r-h1read")
    ssp = rep1(ssp,
               "        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n"
               "                                       : lzmesh_u2_load_n(src + pos, 5u),\n"
               "                             hb)];",
               "        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)\n"
               "                                       : lzmesh_u2_load_n(src + pos, 5u),\n"
               "                             hb)];\n"
               "        { uint32_t p24_r = lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)"
               " : lzmesh_u2_load_n(src + pos, 5u), hb); p24_rdB(p24_r); }",
               "r-h2read")
    ssp = rep1(ssp, "        q = small[s];",
               "        q = small[s];\n        { p24_rdS(s); }",
               "r-h3read")
    enc = enc[:a] + ssp + enc[b:]

    # ---------- duel-stage census + shortcut knob ----------
    enc = rep1(enc,
               "            if (level == 1)\n"
               "                hhave = lzmesh_s2_mx_best(src, size, pos + 1u, head,",
               "            if (p24_shortcut && level == 9 && r0have && r0len >= 3u && r0len >= clen) {"
               " hhave = 0; p24_skipped++; }\n"
               "            else if (level == 1)\n"
               "                hhave = lzmesh_s2_mx_best(src, size, pos + 1u, head,",
               "duel-shortcut")
    enc = rep1(enc, "            /* M4 +2 leg (L9 only)",
               "            { p24_lazy++; if (r0have) p24_r0h++; if (hhave) p24_hh++;"
               " p24_cw1 = chal_win;"
               " if (chal_win && cis_rep) p24_r0w++; else if (chal_win) p24_hw++; }\n"
               "            /* M4 +2 leg (L9 only)",
               "duel-census1")
    enc = rep1(enc, "            /* T4: L9 peek direct-stores peek pos (LANE-T4)",
               "            { if (chal_win && !p24_cw1) p24_n2w++; }\n"
               "            /* T4: L9 peek direct-stores peek pos (LANE-T4)",
               "duel-census2")
    enc = rep1(enc,
               "            if (level == 9 && lzmesh_t4_peek_on() && pos != f3_pp + 1u",
               "            { p24_tceval++; if (lzmesh_tc_peekrep_on() && chal_win && cis_rep"
               " && cdist > 19u) p24_tcskip++;"
               " if (p24_logf != NULL) fprintf(p24_logf, \"D %u %u %d %d %d %d %u %u\\n\","
               " (unsigned)f3_pp, (unsigned)pos, !!r0have, !!hhave,"
               " !!chal_win, !!cis_rep, cdist,"
               " (unsigned)(lzmesh_tc_peekrep_on() && chal_win && cis_rep && cdist > 19u)); }\n"
               "            if (level == 9 && lzmesh_t4_peek_on() && pos != f3_pp + 1u",
               "tc-eval")
    enc = rep1(enc, "                size_t f3_le = chal_win ? 0u : f3_pp;",
               "                size_t f3_le = chal_win ? 0u : f3_pp; p24_tcfire++;"
               " if (p24_logf != NULL) fprintf(p24_logf, \"F %u\\n\", (unsigned)f3_pp);",
               "tc-fire")

    open(ENC_CP, "w").write(enc)

    # ---------- compile ----------
    cmd = ["cc", "-O2", "-std=c11", "-Wall", "-I", INC, "-o", PROBE,
           ENC_CP, DEC_CP, CLI_SRC]
    print("CC " + " ".join(cmd), flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(p.stdout.decode()[-2000:], flush=True)
    print(p.stderr.decode()[-4000:], flush=True)
    if p.returncode != 0:
        sys.exit(f"COMPILE FAIL rc={p.returncode}")
    print("BUILT " + PROBE, flush=True)


if __name__ == "__main__":
    sys.exit(main())

