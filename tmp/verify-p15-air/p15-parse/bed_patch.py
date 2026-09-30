#!/usr/bin/env python3
"""P15-parse bed v1: counters-only instrumentation (Air scratch copy only).

Usage: python3 bed_patch.py <enc.c> <port_cli.c>
Inserts counters + P15BED dump (env LZMESH_P15BED=1). Every anchor asserted.
Wall: applied to /tmp/p15parse/port-bed copy on Air, never worktree port/.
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
            fails.append(f"{path}#{i}: want={want} got={n} :: {find[:70]!r}")
            continue
        s = s.replace(find, rep)
    open(path, "w").write(s)


GLOBALS = r"""
/* P15-PARSE bed v1 (scratch-only; dump under LZMESH_P15BED). */
static unsigned long long p15_parse_calls, p15_pos, p15_best, p15_lazy;
static unsigned long long p15_j4try, p15_j4hit, p15_cutit, p15_takes;
static unsigned long long p15_s_calls, p15_s_h1try, p15_s_h1win, p15_s_h2try;
static unsigned long long p15_s_h2win, p15_s_h3try, p15_s_h3win, p15_s_ext;
static unsigned long long p15_s_w9try, p15_s_w9walk, p15_s_w9win;
static unsigned long long p15_s2_calls, p15_s2_links, p15_s2_ext, p15_s2_d3;
static unsigned long long p15_k_drains, p15_k_entries, p15_k_pm, p15_k_span;
static unsigned long long p15_k_wok, p15_k_winfill, p15_k_win2, p15_k_g6;
static unsigned long long p15_c_calls, p15_c_l1, p15_c_span, p15_c_winfill;
static unsigned long long p15_c_win2;
static unsigned long long p15_h1_calls, p15_h1_span, p15_h1_win;
static unsigned long long p15_h1_g6, p15_h1_s2link;
static unsigned long long p15_split_calls, p15_est_calls;
static unsigned long long p15_f1_h3n1, p15_f1_rep, p15_f1_predfire;
static unsigned long long p15_f1_predno, p15_f1_predok, p15_f1_predviol;
static unsigned long long p15_f1_prednoconv, p15_f1_takeident, p15_f1_cut_nz;
static unsigned long long p15_f1_strict;
"""
GLOBALS_BOT = r"""
/* replay litrun at cut c from pass-1 takes (bed-only). takes ordered. */
static size_t p15_litrun_at(const lzmesh_u37_tok *toks, size_t ntok,
                            size_t c) {
    size_t cur = 1u, d, last_end = 1u;
    for (d = 0u; d < ntok; d++) {
        size_t st = cur + (size_t)toks[d].litrun;
        size_t en = st + (size_t)toks[d].mlen;
        if (en <= c)
            last_end = en;
        else
            break;
        cur = en;
    }
    return (c >= last_end) ? c - last_end : 0u;
}
/* P0: 1 if any cut is strictly inside a lit gap (BAD = must re-parse).
 * cuts ascending. take spans replayed from (litrun,mlen). */
static int p15_p0_bad(const lzmesh_u37_tok *toks, size_t ntok,
                      const size_t *cuts, size_t ncut) {
    size_t cur = 1u, d = 0u, k;
    size_t st = 0u, en = 1u;
    if (ntok > 0u) {
        st = cur + (size_t)toks[0].litrun;
        en = st + (size_t)toks[0].mlen;
    }
    for (k = 0u; k < ncut; k++) {
        size_t c = cuts[k];
        while (d < ntok && en <= c) {
            if (en == c)
                break;
            d++;
            cur = en;
            if (d < ntok) {
                st = cur + (size_t)toks[d].litrun;
                en = st + (size_t)toks[d].mlen;
            } else {
                st = (size_t)-1;
                en = (size_t)-1;
            }
        }
        if (d < ntok && en == c)
            continue;
        if (d < ntok && st < c && c < en)
            continue;
        if (d < ntok && st == c && st == cur)
            continue;
        if (c <= 1u)
            continue;
        return 1;
    }
    return 0;
}
void lzmesh_p15bed_dump(void) {
    if (getenv("LZMESH_P15BED") == NULL)
        return;
    fprintf(stderr,
        "P15BED parse=%llu pos=%llu best=%llu lazy=%llu j4try=%llu j4hit=%llu cutit=%llu takes=%llu\n"
        "P15BED slot=%llu h1t=%llu h1w=%llu h2t=%llu h2w=%llu h3t=%llu h3w=%llu ext=%llu w9t=%llu w9w=%llu w9win=%llu\n"
        "P15BED s2=%llu links=%llu ext=%llu d3=%llu\n"
        "P15BED k2dr=%llu k2en=%llu k2pm=%llu k2span=%llu k2wok=%llu k2win=%llu k2win2=%llu k2g6=%llu\n"
        "P15BED catch=%llu catchl1=%llu cspan=%llu cwin=%llu cwin2=%llu h1=%llu h1span=%llu h1win=%llu h1g6=%llu h1s2=%llu\n"
        "P15BED split=%llu est=%llu f1h3n1=%llu f1rep=%llu predf=%llu predn=%llu predok=%llu predviol=%llu prednc=%llu takeid=%llu cutnz=%llu strict=%llu\n",
        p15_parse_calls, p15_pos, p15_best, p15_lazy, p15_j4try,
        p15_j4hit, p15_cutit, p15_takes, p15_s_calls, p15_s_h1try,
        p15_s_h1win, p15_s_h2try, p15_s_h2win, p15_s_h3try, p15_s_h3win,
        p15_s_ext, p15_s_w9try, p15_s_w9walk, p15_s_w9win, p15_s2_calls,
        p15_s2_links, p15_s2_ext, p15_s2_d3, p15_k_drains, p15_k_entries,
        p15_k_pm, p15_k_span, p15_k_wok, p15_k_winfill, p15_k_win2,
        p15_k_g6, p15_c_calls, p15_c_l1, p15_c_span, p15_c_winfill,
        p15_c_win2, p15_h1_calls, p15_h1_span, p15_h1_win, p15_h1_g6,
        p15_h1_s2link,
        p15_split_calls, p15_est_calls, p15_f1_h3n1, p15_f1_rep,
        p15_f1_predfire, p15_f1_predno, p15_f1_predok, p15_f1_predviol,
        p15_f1_prednoconv, p15_f1_takeident, p15_f1_cut_nz, p15_f1_strict);
}
"""

enc_pairs = [
    # 0. globals before u38 fwd decls (precedes all users)
    ("/* u38 fwd decls (D2-FD5 e01 single-spike new-dist; defined at end). */",
     GLOBALS + "\n/* u38 fwd decls (D2-FD5 e01 single-spike new-dist; defined at end). */", 1),
    # 0b. replay helper + dump after tok struct (needs lzmesh_u37_tok)
    ("} lzmesh_u37_tok;",
     "} lzmesh_u37_tok;" + GLOBALS_BOT, 1),
    # 1. parse entry
    ("                               size_t ncut) {\n    uint32_t recent[4];",
     "                               size_t ncut) {\n    p15_parse_calls++;\n    uint32_t recent[4];", 1),
    # 2. parse pos iters
    ("                              level, stored);\n    while (pos < size) {",
     "                              level, stored);\n    while (pos < size) {\n        p15_pos++;", 1),
    # 3. cutscan iters
    ("            while (nh < ncut && pos >= cuts[nh])\n                nh++;",
     "            while (nh < ncut && pos >= cuts[nh]) {\n                p15_cutit++;\n                nh++;\n            }", 1),
    # 4. cur-leg best
    ("        chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,",
     "        p15_best++;\n        chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,", 1),
    # 5-6. lazy pos+1 bests (brace the if/else!)
    ("            if (level == 1)\n                hhave = lzmesh_s2_mx_best(src, size, pos + 1u, head,",
     "            if (level == 1) {\n                p15_lazy++;\n                hhave = lzmesh_s2_mx_best(src, size, pos + 1u, head,", 1),
    ("            else\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,",
     "            } else {\n                p15_lazy++;\n                hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,", 1),
    ("                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);\n            /* I4 FIX-A",
     "                                             qlink, level, i5v,\n                                             i5md.ycon, i5md.ywin);\n            }\n            /* I4 FIX-A", 1),
    # 7-8. J4
    ("            uint32_t j4back = lzmesh_u3_backext(src, pos, cdist);",
     "            p15_j4try++;\n            uint32_t j4back = lzmesh_u3_backext(src, pos, cdist);", 1),
    ("                j4_hit = 1; /* extended: skip lazy, take now */",
     "                p15_j4hit++;\n                j4_hit = 1; /* extended: skip lazy, take now */", 1),
    # 9-10. takes (main 12sp + terminator 8sp)
    ("            toks[ntok].slot = slot;\n            ntok++;",
     "            toks[ntok].slot = slot;\n            p15_takes++;\n            ntok++;", 1),
    ("        toks[ntok].slot = 0u;\n        ntok++;",
     "        toks[ntok].slot = 0u;\n        p15_takes++;\n        ntok++;", 1),
    # 11. slot_best entry (p11_fused+elig shape unique to slot_best)
    ("    int p11_fused;\n    if (!lzmesh_u37_elig(pos, size, relax))\n        return 0;",
     "    int p11_fused;\n    p15_s_calls++;\n    if (!lzmesh_u37_elig(pos, size, relax))\n        return 0;", 1),
    # 12-14. slot leg verify-attempts (comma in cond; slot-only via { + dist body)
    ("            && lzmesh_u2_head_eq(src + pos, src + q, 7u)) {\n            uint32_t dist = (uint32_t)pos - q;\n            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            7u);",
     "            && (p15_s_h1try++, lzmesh_u2_head_eq(src + pos, src + q, 7u))) {\n            uint32_t dist = (uint32_t)pos - q;\n            p15_s_ext++;\n            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            7u);", 1),
    ("            && lzmesh_u2_head_eq(src + pos, src + q, 5u)) {\n            uint32_t dist = (uint32_t)pos - q;\n            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            5u);",
     "            && (p15_s_h2try++, lzmesh_u2_head_eq(src + pos, src + q, 5u))) {\n            uint32_t dist = (uint32_t)pos - q;\n            p15_s_ext++;\n            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            5u);", 1),
    ("            && lzmesh_u2_head_eq(src + pos, src + q, 3u)) {\n            uint32_t dist = (uint32_t)pos - q;\n            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            3u);",
     "            && (p15_s_h3try++, lzmesh_u2_head_eq(src + pos, src + q, 3u))) {\n            uint32_t dist = (uint32_t)pos - q;\n            p15_s_ext++;\n            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            3u);", 1),
    # 15-17. slot leg wins (16sp return distinct from W9 24sp)
    ("            if (ln < 7u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0; /* strict: winner fail = miss */\n            *blen = ln;",
     "            if (ln < 7u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0; /* strict: winner fail = miss */\n            p15_s_h1win++;\n            *blen = ln;", 1),
    ("            if (ln < 5u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0; /* strict: winner fail = miss */\n            *blen = ln;",
     "            if (ln < 5u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0; /* strict: winner fail = miss */\n            p15_s_h2win++;\n            *blen = ln;", 1),
    ("            if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0;\n            /* YF: h3 source-gate",
     "            if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))\n                return 0;\n            p15_s_h3win++;\n            /* YF: h3 source-gate", 1),
    # 18-20. W9
    ("            uint32_t c = sprev[q];\n            size_t steps = 0u;",
     "            p15_s_w9try++;\n            uint32_t c = sprev[q];\n            size_t steps = 0u;", 1),
    ("            p15_s_w9try++;\n            uint32_t c = sprev[q];\n            size_t steps = 0u;\n            while (c != LZMESH_U2_EMPTY && (size_t)c < pos\n                && (size_t)c < size && steps < size) {\n                steps++;",
     "            p15_s_w9try++;\n            uint32_t c = sprev[q];\n            size_t steps = 0u;\n            while (c != LZMESH_U2_EMPTY && (size_t)c < pos\n                && (size_t)c < size && steps < size) {\n                p15_s_w9walk++;\n                steps++;", 1),
    ("                    uint32_t ln = lzmesh_u37_extend(src, size, pos,\n                                                   (size_t)c, 3u);",
     "                    p15_s_ext++;\n                    p15_s_w9win++;\n                    uint32_t ln = lzmesh_u37_extend(src, size, pos,\n                                                   (size_t)c, 3u);", 1),
    # 21. s2 entry
    ("int last_rep, uint32_t rep0, int relax) {\n    int32_t q;",
     "int last_rep, uint32_t rep0, int relax) {\n    p15_s2_calls++;\n    int32_t q;", 1),
    # 22. s2 links
    ("        while (q >= 0) { /* J1: uncapped (deep writers visible) */",
     "        while (q >= 0) { p15_s2_links++; /* J1: uncapped (deep writers visible) */", 1),
    # 23. s2 D3
    ("        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD))\n            return 0; /* D3 shadow: non-verifying blocks older */",
     "        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD)) {\n            p15_s2_d3++;\n            return 0; /* D3 shadow: non-verifying blocks older */\n        }", 1),
    # 24-25. s2 extends
    ("                ln = lzmesh_u37_extend(src, size, pos, qq,",
     "                p15_s2_ext++;\n                ln = lzmesh_u37_extend(src, size, pos, qq,", 1),
    ("        ln = lzmesh_u37_extend(src, size, pos, qq, LZMESH_S2_MXHEAD);",
     "        p15_s2_ext++;\n        ln = lzmesh_u37_extend(src, size, pos, qq, LZMESH_S2_MXHEAD);", 1),
    # 26. k2 drain
    ("    for (i = 0u; i < q->n; i++)\n        lzmesh_i4_flush(head, prev, big, small, vis, src, size, hb,",
     "    p15_k_drains++;\n    p15_k_entries += (unsigned long long)q->n;\n    for (i = 0u; i < q->n; i++)\n        lzmesh_i4_flush(head, prev, big, small, vis, src, size, hb,", 1),
    # 27-29. i4 arms
    ("    if (p->pmok) {\n        lzmesh_u37_g6_store(big, small, src, size, p->pm, hb);",
     "    if (p->pmok) {\n        p15_k_pm++;\n        p15_k_g6++;\n        lzmesh_u37_g6_store(big, small, src, size, p->pm, hb);", 1),
    ("    if (p->pok) {\n        for (i = p->plo; i < p->phi; i++)",
     "    if (p->pok) {\n        p15_k_span += (unsigned long long)((p->phi > p->plo) ? p->phi - p->plo : 0u);\n        for (i = p->plo; i < p->phi; i++)", 1),
    ("        for (i = p->plo; i < p->phi; i++)\n            lzmesh_u37_g6_store(big, small, src, size, i, hb);",
     "        for (i = p->plo; i < p->phi; i++) {\n            p15_k_g6++;\n            lzmesh_u37_g6_store(big, small, src, size, i, hb);\n        }", 1),
    ("        } else {\n            lzmesh_u37_g6_store(big, small, src, size, i, hb);\n        }",
     "        } else {\n            p15_h1_g6++;\n            lzmesh_u37_g6_store(big, small, src, size, i, hb);\n        }", 1),
    ("            lzmesh_s2_mx_link(head, prev, src, size, i, hb);\n        } else {",
     "            p15_h1_s2link++;\n            lzmesh_s2_mx_link(head, prev, src, size, i, hb);\n        } else {", 1),
    ("    if (p->wok) {\n        lzmesh_i4_windows(head, prev, big, vis, src, size, p->wlo,",
     "    if (p->wok) {\n        p15_k_wok++;\n        lzmesh_i4_windows(head, prev, big, vis, src, size, p->wlo,", 1),
    # 30-31. i4 windows volume (12sp = i4; 16sp = h1)
    ("                              size_t ins, size_t m, unsigned hb) {\n    size_t v = ins, i, nextv;",
     "                              size_t ins, size_t m, unsigned hb) {\n    p15_k_winfill += (unsigned long long)((m > ins) ? m - ins : 0u);\n    size_t v = ins, i, nextv;", 1),
    ("        else if (nextv - i <= (size_t)(LZMESH_H1_WIN_GEN - 1u))\n            lzmesh_u37_g6_store_big(big, src, size, i, hb);",
     "        else if (nextv - i <= (size_t)(LZMESH_H1_WIN_GEN - 1u)) {\n            p15_k_win2++;\n            lzmesh_u37_g6_store_big(big, src, size, i, hb);\n        }", 1),
    # 32. catchup entry (30sp md line)
    ("                              const lzmesh_i5_mode *md) {\n    size_t v = ins, i, nextv;",
     "                              const lzmesh_i5_mode *md) {\n    if (level == 1) p15_c_l1++; else p15_c_calls++;\n    p15_c_span += (unsigned long long)((end > span_lo) ? end - span_lo : 0u);\n    p15_c_winfill += (unsigned long long)((m > ins) ? m - ins : 0u);\n    size_t v = ins, i, nextv;", 1),
    # 33. catchup win2 (win2 trace context)
    ('                    lzmesh_i5_tr(s, i, "win2");\n                big[s] = (uint32_t)i;',
     '                    lzmesh_i5_tr(s, i, "win2");\n                p15_c_win2++;\n                big[s] = (uint32_t)i;', 1),
    # 34. h1 entry (30sp stored line)
    ("                              unsigned char *stored) {\n    size_t v = ins, i, nextv;",
     "                              unsigned char *stored) {\n    p15_h1_calls++;\n    p15_h1_span += (unsigned long long)((end > span_lo) ? end - span_lo : 0u);\n    p15_h1_win += (unsigned long long)((m > ins) ? m - ins : 0u);\n    size_t v = ins, i, nextv;", 1),
    # 35-36. split + est entries
    ("                              lzmesh_h3_blk **out, int f1mid) {\n    lzmesh_h3_blk *b = NULL;",
     "                              lzmesh_h3_blk **out, int f1mid) {\n    p15_split_calls++;\n    lzmesh_h3_blk *b = NULL;", 1),
    ("                                  uint32_t distc) {\n    const uint8_t *str[4];",
     "                                  uint32_t distc) {\n    p15_est_calls++;\n    const uint8_t *str[4];", 1),
    # 37. f1 h3n<=1 census at pass-1 split
    ("        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1);",
     "        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1);\n        if (h3n <= 1u) p15_f1_h3n1++;", 1),
    # 38. it0 predicate (inside cuts!=NULL guard, before re-parse)
    ("                    nn = lzmesh_u37_parse(src, size, head, prev, big,",
     "                    if (it == 0) {\n"
     "                        const size_t *ppc = ((level == 1 && lzmesh_ze01_l1cut_on()) ? l1cuts : cuts);\n"
     "                        size_t ppcn = ((level == 1 && lzmesh_ze01_l1cut_on()) ? l1ncut : h3n - 1u);\n"
     "                        size_t ppj, ppbad = 0u, ppstrict = 0u;\n"
     "                        if (ppc == NULL) ppbad = 1u;\n"
     "                        else {\n"
     "                            if (p15_p0_bad(toks, ntok, ppc, ppcn)) ppbad = 1u;\n"
     "                            for (ppj = 0u; ppj < ppcn; ppj++)\n"
     "                                if (p15_litrun_at(toks, ntok, ppc[ppj]) != 0u) ppstrict++;\n"
     "                        }\n"
     "                        p15_f1_cut_nz += (unsigned long long)ppbad;\n"
     "                        if (ppstrict == 0u && ppc != NULL) p15_f1_strict++;\n"
     "                        if (ppbad == 0u) { p15_f1_predfire++; p15_pf = 1; }\n"
     "                        else p15_f1_predno++;\n"
     "                    }\n"
     "                    nn = lzmesh_u37_parse(src, size, head, prev, big,", 1),
    # 39. conv local + take-ident at it0
    ("        if (f1 && h3n > 1u) {\n            int conv = 0;\n            int it;",
     "        if (f1 && h3n > 1u) {\n            int conv = 0;\n            int it;\n            int p15_pf = 0;", 1),
    ("                    if (h3n2 == h3n) {\n                        conv = 1;\n                        for (j = 0u; j < h3n; j++) {\n                            if (h3b2[j].off != h3b[j].off) {\n                                conv = 0;\n                                break;\n                            }\n                        }\n                    }",
     "                    if (h3n2 == h3n) {\n                        conv = 1;\n                        for (j = 0u; j < h3n; j++) {\n                            if (h3b2[j].off != h3b[j].off) {\n                                conv = 0;\n                                break;\n                            }\n                        }\n                    }\n"
     "                    if (it == 0) {\n"
     "                        p15_f1_rep++;\n"
     "                        if (ntok == ntok0 && memcmp(toks, toks0, ntok * sizeof *toks) == 0)\n"
     "                            p15_f1_takeident++;\n"
     "                    }", 1),
]

enc_pairs_2 = []

cli_pairs = [
    ('#include "lzmesh.h"',
     '#include "lzmesh.h"\nvoid lzmesh_p15bed_dump(void);', 1),
    ("\t\tcap = ncap;\n\t}\n\tfree(scratch);",
     "\t\tcap = ncap;\n\t}\n\tlzmesh_p15bed_dump();\n\tfree(scratch);", 1),
]

patch(ENC, enc_pairs)
# fix: p15_f1_fs declared inside `if (!conv) {`? No: anchor is before `if (!conv)`.
# Verdict insert before post-F1DBG block:
s = open(ENC).read()
anchor = '        if (lzmesh_f1_dbg_on()) {\n            size_t d;\n            fprintf(stderr, "F1DBG post ntok='
n = s.count(anchor)
if n != 1:
    fails.append(f"verdict anchor: want=1 got={n}")
else:
    verdict = ("            if (p15_pf) {\n"
               "                if (conv && ntok == ntok0 && memcmp(toks, toks0, ntok * sizeof *toks) == 0)\n"
               "                    p15_f1_predok++;\n"
               "                else if (conv)\n"
               "                    p15_f1_predviol++;\n"
               "                else\n"
               "                    p15_f1_prednoconv++;\n"
               "            }\n")
    # insert before the closing of `if (f1 && h3n > 1u)`: anchor = fail-safe end + post block
    a2 = ("            }\n        }\n"
          '        if (lzmesh_f1_dbg_on()) {\n            size_t d;\n            fprintf(stderr, "F1DBG post ntok=')
    if s.count(a2) != 1:
        fails.append(f"verdict anchor2: want=1 got={s.count(a2)}")
    else:
        s = s.replace(a2, "            }\n" + verdict + "        }\n"
              '        if (lzmesh_f1_dbg_on()) {\n            size_t d;\n            fprintf(stderr, "F1DBG post ntok=')
        open(ENC, "w").write(s)
patch(ENC, enc_pairs_2)
patch(CLI, cli_pairs)

if fails:
    print("FAIL")
    for f in fails:
        print(" ", f)
    sys.exit(1)
print("BED-PATCH-OK")
