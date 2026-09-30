#!/usr/bin/env python3
"""P17-finder2 B-FLOODSHADOW: dual-table shadow (flood omitted), per-query
decision compare. Air scratch only.

Usage: python3 shadow_patch.py <enc.c> <port_cli.c>
Mirror every big/small/qlink store EXCEPT i5_flood's; wrap slot_best to run
live + shadow and compare (ret,len,dist). Dump under LZMESH_P17SHADOW=1.
Every anchor asserted; bed must be byte-identical to base with/without env.
"""
import sys

ENC, CLI = sys.argv[1], sys.argv[2]
fails = []


def patch(path, pairs):
    global fails
    s = open(path).read()
    for i, (find, rep, want) in enumerate(pairs):
        n = s.count(find)
        if n != want:
            fails.append("%s#%d: want=%d got=%d :: %r" % (path, i, want, n,
                                                          find[:90]))
            continue
        s = s.replace(find, rep)
    open(path, "w").write(s)


GLOBALS = r"""
/* P17-FINDER2 shadow (scratch-only; live path untouched). */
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
static void sh_parse_reset(size_t nbig, const uint32_t *big,
                           const uint32_t *small) {
    sh_armed = (getenv("LZMESH_P17SHADOW") != NULL);
    sh_live_big = big;
    sh_live_small = small;
    if (!sh_armed)
        return;
    if (nbig > (size_t)(1u << 21))
        nbig = (size_t)(1u << 21);
    memset(sh_big, 0xFF, nbig * sizeof *sh_big);
    memset(sh_small, 0xFF, (size_t)LZMESH_U2_H3SIZE * sizeof *sh_small);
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
void lzmesh_p17shadow_dump(void);
"""

DUMP = r"""
void lzmesh_p17shadow_dump(void) {
    if (getenv("LZMESH_P17SHADOW") == NULL)
        return;
    fprintf(stderr,
        "P17SHADOW q=%llu same=%llu occdiff_same=%llu div=%llu"
        " div1=%llu div5=%llu div9=%llu qcur=%llu qn1=%llu"
        " divcur=%llu divn1=%llu\n",
        sh_q, sh_same, sh_occd, sh_div, sh_div1, sh_div5, sh_div9,
        sh_qcur, sh_qn1, sh_divcur, sh_divn1);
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
        if (sh_site == 1)
            sh_qcur++;
        else if (sh_site == 2)
            sh_qn1++;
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
            if (sh_div <= 8u)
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
                           const uint32_t *small);
static void sh_sprev_reset(size_t size);
"""


def main():
    patch(ENC, [
        ("/* G6 store: small[h3(3B)] then big[h2(5B)] then big[h1(7B)] (u2",
         FWD + "\n/* G6 store: small[h3(3B)] then big[h2(5B)] then big[h1(7B)] (u2", 1),
    ])
    patch(ENC, [
        ("static int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,",
         GLOBALS + "\nstatic int lzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,", 1),
    ])
    patch(ENC, [
        ("void lzmesh_p17shadow_dump(void);",
         "void lzmesh_p17shadow_dump(void);\n" + DUMP, 1),
    ])
    # --- slot_best rename + wrapper ---
    patch(ENC, [
        ("static int lzmesh_u37_slot_best(const uint8_t *src, size_t size, size_t pos,",
         "static int lzmesh_u37_slot_best_live(const uint8_t *src, size_t size, size_t pos,", 1),
        ("    }\n    return 0;\n}\n\n/* Cur-leg best: rep short-circuit",
         "    }\n    return 0;\n}\n" + WRAP + "\n/* Cur-leg best: rep short-circuit", 1),
    ])
    # --- site tags (1=cur via u37_best, 2=n1 direct peek) ---
    patch(ENC, [
        ("        if (lzmesh_u37_slot_best(src, size, pos, big, small, hb, blen,",
         "        sh_site = 1;\n        if (lzmesh_u37_slot_best(src, size, pos, big, small, hb, blen,", 1),
        ("            else\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,\n                                             small, hb, &hlen, &hdist,\n                                             (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0,\n                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);",
         "            else {\n                sh_site = 2;\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,\n                                             small, hb, &hlen, &hdist,\n                                             (level == 5 || (level == 9 && lzmesh_u8_relax_on())) ? 1 : 0,\n                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);\n            }", 1),
    ])
    # --- table-init + qlink hooks ---
    patch(ENC, [
        ("        memset(small, 0xFF,\n               (size_t)LZMESH_U2_H3SIZE * sizeof *small);\n    }",
         "        memset(small, 0xFF,\n               (size_t)LZMESH_U2_H3SIZE * sizeof *small);\n        sh_parse_reset(nbig, big, small);\n    }", 1),
        ("            memset(qlink, 0xFF, size * sizeof *qlink);",
         "            memset(qlink, 0xFF, size * sizeof *qlink);\n        sh_sprev_reset(size);", 1),
    ])
    # --- g6 fast-path mirrors (h2/h1 shared text x2 fns) ---
    patch(ENC, [
        ("        small[lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu))] = (uint32_t)ins;",
         "        small[lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu))] = (uint32_t)ins;\n        sh_storeS(lzmesh_u2_h3((uint32_t)(w8 & 0xFFFFFFu)), (uint32_t)ins);", 1),
        ("        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;",
         "        big[lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h2(w8 & 0xFFFFFFFFFFull, hb), (uint32_t)ins);", 2),
        ("        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;",
         "        big[lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h1(w8 & 0xFFFFFFFFFFFFFFull, hb), (uint32_t)ins);", 2),
    ])
    # --- g6 slow-path mirrors (braceless ifs: wrap in braces so the
    # mirror fires iff the live store fires) ---
    patch(ENC, [
        ("    if (ins + 3u <= size)\n        small[lzmesh_u2_h3(\n            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;",
         "    if (ins + 3u <= size) {\n        small[lzmesh_u2_h3(\n            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;\n        sh_storeS(lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(src + ins, 3u)), (uint32_t)ins);\n    }", 1),
        ("    if (ins + 5u <= size)\n        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n                         hb)] = (uint32_t)ins;",
         "    if (ins + 5u <= size) {\n        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),\n                         hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u), hb), (uint32_t)ins);\n    }", 2),
        ("    if (ins + 7u <= size)\n        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n                         hb)] = (uint32_t)ins;",
         "    if (ins + 7u <= size) {\n        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),\n                         hb)] = (uint32_t)ins;\n        sh_storeB(lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u), hb), (uint32_t)ins);\n    }", 2),
    ])
    # --- direct mirrors (s3 + qlink, h2, h1) ---
    patch(ENC, [
        ("            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            small[s3] = (uint32_t)pos;",
         "            lzmesh_w9_prev_record(md->qlink, cur, pos);\n            sh_link(pos, cur);\n            small[s3] = (uint32_t)pos;\n            sh_storeS(s3, (uint32_t)pos);", 1),
        ("        big[s] = (uint32_t)pos;",
         "        big[s] = (uint32_t)pos;\n        sh_storeB(s, (uint32_t)pos);", 1),
        ("        big[s1] = (uint32_t)pos;",
         "        big[s1] = (uint32_t)pos;\n        sh_storeB(s1, (uint32_t)pos);", 1),
    ])
    # --- span mirrors ---
    patch(ENC, [
        ("            lzmesh_w9_prev_record(md->qlink, cur, i);\n            small[s] = (uint32_t)i;",
         "            lzmesh_w9_prev_record(md->qlink, cur, i);\n            sh_link(i, cur);\n            small[s] = (uint32_t)i;\n            sh_storeS(s, (uint32_t)i);", 1),
    ])
    # NOTE: flood stores (16sp big[s]/small[s] + flood qlink) intentionally
    # unpatched = omitted from shadow. win2 shares 16sp text: label-routed.
    # span-h2 / skipback x2 / win2 routed via unique tr labels each
    # (bare 12sp text is a substring of flood 16sp lines; never match bare).
    patch(ENC, [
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
    ])
    s = open(CLI).read()
    if "lzmesh_p17shadow_dump" not in s:
        for line in s.split("\n"):
            if line.startswith("#include"):
                s = s.replace(line, line + "\nvoid lzmesh_p17shadow_dump(void);", 1)
                break
        hook = "\tcap = ncap;\n\t}\n\tfree(scratch);\n\tif (n == 0) {"
        n0 = s.count(hook)
        if n0 != 1:
            fails.append("%s#hook: want=1 got=%d" % (CLI, n0))
        s = s.replace(hook,
                      "\tcap = ncap;\n\t}\n\tlzmesh_p17shadow_dump();\n\tfree(scratch);\n\tif (n == 0) {", 1)
        open(CLI, "w").write(s)

    if fails:
        print("ANCHOR-FAILS:")
        for f in fails:
            print(" ", f)
        sys.exit(1)
    print("shadow-patch-OK")


main()
