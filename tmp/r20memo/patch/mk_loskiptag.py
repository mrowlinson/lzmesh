#!/usr/bin/env python3
"""mk_loskiptag.py — enc_tip.c -> enc_loskiptag.c (R20 lo-skip liveness, Q2).

Tag-watch rig: tags non-same span_lo store values (side tables parallel
to big/small, tag=monotonic nonzero id); clears on ANY later store (all
50 R19 sites); consume-watch on every query-load site (cascade 12 +
C1 3 + trh-guards 3); tag tables reset at parse entry per encode.
Read-only probes (tables/bytes identical); recon gates EXACT.
Line numbers from R19 SITES (R20 tip == R19 tip for port/).
Usage: mk_loskiptag.py <enc_tip.c> <enc_loskiptag.c>
"""
import re
import sys

SRC, DST = sys.argv[1], sys.argv[2]

HOOK = r'''
/* R20-LOSKIP tag-watch (bed-only; byte-neutral). */
#include <stdio.h>
#include <string.h>
static unsigned R20_tag_big[(size_t)1 << 21];
static unsigned R20_tag_small[4096];
static unsigned R20_tagseq;
static unsigned long long R20_lotot[3], R20_losame[3], R20_tagged[3];
static unsigned long long R20_consume[18];
static unsigned long long R20_encodes, R20_enc_level[11];
static inline uint32_t R20_qread_big(const uint32_t *t, uint32_t s, int n) {
    if (R20_tag_big[s]) R20_consume[n]++;
    return t[s];
}
static inline uint32_t R20_qread_small(const uint32_t *t, uint32_t s, int n) {
    if (R20_tag_small[s]) R20_consume[n]++;
    return t[s];
}
static __attribute__((destructor)) void R20_loreport(void) {
    int i;
    static const char *rn[18] = {"h1only-h1", "slot-h1", "slot-h2",
        "slot-h3", "r0-h1", "r0-h2", "r0-h3", "r1-h1", "r1-h2", "r1-h3",
        "o4a-h3", "o4b-h3", "c1-h3", "c1-h2", "c1-h1", "trh-h3",
        "trh-h2", "trh-h1"};
    for (i = 0; i < 3; i++)
        fprintf(stderr, "R20LO leg%d lotot=%llu losame=%llu tagged=%llu\n",
            i, R20_lotot[i], R20_losame[i], R20_tagged[i]);
    for (i = 0; i < 18; i++)
        fprintf(stderr, "R20LO cons_%s=%llu\n", rn[i], R20_consume[i]);
    fprintf(stderr, "R20LO encodes=%llu tagseq=%u\n", R20_encodes,
        R20_tagseq);
    for (i = 0; i < 11; i++)
        fprintf(stderr, "R20LO level%d=%llu\n", i, R20_enc_level[i]);
}
'''

# R19 store sites (line, writer, leg, kind); kinds: span/store/c1/g6fast
SITES = [
    (11449, 4, 0, 'g6fast'), (11450, 4, 1, 'g6fast'), (11451, 4, 2, 'g6fast'),
    (11473, 4, 1, 'g6fast'), (11474, 4, 2, 'g6fast'),
    (13041, 3, 0, 'store'), (13042, 3, 1, 'store'), (13043, 3, 2, 'storeD'),
    (13053, 3, 0, 'store'), (13059, 3, 1, 'store'), (13065, 3, 2, 'store'),
    (13149, 2, 0, 'span'), (13155, 2, 1, 'span'), (13160, 2, 2, 'span'),
    (13202, 2, 0, 'span'), (13203, 2, 1, 'span'), (13207, 2, 2, 'span'),
    (13216, 2, 0, 'span'), (13221, 2, 1, 'span'), (13225, 2, 2, 'span'),
    (13257, 2, 0, 'span'), (13259, 2, 1, 'span'), (13261, 2, 2, 'span'),
    (13268, 2, 0, 'span'), (13270, 2, 1, 'span'),
    (13276, 2, 0, 'span'), (13278, 2, 1, 'span'),
    (13283, 2, 0, 'span'),
    (13312, 1, 0, 'store'), (13320, 1, 1, 'store'), (13328, 1, 2, 'store'),
    (13405, 1, 0, 'store'), (13407, 1, 1, 'store'), (13409, 1, 2, 'store'),
    (13416, 1, 0, 'store'), (13418, 1, 1, 'store'),
    (13424, 1, 0, 'store'), (13426, 1, 1, 'store'),
    (13431, 1, 0, 'store'),
    (13434, 5, 0, 'c1'), (13436, 5, 1, 'c1'), (13438, 5, 2, 'c1'),
    (13455, 6, 1, 'store'), (13462, 6, 2, 'store'),
    (13517, 7, 1, 'store'),
]

G6TAILS = [
    ("""        small[lzmesh_u2_h3(
            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;""",
     'small', 'R20_tag_small',
     """lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(src + ins, 3u))""",
     '(uint32_t)ins'),
    ("""        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),
                         hb)] = (uint32_t)ins;""",
     'big', 'R20_tag_big',
     """lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u), hb)""",
     '(uint32_t)ins'),
    ("""        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),
                         hb)] = (uint32_t)ins;""",
     'big', 'R20_tag_big',
     """lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u), hb)""",
     '(uint32_t)ins'),
]

# query-load sites: (startline, table, N). statement may span lines.
READS = [
    (12029, 'big', 0), (12072, 'big', 1), (12092, 'big', 2),
    (12115, 'small', 3), (12175, 'big', 4), (12187, 'big', 5),
    (12201, 'small', 6), (12275, 'big', 7), (12287, 'big', 8),
    (12301, 'small', 9), (14659, 'small', 10), (14727, 'small', 11),
]
# single-line read embeds: (line, needle, replacement)
EMBEDS = [
    (13386, '(small[c1_s3] == 0u)', '(R20_qread_small(small, c1_s3, 12) == 0u)'),
    (13390, '(big[c1_s2] == 0u)', '(R20_qread_big(big, c1_s2, 13) == 0u)'),
    (13394, '(big[c1_s1] == 0u)', '(R20_qread_big(big, c1_s1, 14) == 0u)'),
    (13310, '(small[s] != 0u)', '(R20_qread_small(small, s, 15) != 0u)'),
    (13318, '(big[s] != 0u)', '(R20_qread_big(big, s, 16) != 0u)'),
    (13326, '(big[s] != 0u)', '(R20_qread_big(big, s, 17) != 0u)'),
]

text = open(SRC).read()
anchor = '#include <arm_neon.h>'
assert anchor in text, 'hook anchor missing'
text = text.replace(anchor, anchor + '\n' + HOOK, 1)
lines = text.split('\n')
nl_inj = HOOK.count('\n') + 1


def tagtbl(tbl):
    return 'R20_tag_big' if tbl == 'big' else 'R20_tag_small'


def qread(tbl):
    return 'R20_qread_big' if tbl == 'big' else 'R20_qread_small'


pat = re.compile(
    r'^(\s*)(big|small)\[(.+)\] = (\(uint32_t\)[A-Za-z0-9_]+|0u);$')

n_patch = 0
for (ln, w, leg, kind) in SITES:
    idx = (ln - 1) + nl_inj
    m = pat.match(lines[idx])
    assert m, 'store @%d no match: %r' % (ln, lines[idx])
    ind, tbl, slot, val = m.group(1), m.group(2), m.group(3), m.group(4)
    tag = tagtbl(tbl)
    if kind == 'span':
        lines[idx] = (f'{ind}{{ uint32_t _sv = (uint32_t){val}; uint32_t _sc = '
                     f'{tbl}[{slot}]; '
                     f'if (i == span_lo) {{ R20_lotot[{leg}]++; '
                     f'if (_sc == _sv) R20_losame[{leg}]++; }} '
                     f'{tbl}[{slot}] = _sv; {tag}[{slot}] = 0u; '
                     f'if (i == span_lo && _sc != _sv) {{ '
                     f'if (++R20_tagseq == 0u) R20_tagseq = 1u; '
                     f'{tag}[{slot}] = R20_tagseq; R20_tagged[{leg}]++; }} }}')
    else:
        lines[idx] = (f'{ind}{{ {tbl}[{slot}] = {val}; {tag}[{slot}] = 0u; }}')
    n_patch += 1

# READS descending (multi-line collapse shifts below; descending is safe).
for (ln, tbl, n) in sorted(READS, reverse=True):
    idx = (ln - 1) + nl_inj
    # gather statement through first ';'
    stmt_lines = []
    k = idx
    while True:
        stmt_lines.append(lines[k])
        if ';' in lines[k]:
            break
        k += 1
        assert k - idx < 6, 'read @%d runaway' % ln
    stmt = ' '.join(l.strip() for l in stmt_lines)
    m = re.match(r'^(uint32_t \w+ = |q = )(big|small)\[(.+)\];$', stmt)
    assert m, 'read @%d no match: %r' % (ln, stmt)
    pre, t2, slot = m.group(1), m.group(2), m.group(3)
    assert t2 == tbl, 'read @%d table' % ln
    ind = re.match(r'^(\s*)', lines[idx]).group(1)
    new = f'{ind}{pre}{qread(tbl)}({tbl}, ({slot}), {n});'
    lines[idx:k + 1] = [new]
    n_patch += 1

text = '\n'.join(lines)
for gi, (stmt, tbl, tag, slot, val) in enumerate(G6TAILS):
    n = text.count(stmt)
    assert n >= 1, 'g6tail %d count=%d' % (gi, n)
    ind = '        '
    text = text.replace(stmt, f'{ind}{{ {tbl}[{slot}] = {val}; {tag}[{slot}] = 0u; }}')
    n_patch += n

# EMBEDS by search (shift-immune).
for (ln, needle, repl) in EMBEDS:
    n = text.count(needle)
    # trh big guard text appears twice (13318/13326) with different N:
    # handled below positionally.
    if n != 1:
        assert needle == '(big[s] != 0u)' and n == 2, 'embed %d' % ln
        continue
    text = text.replace(needle, repl, 1)
    n_patch += 1
# positional trh-big guards: first=(13318,N16), second=(13326,N17)
parts = text.split('(big[s] != 0u)')
assert len(parts) == 3, 'trh-big split'
text = (parts[0] + '(R20_qread_big(big, s, 16) != 0u)' + parts[1]
        + '(R20_qread_big(big, s, 17) != 0u)' + parts[2])
n_patch += 2

# parse-entry reset
P_ANC = "static size_t lzmesh_u37_parse(const uint8_t *src, size_t size,"
assert text.count(P_ANC) == 1
i = text.index(P_ANC)
j = text.index("{", i)
reset = ("\n    memset(R20_tag_big, 0, sizeof R20_tag_big); "
         "memset(R20_tag_small, 0, sizeof R20_tag_small); "
         "R20_encodes++; "
         "if (level >= 0 && level <= 9) R20_enc_level[level]++; else R20_enc_level[10]++;")
text = text[:j + 1] + reset + text[j + 1:]
n_patch += 1

open(DST, 'w').write(text)
print('loskiptag patched OK (%d sites)' % n_patch)
