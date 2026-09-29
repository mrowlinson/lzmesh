#!/usr/bin/env python3
"""P11-WINS census injector (ship-off; scratch builds only, never committed to port/).

Inserts static counters into a COPY of port/src/lzmesh_enc.c @2ebb15d6.
Usage: python3 census_inject.py lzmesh_enc.c
Dump: LZMESH_CENSUS=1 enables destructor stderr dump.
"""
import sys

HDR = r'''
/* P11-WINS census (ship-off instrument; behavior-neutral counters). */
static unsigned long long p11_cu_calls, p11_cu_lvl1, p11_cu_lvl9, p11_cu_gap,
    p11_cu_g0, p11_cu_gs, p11_cu_gm, p11_cu_gl, p11_cu_span, p11_cu_spanit,
    p11_cu_back, p11_cu_win;
static unsigned long long p11_h1_calls, p11_h1_lvl1, p11_h1_lvl9, p11_h1_gap, p11_h1_g0,
    p11_h1_gs, p11_h1_gm, p11_h1_gl, p11_h1_span, p11_h1_spanit, p11_h1_back,
    p11_h1_win;
static unsigned long long p11_i4_calls, p11_i4_gap, p11_i4_back, p11_i4_big,
    p11_i4_span, p11_g6_calls, p11_g6b_calls;
static unsigned long long p11_sl_calls, p11_sl_w7, p11_sl_w5, p11_sl_w3,
    p11_sl_w9, p11_sl_ext, p11_sl_yfe, p11_sl_yfd, p11_sl_w9s, p11_sl_qt;
static unsigned long long p11_s2_calls, p11_s2_l0, p11_s2_links, p11_s2_hide,
    p11_s2_ext, p11_s2_k5;
static unsigned long long p11_h3s_calls, p11_h3s_takes, p11_h3p_calls,
    p11_h3p_tok, p11_h3p_lit, p11_h3p_new, p11_ext_calls, p11_ext_neon;
__attribute__((destructor)) static void p11_dump(void) {
    if (getenv("LZMESH_CENSUS") == NULL) return;
    fprintf(stderr, "CU calls=%llu l1=%llu l9=%llu gap=%llu g0=%llu gs=%llu gm=%llu gl=%llu span=%llu spanit=%llu back=%llu win=%llu\n",
        p11_cu_calls, p11_cu_lvl1, p11_cu_lvl9, p11_cu_gap, p11_cu_g0, p11_cu_gs, p11_cu_gm, p11_cu_gl, p11_cu_span, p11_cu_spanit, p11_cu_back, p11_cu_win);
    fprintf(stderr, "H1 calls=%llu l1=%llu l9=%llu gap=%llu g0=%llu gs=%llu gm=%llu gl=%llu span=%llu spanit=%llu back=%llu win=%llu\n",
        p11_h1_calls, p11_h1_lvl1, p11_h1_lvl9, p11_h1_gap, p11_h1_g0, p11_h1_gs, p11_h1_gm, p11_h1_gl, p11_h1_span, p11_h1_spanit, p11_h1_back, p11_h1_win);
    fprintf(stderr, "I4 calls=%llu gap=%llu back=%llu big=%llu span=%llu G6=%llu G6B=%llu\n",
        p11_i4_calls, p11_i4_gap, p11_i4_back, p11_i4_big, p11_i4_span, p11_g6_calls, p11_g6b_calls);
    fprintf(stderr, "SLOT calls=%llu w7=%llu w5=%llu w3=%llu w9=%llu ext=%llu yfe=%llu yfd=%llu w9steps=%llu qt=%llu\n",
        p11_sl_calls, p11_sl_w7, p11_sl_w5, p11_sl_w3, p11_sl_w9, p11_sl_ext, p11_sl_yfe, p11_sl_yfd, p11_sl_w9s, p11_sl_qt);
    fprintf(stderr, "S2 calls=%llu l0=%llu links=%llu hide=%llu ext=%llu k5=%llu\n",
        p11_s2_calls, p11_s2_l0, p11_s2_links, p11_s2_hide, p11_s2_ext, p11_s2_k5);
    fprintf(stderr, "H3S calls=%llu takes=%llu H3P calls=%llu tok=%llu lit=%llu new=%llu EXT calls=%llu neon=%llu\n",
        p11_h3s_calls, p11_h3s_takes, p11_h3p_calls, p11_h3p_tok, p11_h3p_lit, p11_h3p_new, p11_ext_calls, p11_ext_neon);
}
'''

CU_ENTRY = '''    { size_t p11g = (m > ins) ? (m - ins) : 0u, p11s = (end > span_lo) ? (end - span_lo) : 0u;
    p11_cu_calls++; p11_cu_gap += (unsigned long long)p11g; p11_cu_span += (unsigned long long)p11s;
    if (level == 1) p11_cu_lvl1++; else if (level == 9) p11_cu_lvl9++;
    if (p11g == 0u) p11_cu_g0++; else if (p11g <= 8u) p11_cu_gs++; else if (p11g <= 64u) p11_cu_gm++; else p11_cu_gl++; }'''
H1_ENTRY = CU_ENTRY.replace('p11_cu_', 'p11_h1_')
I4_ENTRY = '''    { size_t p11g = (m > ins) ? (m - ins) : 0u;
    p11_i4_calls++; p11_i4_gap += (unsigned long long)p11g; }'''

# (lineno_1based, mode, expected_substr, payload)
EDITS = [
    (17, 'after', '#endif', HDR),
    (10484, 'after', 'unsigned hb) {', '    p11_g6_calls++;'),
    (10500, 'after', 'unsigned hb) {', '    p11_g6b_calls++;'),
    (10628, 'after', 'uint32_t need) {', '    p11_ext_calls++;'),
    (10631, 'before', 'extend_neon', '    p11_ext_neon++;'),
    (10807, 'after', 'int32_t q;', '    p11_s2_calls++;'),
    (10819, 'before', 'while (q >= 0)', '    if (q < 0) p11_s2_l0++;'),
    (10819, 'after', 'while (q >= 0)', '        p11_s2_links++;'),
    (10830, 'after', 'last_rep)) {', '        p11_s2_hide++;'),
    (10837, 'after', 'LZMESH_S2_MXHEAD);', '                p11_s2_ext++;'),
    (10849, 'after', 'LZMESH_S2_MXHEAD);', '        p11_s2_ext++;'),
    (10841, 'after', 'k5_have = 1;', '                    p11_s2_k5++;'),
    (10929, 'after', 'uint32_t q;', '    p11_sl_calls++;'),
    (10937, 'before', 'uint32_t ln = lzmesh_u37_extend', '            p11_sl_ext++;'),
    (10941, 'after', '*blen = ln;', '            p11_sl_w7++;'),
    (10951, 'before', 'uint32_t ln = lzmesh_u37_extend', '            p11_sl_ext++;'),
    (10955, 'after', '*blen = ln;', '            p11_sl_w5++;'),
    (10967, 'before', 'uint32_t ln = lzmesh_u37_extend', '            p11_sl_ext++;'),
    (10976, 'after', 'winpos HIT', '            p11_sl_yfe++;'),
    (10981, 'after', 'never-touched S: decline', '                p11_sl_yfd++;'),
    (10983, 'after', '*blen = ln;', '                p11_sl_w3++;'),
    (10997, 'after', 'steps++;', '                p11_sl_w9s++;'),
    (11000, 'before', 'uint32_t ln = lzmesh_u37_extend', '                    p11_sl_ext++;'),
    (11004, 'after', '*blen = ln;', '                    p11_sl_w9++;'),
    (11014, 'after', '        }', '            p11_sl_qt++;'),
    (11191, 'after', 'size_t k;', H1_ENTRY),
    (11198, 'after', 'span_lo; i < end; i++) {', '        p11_h1_spanit++;'),
    (11215, 'after', 'for (i = m; i > ins;) {', '        p11_h1_back++;'),
    (11228, 'after', 'g6_store_big(big, src, size, i, hb);', '                p11_h1_win++;'),
    (11296, 'after', 'size_t k;', I4_ENTRY),
    (11306, 'after', 'for (i = m; i > ins;) {', '        p11_i4_back++;'),
    (11311, 'after', 'g6_store_big(big, src, size, i, hb);', '            p11_i4_big++;'),
    (11326, 'after', 'if (p->pok) {', '        p11_i4_span += (unsigned long long)((p->phi > p->plo) ? (p->phi - p->plo) : 0u);'),
    (12083, 'after', 'size_t k;', CU_ENTRY),
    (12090, 'after', 'span_lo; i < end; i++) {', '        p11_cu_spanit++;'),
    (12099, 'after', 'for (i = m; i > ins;) {', '        p11_cu_back++;'),
    (12111, 'after', 'big[s] = (uint32_t)i;', '                p11_cu_win++;'),
    (15413, 'after', 'int f1mid) {', '    p11_h3s_calls++; p11_h3s_takes += (unsigned long long)n_real;'),
    (15995, 'after', 'int *streams_ok) {', '    p11_h3p_calls++;'),
    (16028, 'after', 'uint32_t run = toks[t].litrun;', '        p11_h3p_tok++; p11_h3p_lit += (unsigned long long)run;'),
    (16050, 'after', 'dist_split(dist, &sb, &low, &suf);', '            p11_h3p_new++;'),
]


def main():
    p = sys.argv[1]
    lines = open(p).read().split('\n')
    ins = {}
    for ln, mode, exp, pay in EDITS:
        cur = lines[ln - 1]
        assert exp in cur, 'line %d: %r not in %r' % (ln, exp, cur)
        ins.setdefault(ln, []).append((mode, pay))
    out = []
    for i, cur in enumerate(lines, start=1):
        if i in ins:
            for mode, pay in ins[i]:
                if mode == 'before':
                    out.append(pay)
            out.append(cur)
            for mode, pay in ins[i]:
                if mode == 'after':
                    out.append(pay)
        else:
            out.append(cur)
    open(p, 'w').write('\n'.join(out))
    print('census injected: %d edits' % len(EDITS))


main()
