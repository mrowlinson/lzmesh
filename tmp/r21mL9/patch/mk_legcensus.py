#!/usr/bin/env python3
"""R21-mL9 leg-census bed: counter probes in bestcall cascade (count-only).
Usage: mk_legcensus.py <src-enc.c> <dst-enc.c>
Asserts every anchor; behavior-identical (counters only)."""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
t = open(SRC).read()

HDR = '#include <stdio.h>\n' + ''.join(
    f'static unsigned long long LC_{n};\n' for n in (
        ['C_calls', 'C_rep_calls', 'C_rep_win',
         'R_probe', 'R_rf', 'R_he', 'R_hepass', 'R_ext', 'R_floor', 'R_win',
         'STOCK_rep', 'STOCK_slot', 'STOCK_h1',
         'P_calls', 'P_rep_calls', 'P_rep_win']
        + [f'{p}_h{i}_{s}' for p in ('C', 'P') for i in (1, 2, 3)
           for s in ('pr', 'qok', 'he', 'ext', 'lt', 'ff', 'win')]
        + [f'{p}_h3_d{k}' for p in ('C', 'P') for k in (3, 4, 5, 6)]
        + ['C_yf', 'P_yf'])) + (
    '__attribute__((destructor)) static void lc_dump(void) {\n'
    '#define LC_P(n) fprintf(stderr, "LC_' + '%s' % '\"#n\"' + ' %llu\\n", LC_##n)\n'
    '    LC_P(C_calls); LC_P(C_rep_calls); LC_P(C_rep_win);\n'
    '    LC_P(R_probe); LC_P(R_rf); LC_P(R_he); LC_P(R_hepass); LC_P(R_ext); LC_P(R_floor); LC_P(R_win);\n'
    '    LC_P(STOCK_rep); LC_P(STOCK_slot); LC_P(STOCK_h1);\n'
    '    LC_P(P_calls); LC_P(P_rep_calls); LC_P(P_rep_win);\n'
    '    LC_P(C_h1_pr); LC_P(C_h1_qok); LC_P(C_h1_he); LC_P(C_h1_ext); LC_P(C_h1_lt); LC_P(C_h1_ff); LC_P(C_h1_win);\n'
    '    LC_P(C_h2_pr); LC_P(C_h2_qok); LC_P(C_h2_he); LC_P(C_h2_ext); LC_P(C_h2_lt); LC_P(C_h2_ff); LC_P(C_h2_win);\n'
    '    LC_P(C_h3_pr); LC_P(C_h3_qok); LC_P(C_h3_he); LC_P(C_h3_ext); LC_P(C_h3_lt); LC_P(C_h3_ff); LC_P(C_h3_win);\n'
    '    LC_P(C_h3_d3); LC_P(C_h3_d4); LC_P(C_h3_d5); LC_P(C_h3_d6); LC_P(C_yf);\n'
    '    LC_P(P_h1_pr); LC_P(P_h1_qok); LC_P(P_h1_he); LC_P(P_h1_ext); LC_P(P_h1_lt); LC_P(P_h1_ff); LC_P(P_h1_win);\n'
    '    LC_P(P_h2_pr); LC_P(P_h2_qok); LC_P(P_h2_he); LC_P(P_h2_ext); LC_P(P_h2_lt); LC_P(P_h2_ff); LC_P(P_h2_win);\n'
    '    LC_P(P_h3_pr); LC_P(P_h3_qok); LC_P(P_h3_he); LC_P(P_h3_ext); LC_P(P_h3_lt); LC_P(P_h3_ff); LC_P(P_h3_win);\n'
    '    LC_P(P_h3_d3); LC_P(P_h3_d4); LC_P(P_h3_d5); LC_P(P_h3_d6); LC_P(P_yf);\n'
    '}\n')


def fnrange(text, defpat):
    i = text.index(defpat)
    j = text.index('\n}\n', i) + 1
    return i, j


def sub1(seg, old, new, tag):
    assert seg.count(old) == 1, f'{tag}: count={seg.count(old)} :: {old[:60]!r}'
    return seg.replace(old, new)


def subN(seg, old, new, n, tag):
    assert seg.count(old) == n, f'{tag}: count={seg.count(old)} want {n}'
    return seg.replace(old, new)


def patch_slot(seg, p, pos):
    seg = sub1(seg, 'ywin) {', 'ywin) {\n    LC_%s_calls++;' % p, f'{p}-entry')
    legs = [('h1', '7u', 'lzmesh_u2_h1(p11_w8 & 0xFFFFFFFFFFFFFFull, hb)', '7'),
            ('h2', '5u', 'lzmesh_u2_h2(p11_w8 & 0xFFFFFFFFFFull, hb)', '5'),
            ('h3', '3u', None, '3')]
    for leg, nu, hfn, need in legs:
        deep = (leg == 'h3')
        gind = '        ' if deep else '    '
        oind = '            ' if deep else '        '
        gcont = gind + '    '
        ocont = oind + '    '
        if hfn:
            seg = sub1(seg, f'q = big[{hfn}];',
                       f'LC_{p}_{leg}_pr++; q = big[{hfn}];', f'{p}-{leg}-pr')
        else:
            seg = sub1(seg, 'q = small[s];',
                       f'LC_{p}_{leg}_pr++; q = small[s];', f'{p}-{leg}-pr')
        seg = sub1(seg,
                   f'{gind}if ((size_t)q < {pos}\n{gcont}&& lzmesh_mf_head_eq_r0(p11_w8, src + q, {nu})) {{',
                   f'{gind}if (((size_t)q < {pos} ? (LC_{p}_{leg}_qok++, 1) : 0)\n'
                   f'{gcont}&& (lzmesh_mf_head_eq_r0(p11_w8, src + q, {nu}) ? (LC_{p}_{leg}_he++, 1) : 0)) {{',
                   f'{p}-{leg}-gate')
        seg = sub1(seg,
                   f'uint32_t ln = lzmesh_u37_extend(src, size, {pos}, (size_t)q, {nu});',
                   f'uint32_t ln = lzmesh_u37_extend(src, size, {pos}, (size_t)q, {nu}); LC_{p}_{leg}_ext++;',
                   f'{p}-{leg}-ext')
        pre = (f'{{ if (ln < {need}u) LC_{p}_{leg}_lt++; else if (dist >= lzmesh_p3_filt_maxd[ln < 6u ? ln : 6u]) '
               f'LC_{p}_{leg}_ff++; else LC_{p}_{leg}_win++; }}\n{oind}')
        if leg == 'h3':
            pre = ('{ if (dist < 4096u) LC_%s_h3_d3++; else if (dist < 65536u) LC_%s_h3_d4++; '
                   'else if (dist < 1048576u) LC_%s_h3_d5++; else LC_%s_h3_d6++; '
                   'if (ln < 3u) LC_%s_h3_lt++; else if (dist >= lzmesh_p3_filt_maxd[ln < 6u ? ln : 6u]) '
                   'LC_%s_h3_ff++; else LC_%s_h3_win++; }\n%s') % (p, p, p, p, p, p, p, oind)
        seg = sub1(seg,
                   f'{oind}if (ln < {need}u\n{ocont}|| dist >= lzmesh_p3_filt_maxd[ln < 6u ? ln : 6u])',
                   pre + f'if (ln < {need}u\n{ocont}|| dist >= lzmesh_p3_filt_maxd[ln < 6u ? ln : 6u])',
                   f'{p}-{leg}-out')
    seg = sub1(seg, '/* never-touched S: decline (fall to miss, as before). */',
               '/* never-touched S: decline (fall to miss, as before). */ LC_%s_yf++;' % p, f'{p}-yf')
    return seg


def patch_rep_call(seg, p):
    seg = sub1(seg, 'uint32_t *blen, uint32_t *bdist) {',
               'uint32_t *blen, uint32_t *bdist) {\n    LC_%s_rep_calls++;' % p, f'{p}-rep-entry')
    n = seg.count('return 1;')
    assert n in (2, 4), f'{p}-rep-wins: {n}'
    return seg.replace('return 1;', '{ LC_%s_rep_win++; return 1; }' % p)


def patch_r8(seg):
    seg = sub1(seg, 'uint32_t *blen, uint32_t *bdist) {',
               'uint32_t *blen, uint32_t *bdist) {\n    LC_R_probe++;', 'r8-entry')
    seg = sub1(seg, 'if ((uint64_t)r - 1u >= (uint64_t)pos)',
               'if (!((uint64_t)r - 1u >= (uint64_t)pos)) LC_R_rf++;\n    if ((uint64_t)r - 1u >= (uint64_t)pos)', 'r8-rf')
    seg = sub1(seg, 'if (!lzmesh_mf_head_eq_r0(mf_w8, src + qq, need))\n        return 0;',
               'LC_R_he++; if (!lzmesh_mf_head_eq_r0(mf_w8, src + qq, need))\n        return 0;\n    LC_R_hepass++;', 'r8-he')
    seg = sub1(seg, 'ln = lzmesh_u37_extend(src, size, pos, qq, need);',
               'ln = lzmesh_u37_extend(src, size, pos, qq, need); LC_R_ext++;', 'r8-ext')
    seg = sub1(seg, 'if (ln < LZMESH_U37_MINREP)',
               '{ if (ln < LZMESH_U37_MINREP) LC_R_floor++; else LC_R_win++; }\n    if (ln < LZMESH_U37_MINREP)', 'r8-floor')
    return seg


def patch_entry(seg, ctr, tag):
    old = ') {\n'
    assert seg.count(old) >= 1, f'{tag}: no def end'
    return seg.replace(old, ') {\n    LC_%s++;\n' % ctr, 1)


# locate functions (def line order in file)
i0, j0 = fnrange(t, 'lzmesh_u37_rep_best(const uint8_t')
i1, j1 = fnrange(t, 'lzmesh_r8_rep_probe(const uint8_t')
i2, j2 = fnrange(t, 'lzmesh_u37_rep_best_r0(const uint8_t')
i3, j3 = fnrange(t, 'lzmesh_u37_slot_best_h1only(const uint8_t')
i4, j4 = fnrange(t, 'lzmesh_u37_slot_best(const uint8_t')
i5, j5 = fnrange(t, 'lzmesh_u37_slot_best_r0(const uint8_t')
i6, j6 = fnrange(t, 'lzmesh_u37_rep_best_r1(const uint8_t')
i7, j7 = fnrange(t, 'lzmesh_u37_slot_best_r1(const uint8_t')
assert i0 < i1 < i2 < i3 < i4 < i5 < i6 < i7, 'fn order moved!'

segs = [(i0, j0, lambda s: patch_entry(s, 'STOCK_rep', 'stock-rep')),
        (i1, j1, patch_r8),
        (i2, j2, lambda s: patch_rep_call(s, 'C')),
        (i3, j3, lambda s: patch_entry(s, 'STOCK_h1', 'h1only')),
        (i4, j4, lambda s: patch_entry(s, 'STOCK_slot', 'stock-slot')),
        (i5, j5, lambda s: patch_slot(s, 'C', 'pos')),
        (i6, j6, lambda s: patch_rep_call(s, 'P')),
        (i7, j7, lambda s: patch_slot(s, 'P', 'pp'))]
out = t
for a, b, fn in sorted(segs, reverse=True):
    out = out[:a] + fn(out[a:b]) + out[b:]
open(DST, 'w').write(HDR + out)
print('legcensus patched OK ->', DST)
