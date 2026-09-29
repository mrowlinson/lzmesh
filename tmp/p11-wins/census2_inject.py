#!/usr/bin/env python3
"""P11-WINS census2 injector: D5a identical re-store rates + s2 hide shape.

Ship-off; scratch builds only. Usage: python3 census2_inject.py lzmesh_enc.c
Dump: LZMESH_CENSUS=1 (any value incl empty... note: must be SET).
"""
import sys

HDR = r'''
/* P11-WINS census2 (ship-off instrument; behavior-neutral). */
static unsigned long long p11_g3_tot, p11_g3_same, p11_g5_tot, p11_g5_same,
    p11_g7_tot, p11_g7_same, p11_gb5_tot, p11_gb5_same, p11_gb7_tot,
    p11_gb7_same, p11_sp3_tot, p11_sp3_same, p11_sp5_tot, p11_sp5_same,
    p11_sp1_tot, p11_sp1_same, p11_win_tot, p11_win_same, p11_i4b_tot,
    p11_s2_peq, p11_s2_htrue;
__attribute__((destructor)) static void p11_dump2(void) {
    if (getenv("LZMESH_CENSUS") == NULL) return;
    fprintf(stderr, "G6 small3 tot=%llu same=%llu h2 tot=%llu same=%llu h1 tot=%llu same=%llu\n",
        p11_g3_tot, p11_g3_same, p11_g5_tot, p11_g5_same, p11_g7_tot, p11_g7_same);
    fprintf(stderr, "G6B h2 tot=%llu same=%llu h1 tot=%llu same=%llu SPAN s3 tot=%llu same=%llu s5 tot=%llu same=%llu s1 tot=%llu same=%llu WIN tot=%llu same=%llu I4B tot=%llu\n",
        p11_gb5_tot, p11_gb5_same, p11_gb7_tot, p11_gb7_same, p11_sp3_tot, p11_sp3_same, p11_sp5_tot, p11_sp5_same, p11_sp1_tot, p11_sp1_same, p11_win_tot, p11_win_same, p11_i4b_tot);
    fprintf(stderr, "S2 peq=%llu htrue=%llu\n", p11_s2_peq, p11_s2_htrue);
}
'''


def g6rep(h, hb, n, c3, c5):
    s = 'small' if h == 'h3' else 'big'
    idx = ('lzmesh_u2_h3(\n            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))'
           if h == 'h3' else
           'lzmesh_u2_%s(lzmesh_u2_load_n(src + ins, %su),\n                         hb)' % (h, n))
    return ('''    if (ins + %su <= size) {
        uint32_t p11s = %s;
        p11_%s_tot++;
        if (%s[p11s] == (uint32_t)ins) p11_%s_same++;
        %s[p11s] = (uint32_t)ins;
    }''' % (n, idx, c5, s, c5, s))


REPS = [
    (10485, 10487, g6rep('h3', None, '3', None, 'g3')),
    (10488, 10490, g6rep('h2', None, '5', None, 'g5')),
    (10491, 10493, g6rep('h1', None, '7', None, 'g7')),
    (10501, 10503, g6rep('h2', None, '5', None, 'gb5')),
    (10504, 10506, g6rep('h1', None, '7', None, 'gb7')),
    (11902, 11902, '''            { p11_sp3_tot++; if (small[s] == (uint32_t)i) p11_sp3_same++; small[s] = (uint32_t)i; }'''),
    (11963, 11963, '''            { p11_sp5_tot++; if (big[s] == (uint32_t)i) p11_sp5_same++; big[s] = (uint32_t)i; }'''),
    (11969, 11969, '''                { p11_sp1_tot++; if (big[s1] == (uint32_t)i) p11_sp1_same++; big[s1] = (uint32_t)i; }'''),
    (12111, 12111, '''                { p11_win_tot++; if (big[s] == (uint32_t)i) p11_win_same++; big[s] = (uint32_t)i; }'''),
    (11311, 11311, '''            { p11_i4b_tot++; lzmesh_u37_g6_store_big(big, src, size, i, hb); }'''),
]
INS = [
    (10819, 'before', 'while (q >= 0)', '    if (pos == last_end) p11_s2_peq++;'),
    (10830, 'after', 'last_rep)) {', '            p11_s2_htrue++;'),
]


def main():
    p = sys.argv[1]
    lines = open(p).read().split('\n')
    ops = []
    for ln, mode, exp, pay in INS:
        ops.append((ln, mode, exp, pay, None))
    for a, b, new in REPS:
        ops.append((a, 'rep', None, new, b))
    for ln, mode, exp, pay, b in sorted(ops, reverse=True):
        cur = lines[ln - 1]
        if mode == 'rep':
            old = lines[ln - 1:b]
            assert len(old) == b - ln + 1 and all(l.strip() for l in old), (ln, b, old)
            lines[ln - 1:b] = [pay]
        else:
            assert exp in cur, 'ins %d: %r not in %r' % (ln, exp, cur)
            lines[ln - 1] = (pay + '\n' + cur) if mode == 'before' else (cur + '\n' + pay)
    assert '#endif' in lines[16], lines[16]
    lines[16] = lines[16] + '\n' + HDR
    open(p, 'w').write('\n'.join(lines))
    print('census2 injected: %d reps + %d inserts' % (len(REPS), len(INS)))


main()
