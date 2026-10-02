#!/usr/bin/env python3
# mkcensus12.py — census-instrument H123 enc copy (r12-memo Q1/Q2 bed).
# usage: python3 mkcensus12.py staged-enc-h123.c census-enc-h123.c
# region-scoped anchors (twins elsewhere); every patch asserts count.
# counters are behavior-neutral (no control-flow change); bytes verified IDENT.
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC).read()

DECL = r'''
/* R12-MEMO census counters (copy-only bed; increments only). */
static unsigned long long C_BEST_Q, C_BEST_E1, C_BEST_E2, C_BEST_REP;
static unsigned long long C_BEST_MX1, C_BEST_MX0, C_BEST_SLOT1, C_BEST_SLOT0;
static unsigned long long C_PARSE_Q, C_PARSE_HIT, C_PARSE_MISS;
static unsigned long long C_SKIP_FIRE, C_SKIP_S1, C_SKIP_S2, C_SKIP_S3P;
static unsigned long long C_SKIP_LITRUNSUM, C_SKIP_QBR, C_SKIP_QBRTR;
static unsigned long long C_SKIP_I5, C_SKIP_VISIT, C_SKIP_TAIL_I5, C_SKIP_TAIL_VISIT;
static unsigned long long C_PROBE_CALL, C_PROBE_SPAN, C_PROBE_T, C_PROBE_LITF;
static unsigned long long C_PROBE_NEW, C_PROBE_REP, C_PROBE_LITF3;
static unsigned long long C_PROBE_MS31, C_PROBE_MS7, C_PROBE_ESC, C_PROBE_TERM;
static unsigned long long C_PROBE_TLITF3;
static unsigned long long C_PROBE_TERMLIT, C_PROBE_EQ, C_PROBE_T2, C_PROBE_T2NEW, C_PROBE_T2REP;
static unsigned long long C_MX_Q, C_MX_HIDE, C_MX_Q0EMPTY, C_MX_LINK, C_MX_STALEBRK;
static unsigned long long C_MX_HIDDEN, C_MX_K5REM, C_MX_D3KILL, C_MX_HITE6;
static unsigned long long C_MX_HITEXT, C_MX_HITK5, C_MX_K5DEFER, C_MX_MISS;
static unsigned long long C_MX_LK1, C_MX_LK2, C_MX_LK3, C_MX_LK4P;
static void r12c_lkhist(unsigned lk) {
    if (lk <= 1u) C_MX_LK1++;
    else if (lk == 2u) C_MX_LK2++;
    else if (lk == 3u) C_MX_LK3++;
    else C_MX_LK4P++;
}
void lzmesh_r12c_dump(void) {
#define D(n) fprintf(stderr, "C " #n " %llu\n", (unsigned long long)C_##n)
    D(BEST_Q); D(BEST_E1); D(BEST_E2); D(BEST_REP);
    D(BEST_MX1); D(BEST_MX0); D(BEST_SLOT1); D(BEST_SLOT0);
    D(PARSE_Q); D(PARSE_HIT); D(PARSE_MISS);
    D(SKIP_FIRE); D(SKIP_S1); D(SKIP_S2); D(SKIP_S3P);
    D(SKIP_LITRUNSUM); D(SKIP_QBR); D(SKIP_QBRTR);
    D(SKIP_I5); D(SKIP_VISIT); D(SKIP_TAIL_I5); D(SKIP_TAIL_VISIT);
    D(PROBE_CALL); D(PROBE_SPAN); D(PROBE_T); D(PROBE_LITF);
    D(PROBE_NEW); D(PROBE_REP); D(PROBE_LITF3);
    D(PROBE_MS31); D(PROBE_MS7); D(PROBE_ESC); D(PROBE_TERM); D(PROBE_TLITF3);
    D(PROBE_TERMLIT); D(PROBE_EQ); D(PROBE_T2); D(PROBE_T2NEW); D(PROBE_T2REP);
    D(MX_Q); D(MX_HIDE); D(MX_Q0EMPTY); D(MX_LINK); D(MX_STALEBRK);
    D(MX_HIDDEN); D(MX_K5REM); D(MX_D3KILL); D(MX_HITE6);
    D(MX_HITEXT); D(MX_HITK5); D(MX_K5DEFER); D(MX_MISS);
    D(MX_LK1); D(MX_LK2); D(MX_LK3); D(MX_LK4P);
#undef D
}
'''


def region_of(text, start_anchor):
    i = text.index(start_anchor)
    j = text.index("\n}\n", i)
    return i, j


def patch_region(text, start_anchor, patches, tail_extra=""):
    i, j = region_of(text, start_anchor)
    head, reg, tail = text[:i], text[i:j], text[j:]
    for find, repl, cnt in patches:
        n = reg.count(find)
        assert n == cnt, f"{start_anchor[:30]!r} :: {find[:60]!r} count {n} != {cnt}"
        reg = reg.replace(find, repl)
    return head + reg + tail_extra + tail


# 0. decl before u37_best
a0 = "static int lzmesh_u37_best("
assert s.count(a0) == 1
s = s.replace(a0, DECL + "\n" + a0)

# 1. BEST region
s = patch_region(s, "static int lzmesh_u37_best(", [
    ("    unsigned nrep = (level == 1) ? 1u : 3u;",
     "    unsigned nrep = (level == 1) ? 1u : 3u;\n    C_BEST_Q++;", 1),
    ("    if (pos + LZMESH_U37_MINREP > size)\n        return 0;",
     "    if (pos + LZMESH_U37_MINREP > size) {\n        C_BEST_E1++;\n        return 0;\n    }", 1),
    ("    if (pos + 9u > size)\n        return 0;",
     "    if (pos + 9u > size) {\n        C_BEST_E2++;\n        return 0;\n    }", 1),
    ("                               bdist)) {\n        *is_rep = 1;",
     "                               bdist)) {\n        C_BEST_REP++;\n        *is_rep = 1;", 1),
    ("recent[0])) {\n            *is_rep = 0;",
     "recent[0])) {\n            C_BEST_MX1++;\n            *is_rep = 0;", 1),
    ("        return 0;\n    }\n    if (lzmesh_u37_slot_best_r0",
     "        { C_BEST_MX0++; return 0; }\n    }\n    if (lzmesh_u37_slot_best_r0", 1),
    ("ycon, ywin)) {\n        *is_rep = 0;",
     "ycon, ywin)) {\n        C_BEST_SLOT1++;\n        *is_rep = 0;", 1),
    ("    }\n    return 0;",
     "    }\n    { C_BEST_SLOT0++; return 0; }", 1),
])

# 2. PARSE_Q (global unique call)
a2 = ("        chave = lzmesh_u37_best(src, size, pos, head, prev, big, small,\n"
      "                                hb, recent, &clen, &cdist, &cis_rep,\n"
      "                                level, last_m, last_end, last_rep, 0,\n"
      "                                i5v, i5md.ycon, i5md.ywin);")
assert s.count(a2) == 1
s = s.replace(a2, a2 + "\n        C_PARSE_Q++; if (chave) C_PARSE_HIT++; else C_PARSE_MISS++;")

# 3. SKIP block (custom bounds)
si = s.index("        if (!chave) {")
sj = s.index("            pos += step;", si) + len("            pos += step;\n            continue;\n        }")
head, reg, tail = s[:si], s[si:sj], s[sj:]
skip_patches = [
    ("            size_t step = (size_t)1u + (litrun >> 8);",
     "            size_t step = (size_t)1u + (litrun >> 8);\n"
     "            C_SKIP_FIRE++; C_SKIP_LITRUNSUM += litrun;\n"
     "            if (step == 1u) C_SKIP_S1++; else if (step == 2u) C_SKIP_S2++; else C_SKIP_S3P++;", 1),
    ("            if (qbr_cutlive) {",
     "            if (qbr_cutlive) {\n                C_SKIP_QBR++;", 1),
    ("                if (ci < ncut && pos + step > cuts[ci])\n                    step = cuts[ci] - pos;",
     "                if (ci < ncut && pos + step > cuts[ci]) {\n"
     "                    C_SKIP_QBRTR++;\n                    step = cuts[ci] - pos;\n                }", 1),
    ("            if (lzmesh_i5_on(level)) {",
     "            if (lzmesh_i5_on(level)) {\n                C_SKIP_I5++;", 1),
    ("            } else {\n                lzmesh_h1_store_visit(head, prev, big, small, src, size,",
     "            } else {\n                C_SKIP_VISIT++;\n                lzmesh_h1_store_visit(head, prev, big, small, src, size,", 1),
    ("&i5md, i5m, i5ts);\n                if (pos + step > size)\n                    step = size - pos;",
     "&i5md, i5m, i5ts);\n                if (pos + step > size) {\n"
     "                    C_SKIP_TAIL_I5++;\n                    step = size - pos;\n                }", 1),
    ("pos, hb, level, stored);\n                if (pos + step > size)\n                    step = size - pos;",
     "pos, hb, level, stored);\n                if (pos + step > size) {\n"
     "                    C_SKIP_TAIL_VISIT++;\n                    step = size - pos;\n                }", 1),
]
for find, repl, cnt in skip_patches:
    n = reg.count(find)
    assert n == cnt, f"SKIP :: {find[:60]!r} count {n} != {cnt}"
    reg = reg.replace(find, repl)
s = head + reg + tail

# 4. PROBE region
s = patch_region(s, "static int lzmesh_h3_probe(", [
    ("    cpos = is_first ? off + 1u : off;",
     "    cpos = is_first ? off + 1u : off;\n"
     "    C_PROBE_CALL++; C_PROBE_SPAN += (end >= start) ? (end - start) : 0u;", 1),
    ("        lit[li++] = src[off];\n    }\n    for (t = start; t < end; t++) {",
     "        lit[li++] = src[off];\n    }\n    for (t = start; t < end; t++) {\n        C_PROBE_T++;", 1),
    ("        for (t = start; t < end; t++) {",
     "        for (t = start; t < end; t++) {\n            C_PROBE_T2++;", 1),
    ("            if (!toks[t].is_new)\n                continue;",
     "            if (!toks[t].is_new) { C_PROBE_T2REP++; continue; }\n            C_PROBE_T2NEW++;", 1),
    ("        for (u = 0u; u < run; u++) {",
     "        for (u = 0u; u < run; u++) {\n            C_PROBE_LITF++;", 1),
    ("        if (nw) {",
     "        if (nw) {\n            C_PROBE_NEW++;", 1),
    ("            unsigned slot = toks[t].slot;",
     "            C_PROBE_REP++;\n            unsigned slot = toks[t].slot;", 1),
    ("            if (ms == 31u) {",
     "            if (ms == 31u) {\n                C_PROBE_MS31++;", 1),
    ("            if (ms == 7u) {",
     "            if (ms == 7u) {\n                C_PROBE_MS7++;", 1),
    ("            if (lit_f == 3u) {\n                uint8_t eb[5];\n"
     "                unsigned n = lzmesh_u7_len_escape_write(run - 3u,",
     "            if (lit_f == 3u) {\n                C_PROBE_LITF3++;\n                uint8_t eb[5];\n"
     "                unsigned n = lzmesh_u7_len_escape_write(run - 3u,", 2),
    ("        if (lit_f == 3u) {\n            uint8_t eb[5];\n"
     "            unsigned n = lzmesh_u7_len_escape_write(term_run - 3u,",
     "        if (lit_f == 3u) {\n            C_PROBE_TLITF3++;\n            uint8_t eb[5];\n"
     "            unsigned n = lzmesh_u7_len_escape_write(term_run - 3u,", 1),
    ("for (u = 0u; u < n; u++)",
     "for (u = 0u; u < n; u++, C_PROBE_ESC++)", 5),
    ("    if (term_run > 0u) {",
     "    if (term_run > 0u) {\n        C_PROBE_TERM++;", 1),
    ("        for (u = 0u; u < term_run; u++) {",
     "        for (u = 0u; u < term_run; u++) {\n            C_PROBE_TERMLIT++;", 1),
    ("    for (t = 1u; t < li; t++) {",
     "    for (t = 1u; t < li; t++) {\n        C_PROBE_EQ++;", 1),
    ("    for (t = 1u; t < ti; t++) {",
     "    for (t = 1u; t < ti; t++) {\n        C_PROBE_EQ++;", 1),
    ("    for (t = 1u; t < eni; t++) {",
     "    for (t = 1u; t < eni; t++) {\n        C_PROBE_EQ++;", 1),
    ("    for (t = 1u; t < di; t++) {",
     "    for (t = 1u; t < di; t++) {\n        C_PROBE_EQ++;", 1),
])

# 5. MX region (from def brace; fwd-decl ends with ';')
s = patch_region(s, "uint32_t rep0) {", [
    # final-miss FIRST (bare '    return 0;' is substring of deeper returns)
    ("    }\n    return 0;",
     "    }\n    { r12c_lkhist(_lk); C_MX_MISS++; return 0; }", 1),
    ("    int32_t q;",
     "    int32_t q;\n    C_MX_Q++; unsigned _lk = 0u;", 1),
    ("    int p11_hide = (pos == last_end);",
     "    int p11_hide = (pos == last_end);\n    if (p11_hide) C_MX_HIDE++;", 1),
    ("    q = head[lzmesh_s2_hx(\n        lzmesh_u2_load_n(src + pos, LZMESH_S2_MXLOAD), hb)];",
     "    q = head[lzmesh_s2_hx(\n        lzmesh_u2_load_n(src + pos, LZMESH_S2_MXLOAD), hb)];\n"
     "    if (q < 0) C_MX_Q0EMPTY++;", 1),
    ("    while (q >= 0) { /* J1: uncapped (deep writers visible) */",
     "    while (q >= 0) { /* J1: uncapped (deep writers visible) */\n        C_MX_LINK++; _lk++;", 1),
    ("        if (qq >= pos || qq >= size)\n            break;",
     "        if (qq >= pos || qq >= size) {\n            C_MX_STALEBRK++;\n            break;\n        }", 1),
    ("            }\n            continue;\n        }",
     "            }\n            C_MX_HIDDEN++;\n            continue;\n        }", 1),
    ("                    k5_have = 1;",
     "                    k5_have = 1;\n                    C_MX_K5REM++;", 1),
    ("        if (!lzmesh_mf_head_eq_r0(w8, src + qq, LZMESH_S2_MXHEAD))\n"
     "            return 0; /* D3 shadow: non-verifying blocks older */",
     "        if (!lzmesh_mf_head_eq_r0(w8, src + qq, LZMESH_S2_MXHEAD)) {\n"
     "            r12c_lkhist(_lk); C_MX_D3KILL++;\n"
     "            return 0; /* D3 shadow: non-verifying blocks older */\n        }", 1),
    ("                *blen = ln;\n                *bdist = dist;\n                return 1;",
     "                r12c_lkhist(_lk); C_MX_HITE6++;\n"
     "                *blen = ln;\n                *bdist = dist;\n                return 1;", 1),
    ("         * always >=6 and loss_ok here. */\n        *blen = ln;",
     "         * always >=6 and loss_ok here. */\n"
     "        r12c_lkhist(_lk); C_MX_HITEXT++;\n        *blen = ln;", 1),
    ("            return 0; /* K5: defer to rep@P+1 */",
     "            { r12c_lkhist(_lk); C_MX_K5DEFER++; return 0; } /* K5: defer to rep@P+1 */", 1),
    ("        *blen = k5_flen;\n        *bdist = k5_fdist;\n        return 1;",
     "        r12c_lkhist(_lk); C_MX_HITK5++;\n"
     "        *blen = k5_flen;\n        *bdist = k5_fdist;\n        return 1;", 1),
])

open(DST, "w").write(s)
print(f"census {SRC} -> {DST} ok ({len(s)} bytes)")
