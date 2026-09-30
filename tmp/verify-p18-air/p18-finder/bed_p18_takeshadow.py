#!/usr/bin/env python3
"""B-TAKESHADOW bed patch (p18-finder): take-level flood characterization.

Dual-table shadow (flood omitted; ADAPTED from P17 shadow_patch.py, 0 drift
on 26dd545a) + per-divergence-round fat rows (TSROW) + input tags (TSHDR) +
full div log (SHDIV, uncapped). Duel replay + K1-K5/LIVE classification is
OFFLINE (takeshadow_classify.py; live-replay self-check 100%).

Gates: anchors x1 + 0 warnings + bed==base IDENT 12/12 + FULL findings-match
(0 NEW 0 FIXED vs base battery) + div-total==360 FULL (P17 cross-check)
before any verdict.

Usage: bed_p18_takeshadow.py <src/lzmesh_enc.c>  (patches in place; copy first)
Env: LZMESH_TAKESHADOW=1 arms logging (unfixed behavior either way).
"""
import sys

GLOBALS = r"""
/* B-TAKESHADOW (p18-finder; scratch-only; live path untouched). Shadow
 * tables mirror every big/small/qlink store EXCEPT i5_flood's. */
static uint32_t sh_big[1u << 21];
static uint32_t sh_small[LZMESH_U2_H3SIZE];
static uint32_t *sh_sprev = NULL;
static size_t sh_sprev_cap = 0u;
static const uint32_t *sh_live_big = NULL;
static const uint32_t *sh_live_small = NULL;
static int sh_armed = 0;
static unsigned long long sh_q, sh_same, sh_occd, sh_div;
static unsigned long long sh_div1, sh_div5, sh_div9;
static unsigned long long sh_qcur, sh_qn1, sh_divcur, sh_divn1;
static int sh_site = 0;
/* round stash (per lazy-round duel replay, offline classified) */
static int sh_cur_ok; static size_t sh_cur_pos;
static int sh_cur_lr, sh_cur_sr;
static uint32_t sh_cur_llen, sh_cur_ldist, sh_cur_slen, sh_cur_sdist;
static int sh_n1_ok; static size_t sh_n1_pos;
static int sh_n1_lr, sh_n1_sr;
static uint32_t sh_n1_llen, sh_n1_ldist, sh_n1_slen, sh_n1_sdist;
static int sh_divn; static size_t sh_divpos[2]; static int sh_divsite[2];
static int sh_lane, sh_lazy, sh_n2eval;
static uint32_t sh_r0len, sh_r0dist, sh_n2len, sh_n2dist;
static int sh_n2have;
static size_t sh_prepos; static uint32_t sh_preclen, sh_prelr;
static uint32_t sh_j4b_live, sh_j4b_sh; static int sh_j4h_sh;
static uint32_t sh_fnv;
static unsigned long long sh_emit, sh_tshdr, sh_elane[4];
static void sh_storeB(uint32_t s, uint32_t v) {
    if (sh_armed && (size_t)s < (size_t)(1u << 21))
        sh_big[s] = v;
}
static void sh_storeS(uint32_t s, uint32_t v) {
    if (sh_armed && (size_t)s < (size_t)LZMESH_U2_H3SIZE)
        sh_small[s] = v;
}
static void sh_link(size_t i, uint32_t cur) {
    if (sh_armed && sh_sprev != NULL && i < sh_sprev_cap)
        sh_sprev[i] = cur;
}
static uint32_t sh_fnv1a(const uint8_t *s, size_t n) {
    uint32_t h = 2166136261u;
    size_t i;
    for (i = 0u; i < n; i++) {
        h ^= s[i];
        h *= 16777619u;
    }
    return h;
}
static void sh_parse_reset(size_t nbig, const uint32_t *big,
                           const uint32_t *small, const uint8_t *src,
                           size_t size, int level, unsigned hb) {
    sh_armed = (getenv("LZMESH_TAKESHADOW") != NULL);
    sh_live_big = big;
    sh_live_small = small;
    if (!sh_armed)
        return;
    if (nbig > (size_t)(1u << 21))
        nbig = (size_t)(1u << 21);
    memset(sh_big, 0xFF, nbig * sizeof *sh_big);
    memset(sh_small, 0xFF, (size_t)LZMESH_U2_H3SIZE * sizeof *sh_small);
    sh_fnv = sh_fnv1a(src, size);
    sh_tshdr++;
    fprintf(stderr, "TSHDR fnv=%08x n=%u hb=%u lv=%d\n",
            sh_fnv, (unsigned)size, hb, level);
}
static void sh_sprev_reset(size_t size) {
    if (!sh_armed)
        return;
    if (sh_sprev_cap < size) {
        free(sh_sprev);
        sh_sprev = (uint32_t *)malloc((size > 0u ? size : 1u)
                                      * sizeof *sh_sprev);
        sh_sprev_cap = (sh_sprev == NULL) ? 0u : size;
    }
    if (sh_sprev != NULL)
        memset(sh_sprev, 0xFF, size * sizeof *sh_sprev);
    else
        sh_armed = 0;
}
static void sh_emit_row(int level, size_t pos, size_t litrun,
                        int chal_win, int cis_rep, int j4_hit, int outcome,
                        uint32_t take_len, uint32_t take_dist, int take_rep,
                        size_t step, const uint32_t recent[4]) {
    int k, hit = 0, curok, n1ok;
    size_t n1exp;
    if (!sh_armed)
        return;
    for (k = 0; k < 2 && k < sh_divn; k++) {
        if (sh_divpos[k] == sh_prepos)
            hit = 1;
        if (sh_lazy && sh_divpos[k] == sh_prepos + 1u)
            hit = 1;
    }
    sh_divn = 0; /* consume-on-emit */
    if (!hit)
        return;
    curok = (sh_cur_ok && sh_cur_pos == sh_prepos) ? 1 : 0;
    n1exp = sh_prepos + 1u - (j4_hit ? sh_j4b_live : 0u);
    n1ok = (!j4_hit && sh_lazy && sh_n1_ok && sh_n1_pos == n1exp) ? 1 : 0;
    sh_emit++;
    if (sh_lane >= 0 && sh_lane <= 3)
        sh_elane[sh_lane]++;
    fprintf(stderr,
        "TSROW lv=%d pos=%u out=%d lane=%d chaw=%d crep=%d j4h=%d j4b=%u j4hs=%d j4bs=%u lazy=%d "
        "curL=%d,%u,%u curS=%d,%u,%u curok=%d "
        "n1r0=%u,%u n1hL=%d,%u,%u n1hS=%d,%u,%u n1ok=%d "
        "n2=%u,%u n2e=%d n2h=%d take=%u,%u,%d lr=%u step=%u rec=%u,%u,%u,%u pre=%u,%u,%u fnv=%08x\n",
        level, (unsigned)pos, outcome, sh_lane, chal_win, cis_rep, j4_hit,
        sh_j4b_live, sh_j4h_sh, sh_j4b_sh, sh_lazy,
        sh_cur_lr, sh_cur_llen, sh_cur_ldist,
        sh_cur_sr, sh_cur_slen, sh_cur_sdist, curok,
        sh_r0len, sh_r0dist,
        sh_n1_lr, sh_n1_llen, sh_n1_ldist,
        sh_n1_sr, sh_n1_slen, sh_n1_sdist, n1ok,
        sh_n2len, sh_n2dist, sh_n2eval, sh_n2have,
        take_len, take_dist, take_rep, (unsigned)litrun, (unsigned)step,
        recent[0], recent[1], recent[2], recent[3],
        (unsigned)sh_prepos, sh_preclen, sh_prelr, sh_fnv);
}
static void sh_round_reset(void) {
    sh_cur_ok = 0; sh_n1_ok = 0;
    sh_divn = 0; sh_lane = 0; sh_lazy = 0;
    sh_n2eval = 0; sh_n2have = 0; sh_n2len = 0u; sh_n2dist = 0u;
    sh_r0len = 0u; sh_r0dist = 0u;
    sh_j4b_live = 0u; sh_j4b_sh = 0u; sh_j4h_sh = 0;
}
static void sh_dump(void) {
    if (getenv("LZMESH_TAKESHADOW") == NULL)
        return;
    fprintf(stderr,
        "P18TAKE q=%llu same=%llu occdiff_same=%llu div=%llu"
        " div1=%llu div5=%llu div9=%llu qcur=%llu qn1=%llu"
        " divcur=%llu divn1=%llu emit=%llu tshdr=%llu"
        " elane=%llu,%llu,%llu,%llu\n",
        sh_q, sh_same, sh_occd, sh_div, sh_div1, sh_div5, sh_div9,
        sh_qcur, sh_qn1, sh_divcur, sh_divn1, sh_emit, sh_tshdr,
        sh_elane[0], sh_elane[1], sh_elane[2], sh_elane[3]);
}
__attribute__((constructor)) static void sh_reg(void) {
    atexit(sh_dump);
}
"""

WRAP = r"""
static int lzmesh_u37_slot_best(const uint8_t *src, size_t size, size_t pos,
                                const uint32_t *big, const uint32_t *small,
                                unsigned hb,
                                uint32_t *blen, uint32_t *bdist,
                                int relax, const uint32_t *sprev, int level,
                                const unsigned char *i5v,
                                const unsigned char *ycon,
                                const unsigned char *ywin) {
    if (sh_armed && big == sh_live_big && small == sh_live_small) {
        uint32_t llen = 0u, ldist = 0u, slen = 0u, sdist = 0u;
        const uint32_t *shp = NULL;
        int lr, sr, occd = 0;
        lr = lzmesh_u37_slot_best_live(src, size, pos, big, small, hb,
                                       &llen, &ldist, relax, sprev, level,
                                       i5v, ycon, ywin);
        if (sprev != NULL && sh_sprev != NULL)
            shp = (const uint32_t *)sh_sprev;
        sr = lzmesh_u37_slot_best_live(src, size, pos, sh_big, sh_small, hb,
                                       &slen, &sdist, relax, shp, level,
                                       i5v, ycon, ywin);
        if (pos + 7u <= size) {
            uint32_t t = lzmesh_u2_h1(lzmesh_u2_load_n(src + pos, 7u), hb);
            if ((size_t)t < (size_t)(1u << 21) && big[t] != sh_big[t])
                occd = 1;
        }
        if (pos + 5u <= size) {
            uint32_t t = lzmesh_u2_h2(lzmesh_u2_load_n(src + pos, 5u), hb);
            if ((size_t)t < (size_t)(1u << 21) && big[t] != sh_big[t])
                occd = 1;
        }
        if (pos + 3u <= size) {
            uint32_t t = lzmesh_u2_h3(
                (uint32_t)lzmesh_u2_load_n(src + pos, 3u));
            if ((size_t)t < (size_t)LZMESH_U2_H3SIZE && small[t] != sh_small[t])
                occd = 1;
        }
        sh_q++;
        if (sh_site == 1) {
            sh_qcur++;
            sh_cur_ok = 1; sh_cur_pos = pos;
            sh_cur_lr = lr; sh_cur_sr = sr;
            sh_cur_llen = llen; sh_cur_ldist = ldist;
            sh_cur_slen = slen; sh_cur_sdist = sdist;
        } else if (sh_site == 2) {
            sh_qn1++;
            sh_n1_ok = 1; sh_n1_pos = pos;
            sh_n1_lr = lr; sh_n1_sr = sr;
            sh_n1_llen = llen; sh_n1_ldist = ldist;
            sh_n1_slen = slen; sh_n1_sdist = sdist;
        }
        if (lr == sr && llen == slen && ldist == sdist) {
            sh_same++;
            if (occd)
                sh_occd++;
        } else {
            sh_div++;
            if (level == 1)
                sh_div1++;
            else if (level == 5)
                sh_div5++;
            else if (level == 9)
                sh_div9++;
            if (sh_site == 1)
                sh_divcur++;
            else if (sh_site == 2)
                sh_divn1++;
            if (sh_divn < 2) {
                sh_divpos[sh_divn] = pos;
                sh_divsite[sh_divn] = sh_site;
            }
            sh_divn++;
            fprintf(stderr,
                "SHDIV lv=%d site=%d pos=%u live=(%d,%u,%u) sh=(%d,%u,%u) occd=%d\n",
                level, sh_site, (unsigned)pos, lr, llen, ldist, sr, slen,
                sdist, occd);
        }
        *blen = llen;
        *bdist = ldist;
        return lr;
    }
    return lzmesh_u37_slot_best_live(src, size, pos, big, small, hb, blen,
                                     bdist, relax, sprev, level, i5v, ycon,
                                     ywin);
}
"""

FWD = r"""
static void sh_storeB(uint32_t s, uint32_t v);
static void sh_storeS(uint32_t s, uint32_t v);
static void sh_link(size_t i, uint32_t cur);
static void sh_parse_reset(size_t nbig, const uint32_t *big,
                           const uint32_t *small, const uint8_t *src,
                           size_t size, int level, unsigned hb);
static void sh_sprev_reset(size_t size);
static void sh_emit_row(int level, size_t pos, size_t litrun,
                        int chal_win, int cis_rep, int j4_hit, int outcome,
                        uint32_t take_len, uint32_t take_dist, int take_rep,
                        size_t step, const uint32_t recent[4]);
static void sh_round_reset(void);
"""

J4SHADOW = r"""
        if (sh_armed && level == 9) {
            if (sh_cur_ok && sh_cur_pos == sh_prepos) {
                uint32_t sh_jb = 0u;
                if (sh_cur_sr && !cis_rep && lzmesh_wpins_l9j4_on()
                    && sh_prelr >= 1u
                    && !lzmesh_m1_long_take(9, sh_cur_slen)
                    && (size_t)sh_cur_sdist + 8u <= sh_prepos) {
                    sh_jb = lzmesh_u3_backext(src, sh_prepos, sh_cur_sdist);
                    if (sh_jb != 1u) {
                        if (sh_prelr == 1u && sh_jb >= 2u
                            && lzmesh_zduel_j4lit1_on())
                            sh_jb = 1u;
                        else
                            sh_jb = 0u;
                    }
                    if (sh_jb > 7u)
                        sh_jb = 7u;
                    if (sh_jb > sh_prelr)
                        sh_jb = sh_prelr;
                }
                sh_j4b_sh = sh_jb;
                sh_j4h_sh = (sh_jb > 0u) ? 1 : 0;
            } else {
                sh_j4b_sh = sh_j4b_live;
                sh_j4h_sh = j4_hit;
            }
        } else if (sh_armed) {
            sh_j4b_sh = sh_j4b_live;
            sh_j4h_sh = j4_hit;
        }
"""


def main():
    path = sys.argv[1]
    fails = []
    global_src = [open(path).read()]
    P = [
        # --- P17 base (0 drift on 26dd545a) ---
        ("/* G6 store: small[h3(3B)] then big[h2(5B)] then big[h1(7B)] (u2",
         FWD + "\n/* G6 store: small[h3(3B)] then big[h2(5B)] then big[h1(7B)] (u2", 1),
        ("static int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,",
         GLOBALS + "\nstatic int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,", 1),
        ("static int lzmesh_u37_slot_best(const uint8_t *src, size_t size, size_t pos,",
         "static int lzmesh_u37_slot_best_live(const uint8_t *src, size_t size, size_t pos,", 1),
        ("    }\n    return 0;\n}\n\n/* Cur-leg best: rep short-circuit",
         "    }\n    return 0;\n}\n" + WRAP + "\n/* Cur-leg best: rep short-circuit", 1),
        ("        if (lzmesh_u37_slot_best(src, size, pos, big, small, hb, blen,",
         "        sh_site = 1;\n        if (lzmesh_u37_slot_best(src, size, pos, big, small, hb, blen,", 1),
        ("            else\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,\n                                             small, hb, &hlen, &hdist,\n                                             (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0,\n                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);",
         "            else {\n                sh_site = 2;\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,\n                                             small, hb, &hlen, &hdist,\n                                             (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0,\n                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);\n            }", 1),
        ("        memset(small, 0xFF,\n               (size_t)LZMESH_U2_H3SIZE * sizeof *small);\n    }",
         "        memset(small, 0xFF,\n               (size_t)LZMESH_U2_H3SIZE * sizeof *small);\n        sh_parse_reset(nbig, big, small, src, size, level, hb);\n    }", 1),
        ("            memset(qlink, 0xFF, size * sizeof *qlink);",
         "            memset(qlink, 0xFF, size * sizeof *qlink);\n        sh_sprev_reset(size);", 1),
        ("        small[lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu))] = (uint32_t)ins;",
         "        small[lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu))] = (uint32_t)ins;\n        sh_storeS(lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)), (uint32_t)ins);", 1),
        ("        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;",
         "        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb), (uint32_t)ins);", 2),
        ("        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;",
         "        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb), (uint32_t)ins);", 2),
        ("    if (ins + 3u <= size)\n        small[lzmesh_u2_h3(\n            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;",
         "    if (ins + 3u <= size) {\n        small[lzmesh_u2_h3(\n            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;\n        sh_storeS(lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(src + ins, 3u)), (uint32_t)ins);\n    }", 1),
        ("    if (ins + 5u <= size)\n        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n                         hb)] = (uint32_t)ins;",
         "    if (ins + 5u <= size) {\n        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n                         hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u), hb), (uint32_t)ins);\n    }", 2),
        ("    if (ins + 7u <= size)\n        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n                         hb)] = (uint32_t)ins;",
         "    if (ins + 7u <= size) {\n        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n                         hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u), hb), (uint32_t)ins);\n    }", 2),
        ("            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            small[s3] = (uint32_t)pos;",
         "            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            sh_link(pos, cur);\n            small[s3] = (uint32_t)pos;\n            sh_storeS(s3, (uint32_t)pos);", 1),
        ("        big[s] = (uint32_t)pos;",
         "        big[s] = (uint32_t)pos;\n        sh_storeB(s, (uint32_t)pos);", 1),
        ("        big[s1] = (uint32_t)pos;",
         "        big[s1] = (uint32_t)pos;\n        sh_storeB(s1, (uint32_t)pos);", 1),
        ("            lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;",
         "            lzmesh_w9_prev_record(md->qlink, cur, i);\n            sh_link(i, cur);\n            small[s] = (uint32_t)i;\n            sh_storeS(s, (uint32_t)i);", 1),
        ("lzmesh_i5_tr(s, i, \"span\");\n            big[s] = (uint32_t)i;",
         "lzmesh_i5_tr(s, i, \"span\");\n            big[s] = (uint32_t)i;\n            sh_storeB(s, (uint32_t)i);", 1),
        ("lzmesh_i5_tr(s, i, \"skip2\");\n            big[s] = (uint32_t)i;",
         "lzmesh_i5_tr(s, i, \"skip2\");\n            big[s] = (uint32_t)i;\n            sh_storeB(s, (uint32_t)i);", 1),
        ("lzmesh_i5_tr(s, i, \"skip1\");\n            big[s] = (uint32_t)i;",
         "lzmesh_i5_tr(s, i, \"skip1\");\n            big[s] = (uint32_t)i;\n            sh_storeB(s, (uint32_t)i);", 1),
        ("                    lzmesh_i5_tr(s, i, \"win2\");\n                big[s] = (uint32_t)i;",
         "                    lzmesh_i5_tr(s, i, \"win2\");\n                big[s] = (uint32_t)i;\n                sh_storeB(s, (uint32_t)i);", 1),
        ("                big[s1] = (uint32_t)i;",
         "                big[s1] = (uint32_t)i;\n                sh_storeB(s1, (uint32_t)i);", 1),
        # --- P18 TAKESHADOW extensions ---
        # loop-top round reset
        ("    while (pos < size) {\n        uint32_t clen = 0u, cdist = 0u;",
         "    while (pos < size) {\n        sh_round_reset();\n        uint32_t clen = 0u, cdist = 0u;", 1),
        # J4 pre-saves
        ("        if (chave && !cis_rep && (level == 5 || level == 1",
         "        sh_prepos = pos; sh_preclen = clen; sh_prelr = litrun;\n        if (chave && !cis_rep && (level == 5 || level == 1", 1),
        # live J4-back stash
        ("                j4_hit = 1; /* extended: skip lazy, take now */",
         "                sh_j4b_live = j4back;\n                j4_hit = 1; /* extended: skip lazy, take now */", 1),
        # shadow J4 dual-run after live J4 block
        ("                j4_hit = 1; /* extended: skip lazy, take now */\n            }\n        }",
         "                j4_hit = 1; /* extended: skip lazy, take now */\n            }\n        }" + J4SHADOW, 1),
        # lazy-entry flag
        ("            && lzmesh_u3_lazy_on(level) && !j4_hit) {",
         "            && lzmesh_u3_lazy_on(level) && !j4_hit) {\n            sh_lazy = 1;", 1),
        # n1 r0 stash
        ("            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,\n                                         &r0len, &r0dist, level,\n                                         (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0);",
         "            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,\n                                         &r0len, &r0dist, level,\n                                         (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0);\n            sh_r0len = r0len; sh_r0dist = r0dist;", 1),
        # n2 hoist (L9; pure-call hoist, identical semantics)
        ("                if (lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,\n                                        &n2len, &n2dist, level,\n                                        lzmesh_u8_relax_on() ? 1 : 0)\n                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {",
         "                sh_n2have = lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,\n                                        &n2len, &n2dist, level,\n                                        lzmesh_u8_relax_on() ? 1 : 0);\n                sh_n2len = n2len; sh_n2dist = n2dist; sh_n2eval = 1;\n                if (sh_n2have\n                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {", 1),
        # lane stashes
        ("                cis_rep = 1;\n                chal_win = 1;\n            } else if (hhave",
         "                cis_rep = 1;\n                sh_lane = 1;\n                chal_win = 1;\n            } else if (hhave", 1),
        ("                cis_rep = 0;\n                chal_win = 1;\n            }\n            /* M4 +2 leg",
         "                cis_rep = 0;\n                sh_lane = 2;\n                chal_win = 1;\n            }\n            /* M4 +2 leg", 1),
        ("                    cis_rep = 1;\n                    chal_win = 1;\n                }\n            }\n            /* T4: L9 peek",
         "                    cis_rep = 1;\n                    sh_lane = 3;\n                    chal_win = 1;\n                }\n            }\n            /* T4: L9 peek", 1),
        ("                    chal_win = 1;\n                } else if (hhave",
         "                    sh_lane = 1;\n                    chal_win = 1;\n                } else if (hhave", 1),
        ("                    chal_win = 1;\n                }\n            } else if (r0have",
         "                    sh_lane = 2;\n                    chal_win = 1;\n                }\n            } else if (r0have", 1),
        # take emitter
        ("            toks[ntok].litrun = globrun; /* F1: global run (tiling) */",
         "            sh_emit_row(level, pos, litrun, chal_win, cis_rep, j4_hit, 1,\n                            clen, cdist, rep, 0u, recent);\n            toks[ntok].litrun = globrun; /* F1: global run (tiling) */", 1),
        # skip emitter
        ("            litrun += (uint32_t)step;",
         "            sh_emit_row(level, pos, litrun, chal_win, cis_rep, j4_hit, 0,\n                            0u, 0u, 0, step, recent);\n            litrun += (uint32_t)step;", 1),
    ]
    for i, (a, b, want) in enumerate(P):
        n = global_src[0].count(a)
        if n != want:
            fails.append("#%d want=%d got=%d :: %r" % (i, want, n, a[:100]))
            continue
        global_src[0] = global_src[0].replace(a, b)
    if fails:
        print("ANCHOR-FAILS:")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    open(path, "w").write(global_src[0])
    print("B-TAKESHADOW patched %d sites OK" % len(P))


if __name__ == "__main__":
    main()

