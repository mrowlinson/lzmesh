#!/usr/bin/env python3
"""Build q5_enc.c: instrumented copy of port/src/lzmesh_enc.c with Q5 counters.
Usage: python3 mkq5.py  (run in tmp/p24fixed/; reads ../../port/src/lzmesh_enc.c)
Anchors are exact strings from base @9cac34c0; each must match expected count.
"""
import sys

SRC = "../../port/src/lzmesh_enc.c"
DST = "q5_enc_v6.c"

src = open(SRC).read()
n0 = len(src)

def rep(old, new, expect=1, tag=""):
    global src
    c = src.count(old)
    if c != expect:
        print(f"ANCHOR-FAIL {tag}: found {c}, expected {expect}\n---anchor---\n{old[:300]}")
        sys.exit(1)
    src = src.replace(old, new)
    print(f"ok {tag} x{c}")

# 0. header + globals: anchor on first #include line
rep('#include "lzmesh.h"', '#include "lzmesh.h"\n#include "q5.h"\nq5_t Q5;\nint Q5_CTX;\n', 1, "hdr")

# 1. stores: direct (L9 i5_direct)
rep('            lzmesh_i5_tr(s3, pos, "direct3");\n        small[s3] = (uint32_t)pos;',
    '            lzmesh_i5_tr(s3, pos, "direct3");\n        Q5.st_direct3++; small[s3] = (uint32_t)pos;', 1, "st-direct3")
rep('            lzmesh_i5_tr(s, pos, "direct");\n        big[s] = (uint32_t)pos;\n    }\n    if (md->h1 && pos + 7u <= size) {',
    '            lzmesh_i5_tr(s, pos, "direct");\n        Q5.st_direct++; big[s] = (uint32_t)pos;\n    }\n    if (md->h1 && pos + 7u <= size) {', 1, "st-direct")
rep('            lzmesh_i5_tr(s1, pos, "direct1");\n        big[s1] = (uint32_t)pos;',
    '            lzmesh_i5_tr(s1, pos, "direct1");\n        Q5.st_direct1++; big[s1] = (uint32_t)pos;', 1, "st-direct1")

# 2. stores: span
rep('                lzmesh_i5_tr(s, i, "span3");\n            small[s] = (uint32_t)i;',
    '                lzmesh_i5_tr(s, i, "span3");\n            Q5.st_span3++; small[s] = (uint32_t)i;', 1, "st-span3")
rep('                lzmesh_i5_tr(s, i, "span");\n            big[s] = (uint32_t)i;',
    '                lzmesh_i5_tr(s, i, "span");\n            Q5.st_span++; big[s] = (uint32_t)i;', 1, "st-span")
rep('                    lzmesh_i5_tr(s1, i, "span1");\n                big[s1] = (uint32_t)i;',
    '                    lzmesh_i5_tr(s1, i, "span1");\n                Q5.st_span1++; big[s1] = (uint32_t)i;', 1, "st-span1")

# 3. stores: flood (+pos0 skip counters)
rep('            if (cur != 0u) {\n                if (md->ho_trh)\n                    lzmesh_i5_tr(s, i, "flood3");\n                small[s] = (uint32_t)i;\n            }',
    '            if (cur != 0u) {\n                if (md->ho_trh)\n                    lzmesh_i5_tr(s, i, "flood3");\n                Q5.st_flood3++; small[s] = (uint32_t)i;\n            } else { Q5.flood3_skip0++; }', 1, "st-flood3")
rep('            if (big[s] != 0u) {\n                if (md->ho_trh)\n                    lzmesh_i5_tr(s, i, "flood2");\n                big[s] = (uint32_t)i;\n            }',
    '            if (big[s] != 0u) {\n                if (md->ho_trh)\n                    lzmesh_i5_tr(s, i, "flood2");\n                Q5.st_flood2++; big[s] = (uint32_t)i;\n            } else { Q5.flood2_skip0++; }', 1, "st-flood2")
rep('            if (big[s] != 0u) {\n                if (md->ho_trh)\n                    lzmesh_i5_tr(s, i, "flood1");\n                big[s] = (uint32_t)i;\n            }',
    '            if (big[s] != 0u) {\n                if (md->ho_trh)\n                    lzmesh_i5_tr(s, i, "flood1");\n                Q5.st_flood1++; big[s] = (uint32_t)i;\n            } else { Q5.flood1_skip0++; }', 1, "st-flood1")

# 4. stores: skipback + win2
rep('                lzmesh_i5_tr(s, i, "skip2");\n            big[s] = (uint32_t)i;',
    '                lzmesh_i5_tr(s, i, "skip2");\n            Q5.st_skip2++; big[s] = (uint32_t)i;', 1, "st-skip2")
rep('                lzmesh_i5_tr(s, i, "skip1");\n            big[s] = (uint32_t)i;',
    '                lzmesh_i5_tr(s, i, "skip1");\n            Q5.st_skip1++; big[s] = (uint32_t)i;', 1, "st-skip1")
rep('                    lzmesh_i5_tr(s, i, "win2");\n                big[s] = (uint32_t)i;',
    '                    lzmesh_i5_tr(s, i, "win2");\n                Q5.st_win2++; big[s] = (uint32_t)i;', 1, "st-win2")

# 5. probe entries: rep_best + slot_best
rep('                               int relax) {\n    unsigned j;\n    if (!lzmesh_u37_elig(pos, size, relax))\n        return 0;\n    for (j = 0u; j < nrep; j++) {',
    '                               int relax) {\n    unsigned j;\n    Q5.probe_rep++;\n    if (!lzmesh_u37_elig(pos, size, relax))\n        return 0;\n    for (j = 0u; j < nrep; j++) {', 1, "probe-rep")
rep('        ln = lzmesh_u37_extend(src, size, pos, qq, need);',
    '        Q5.ext_rep++; Q5.ext_ctx[Q5_CTX]++; ln = lzmesh_u37_extend(src, size, pos, qq, need);', 1, "ext-rep")
rep('    uint32_t q;\n    uint64_t p11_w8 = 0u;\n    int p11_fused;\n    if (!lzmesh_u37_elig(pos, size, relax))\n        return 0;',
    '    uint32_t q;\n    uint64_t p11_w8 = 0u;\n    int p11_fused;\n    Q5.probe_hash++;\n    if (!lzmesh_u37_elig(pos, size, relax))\n        return 0;', 1, "probe-hash")
# tier reads + extends in slot_best (h1/h2/h3 unique by hash fn)
rep('        q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)',
    '        Q5.rd_h1++; Q5.rd_ctx[Q5_CTX]++; q = big[lzmesh_u2_h1(p11_fused ? (p11_w8 & 0xFFFFFFFFFFFFFFull)', 2, "rd-h1")
rep('            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            7u);',
    '            Q5.ext_h1++; Q5.ext_ctx[Q5_CTX]++; uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            7u);', 1, "ext-h1")
rep('        q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)',
    '        Q5.rd_h2++; Q5.rd_ctx[Q5_CTX]++; q = big[lzmesh_u2_h2(p11_fused ? (p11_w8 & 0xFFFFFFFFFFull)', 2, "rd-h2")
rep('            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            5u);',
    '            Q5.ext_h2++; Q5.ext_ctx[Q5_CTX]++; uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            5u);', 1, "ext-h2")
rep('        q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos',
    '        Q5.rd_h3++; Q5.rd_ctx[Q5_CTX]++; q = small[s];\n        if (q != LZMESH_U2_EMPTY && (size_t)q < pos', 1, "rd-h3")
rep('            uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            3u);',
    '            Q5.ext_h3++; Q5.ext_ctx[Q5_CTX]++; uint32_t ln = lzmesh_u37_extend(src, size, pos, (size_t)q,\n                                            3u);', 1, "ext-h3")

# 6. query call sites (ctx + site counters)
rep('        chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,',
    '        Q5_CTX = 0; Q5.q_cur++; chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,', 1, "q-cur")
rep('            r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,',
    '            Q5_CTX = 1; Q5.q_p1rep++; r0have = lzmesh_u37_rep_best(src, size, pos + 1u, recent, 1u,', 1, "q-p1rep")
rep('                else if (p24_probe_h)\n                    hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,',
    '                else if (p24_probe_h) {\n                    Q5_CTX = 1; Q5.q_p1hash++; hhave = lzmesh_u37_slot_best(src, size, pos + 1u, big,', 1, "q-p1hash")
rep('                                                 qlink, level, i5v,\n                                                 i5md.ycon, i5md.ywin);',
    '                                                 qlink, level, i5v,\n                                                 i5md.ycon, i5md.ywin); }', 1, "q-p1hash-close")
rep('                else {\n                    hhave = 0;\n                    hlen = 0u;\n                    hdist = 0u;\n                }',
    '                else {\n                    Q5.skipped_p1hash++; hhave = 0;\n                    hlen = 0u;\n                    hdist = 0u;\n                }', 1, "q-p1skip")
rep('                if (lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,',
    '                Q5_CTX = 2; Q5.q_p2rep++; if (lzmesh_u37_rep_best(src, size, pos + 2u, recent, 1u,', 2, "q-p2rep")

# 7. lazy entry + bypasses (anchor on lazy-if block)
rep('        if (chave && !cis_rep && !lzmesh_m1_long_take(level, clen)\n            && lzmesh_u3_lazy_on(level) && !j4_hit) {',
    '        if (chave && cis_rep) Q5.bypass_repcur++;\n        if (chave && !cis_rep && lzmesh_m1_long_take(level, clen)) Q5.bypass_long++;\n        if (chave && !cis_rep && !lzmesh_m1_long_take(level, clen)\n            && lzmesh_u3_lazy_on(level) && !j4_hit) {\n            Q5.lazy_entries++;', 1, "lazy-entry")

# 8. duel outcomes: patch each chal_win=1 site by its unique predecessor
# L5 rep win
rep('                if (r0have\n                    && lzmesh_l2_rep_win(clen, cdist, r0len)) {',
    '                if (r0have\n                    && lzmesh_l2_rep_win(clen, cdist, r0len)) {\n                    Q5.duel_r0win++;', 1, "duel-l5r0")
# L5 hash win
rep('                } else if (hhave\n                    && lzmesh_l2_hash_win(clen, cdist, hlen,\n                                          hdist)) {',
    '                } else if (hhave\n                    && lzmesh_l2_hash_win(clen, cdist, hlen,\n                                          hdist)) {\n                    Q5.duel_hwin++;', 1, "duel-l5h")
# L9 rep win (close of the big condition): anchor on cis_rep=1 after r0 condition
rep('                cis_rep = 1;\n                chal_win = 1;\n            } else if (hhave\n                && lzmesh_t4_hash_win(level, hlen, hdist, clen,\n                                      cdist, litrun, sc)) {',
    '                cis_rep = 1;\n                chal_win = 1;\n                Q5.duel_r0win++;\n            } else if (hhave\n                && lzmesh_t4_hash_win(level, hlen, hdist, clen,\n                                      cdist, litrun, sc)) {\n                Q5.duel_hwin++;', 1, "duel-l9r0h")
# M4 +2 win: anchor unique comment + win block
rep('                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {\n                    lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,',
    '                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {\n                    Q5.duel_n2win++; lzmesh_i5_direct(big, small, src, size, pos + 1u, hb,', 1, "duel-m4n2")
# J3 +2 win (L5): has k2_drain after win
rep('                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {\n                    lzmesh_k2_drain(head, prev, big, small, vis, src,',
    '                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {\n                    Q5.duel_n2win++; lzmesh_k2_drain(head, prev, big, small, vis, src,', 1, "duel-j3n2")
# cur-win at end of lazy block: anchor on J3 block close + lazy close
rep('                    cis_rep = 1;\n                    chal_win = 1;\n                }\n            }\n        }\n        if (!chave) {',
    '                    cis_rep = 1;\n                    chal_win = 1;\n                }\n            }\n            if (!chal_win) Q5.duel_curwin++;\n        }\n        if (!chave) {', 1, "duel-curwin")

# 9. miss + lit bytes
rep('        if (!chave) {\n            /* H1: skip walk step 1+(litrun>>8), clamped at tail. */\n            size_t step = (size_t)1u + (litrun >> 8);',
    '        if (!chave) {\n            Q5.miss_queries++;\n            /* H1: skip walk step 1+(litrun>>8), clamped at tail. */\n            size_t step = (size_t)1u + (litrun >> 8);', 1, "miss")
rep('            litrun += (uint32_t)step;\n            globrun += (uint32_t)step; /* F1 */\n            pos += step;\n            continue;',
    '            Q5.lit_bytes += (uint64_t)step; litrun += (uint32_t)step;\n            globrun += (uint32_t)step; /* F1 */\n            pos += step;\n            continue;', 1, "litbytes")

# 10. takes: anchor on ntok++ after is_new assignment
rep('            toks[ntok].slot = slot;\n            ntok++;',
    '            toks[ntok].slot = slot;\n            Q5.takes++; if (rep) Q5.takes_rep++; else Q5.takes_new++;\n            Q5.take_len_sum += (uint64_t)clen; if (j4_hit) Q5.takes_j4++;\n            ntok++;', 1, "takes")

# 11. drains: t4_drain entry
rep('    size_t k;\n    /* P24-FIXED V6a: empty-queue early-out (q5',
    '    size_t k;\n    Q5.drains++; Q5.drain_entries += (uint64_t)q->n;\n    /* P24-FIXED V6a: empty-queue early-out (q5', 1, "drain")

# 12. visits: i5v writes (L9). Anchors must be unique-ish; use expect counts.
# i5v[pos+1u] (+2 leg)
rep('                    if (i5v != NULL)\n                        i5v[pos + 1u] = 1u;',
    '                    if (i5v != NULL) {\n                        Q5.visits++; i5v[pos + 1u] = 1u; }', 1, "vis-p1")
# i5v[pos] (skip walk)
rep('                if (i5v != NULL)\n                    i5v[pos] = 1u;',
    '                if (i5v != NULL) {\n                    Q5.visits++; i5v[pos] = 1u; }', 1, "vis-pos")
# i5v[m] (take-m): two sites share text "i5v[m] = 1u;" — patch both via count
c_before = src.count('                if (i5v != NULL) {\n                    i5v[m] = 1u;\n                    i5m[m] = 1u;\n                }')
if c_before != 1:
    print(f"ANCHOR-FAIL vis-m-t4: found {c_before}, expected 1"); sys.exit(1)
src = src.replace('                if (i5v != NULL) {\n                    i5v[m] = 1u;\n                    i5m[m] = 1u;\n                }',
                  '                if (i5v != NULL) {\n                    Q5.visits++; i5v[m] = 1u;\n                    i5m[m] = 1u;\n                }')
print("ok vis-m-t4 x1")
rep('                if (i5v != NULL) { /* I5: take-m is visited + take-m */\n                    i5v[m] = 1u;\n                    i5m[m] = 1u;\n                }',
    '                if (i5v != NULL) { /* I5: take-m is visited + take-m */\n                    Q5.visits++; i5v[m] = 1u;\n                    i5m[m] = 1u;\n                }', 1, "vis-m-stock")

open(DST, "w").write(src)
print(f"WROTE {DST} {n0}->{len(src)} (+{len(src)-n0})")
