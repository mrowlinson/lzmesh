#!/usr/bin/env python3
"""r19memo span-shadow patcher: enc_tip.c -> enc_shcnt.c / enc_shelide.c.

Hooks all 50 big/small store sites (45 single-line + 5 multi-line g6 tails):
- store counters by (writer, leg). writers: 1=flood 2=span 3=direct 4=g6
  5=C1-restore 6=skipback 7=win. legs: 0=h3(small) 1=h2(big) 2=h1(big).
- last-writer side tables (big_w 2^21 max, small_w 4096), init writer 0.
- span sites: same-value counts + overwritten last-writer breakdown.
- elide=1: span stores skipped when slot already holds the value (soundness bed).

Usage: mk_shadow.py enc_tip.c enc_shcnt.c 0 ; mk_shadow.py enc_tip.c enc_shelide.c 1
"""
import re
import sys

SRC, DST, ELIDE = sys.argv[1], sys.argv[2], int(sys.argv[3])

HOOK = r'''
/* R19-MEMO span-shadow hooks (bed-only; count variant is byte-neutral). */
#include <stdio.h>
static unsigned long long R19_cnt[8][4];
static unsigned long long R19_span_same[3];
static unsigned long long R19_span_tot[3];
static unsigned long long R19_span_lw[8][3];
static unsigned long long R19_span_same_lw[8][3];
static unsigned long long R19_setx[3];
static unsigned long long R19_sets[3];
static unsigned long long R19_span_same_lo[3];
static unsigned long long R19_span_lo_tot[3];
static unsigned char R19_big_w[(size_t)1 << 21];
static unsigned char R19_small_w[4096];
static unsigned short R19_cov[262144];
static unsigned R19_samebuf[3][250000];
static unsigned R19_samecnt[3];
static unsigned R19_covmax;
static long R19_target = -1;
#define R19_TCHK(w, leg, slot, val) do { if (R19_target >= 0 && (long)(uint32_t)(val) == R19_target) fprintf(stderr, "R19T w=%d leg=%d slot=%u\n", (w), (leg), (unsigned)(slot)); } while (0)
void R19_reset(void) {
    size_t k;
    {
        const char *e = getenv("R19_TARGET");
        R19_target = (e != NULL && e[0] != '\0') ? atol(e) : -1;
    }
    for (k = 0; k < sizeof R19_cnt / sizeof R19_cnt[0][0]; k++)
        ((unsigned long long *)R19_cnt)[k] = 0ull;
    for (k = 0; k < 3; k++)
        R19_span_same[k] = R19_span_tot[k] = R19_span_same_lo[k] =
            R19_span_lo_tot[k] = R19_setx[k] = R19_sets[k] = 0ull;
    for (k = 0; k < 8 * 3; k++)
        ((unsigned long long *)R19_span_lw)[k] = 0ull;
    for (k = 0; k < 8 * 3; k++)
        ((unsigned long long *)R19_span_same_lw)[k] = 0ull;
    for (k = 0; k < sizeof R19_big_w; k++)
        R19_big_w[k] = 0u;
    for (k = 0; k < sizeof R19_small_w; k++)
        R19_small_w[k] = 0u;
    for (k = 0; k < 262144; k++)
        R19_cov[k] = 0;
    for (k = 0; k < 3; k++)
        R19_samecnt[k] = 0;
    R19_covmax = 0;
}
void R19_report(void) {
    static const char *wn[8] =
        { "init", "flood", "span", "direct", "g6", "C1", "skip", "win" };
    static const char *ln[4] = { "h3", "h2", "h1", "c1" };
    int w, l;
    for (w = 1; w < 8; w++)
        for (l = 0; l < 3; l++)
            fprintf(stderr, "R19CNT w=%s leg=%s n=%llu\n", wn[w], ln[l],
                    R19_cnt[w][l]);
    for (l = 0; l < 3; l++)
        fprintf(stderr, "R19SPAN leg=%s tot=%llu same=%llu\n",
                ln[l], R19_span_tot[l], R19_span_same[l]);
    for (w = 0; w < 8; w++)
        for (l = 0; l < 3; l++)
            fprintf(stderr, "R19LW overwriter=span victim=%s leg=%s n=%llu\n",
                    wn[w], ln[l], R19_span_lw[w][l]);
    for (w = 0; w < 8; w++)
        for (l = 0; l < 3; l++)
            fprintf(stderr, "R19SAME victim=%s leg=%s n=%llu\n",
                    wn[w], ln[l], R19_span_same_lw[w][l]);
    for (l = 0; l < 3; l++)
        fprintf(stderr, "R19LO leg=%s lotot=%llu sameatlo=%llu\n",
                ln[l], R19_span_lo_tot[l], R19_span_same_lo[l]);
    for (l = 0; l < 3; l++)
        fprintf(stderr, "R19SET leg=%s xor=%llx sum=%llu\n",
                ln[l], R19_setx[l], R19_sets[l]);
    {
        FILE *jf = fopen(
            "/Volumes/NVME/lzmesh-cleanroom/waves/r19-memo/covjoin.bin",
            "wb");
        if (jf != NULL) {
            unsigned m = R19_covmax;
            fwrite(&m, sizeof m, 1, jf);
            fwrite(R19_cov, sizeof(unsigned short), m, jf);
            fwrite(R19_samecnt, sizeof R19_samecnt, 1, jf);
            for (l = 0; l < 3; l++)
                fwrite(R19_samebuf[l], sizeof(unsigned),
                       R19_samecnt[l], jf);
            fclose(jf);
            fprintf(stderr, "R19JOIN max=%u\n", m);
        }
    }
}
'''

# (line1, writer, leg, kind) for single-line sites; kind span|store|c1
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

# multi-line g6 tail sites: exact source -> replacement templates
G6TAILS = [
    ("""        small[lzmesh_u2_h3(
            (uint32_t)lzmesh_u2_load_n(src + ins, 3u))] = (uint32_t)ins;""",
     4, 0, 'small', 'R19_small_w',
     """lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(src + ins, 3u))""",
     '(uint32_t)ins'),
    ("""        big[lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u),
                         hb)] = (uint32_t)ins;""",
     4, 1, 'big', 'R19_big_w',
     """lzmesh_u2_h2(lzmesh_u2_load_n(src + ins, 5u), hb)""",
     '(uint32_t)ins'),
    ("""        big[lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u),
                         hb)] = (uint32_t)ins;""",
     4, 2, 'big', 'R19_big_w',
     """lzmesh_u2_h1(lzmesh_u2_load_n(src + ins, 7u), hb)""",
     '(uint32_t)ins'),
]

with open(SRC) as f:
    text = f.read()
lines = text.split('\n')

# inject hooks after last #include block (line 16 is last include; use anchor)
anchor = '#include <arm_neon.h>'
assert anchor in text, 'anchor missing'
text = text.replace(anchor, anchor + '\n' + HOOK, 1)

# re-split after injection for line-anchored patches: do anchored patches on
# the ORIGINAL numbering by patching `lines` first, then inject.
lines = text.split('\n')
# find injection shift
inj_at = next(i for i, l in enumerate(lines) if 'R19-MEMO span-shadow' in l)
# original line N is now at index (N-1)+shift where shift = injected line count
nl_inj = HOOK.count('\n') + 1

pat = re.compile(
    r'^(\s*)(big|small)\[(.+)\] = (\(uint32_t\)[A-Za-z0-9_]+|0u);$')


def wtname(tbl):
    return 'R19_big_w' if tbl == 'big' else 'R19_small_w'


def mk_store(ind, tbl, slot, val, w, leg):
    wt = wtname(tbl)
    return (f'{ind}{{ {tbl}[{slot}] = {val}; R19_cnt[{w}][{leg}]++; '
            f'{wt}[{slot}] = {w}u; R19_TCHK({w}, {leg}, ({slot}), ({val})); }}')


def mk_span_count(ind, tbl, slot, val, leg):
    wt = wtname(tbl)
    cov = ('R19_cov[i]++; if (i + 1 > R19_covmax) R19_covmax = i + 1; '
           if leg == 0 else '')
    return (f'{ind}{{ uint32_t _sv = (uint32_t){val}; uint32_t _sc = '
            f'{tbl}[{slot}]; unsigned char _lw = {wt}[{slot}]; '
            f'R19_span_tot[{leg}]++; R19_span_lw[_lw][{leg}]++; '
            f'if (i == span_lo) {{ R19_span_lo_tot[{leg}]++; }} '
            f'{cov}'
            f'if (_sc == _sv) {{ R19_span_same[{leg}]++; '
            f'R19_span_same_lw[_lw][{leg}]++; R19_setx[{leg}] ^= (unsigned)i; '
            f'R19_sets[{leg}] += (unsigned long long)i; '
            f'if (R19_samecnt[{leg}] < 250000) R19_samebuf[{leg}][R19_samecnt[{leg}]++] = i; '
            f'if (i == span_lo) R19_span_same_lo[{leg}]++; }} '
            f'{tbl}[{slot}] = _sv; R19_cnt[2][{leg}]++; '
            f'{wt}[{slot}] = 2u; R19_TCHK(2, {leg}, ({slot}), _sv); '
            f'if ((long)i == R19_target) fprintf(stderr, '
            f'"R19TS leg={leg} slot=%u sc=%u lw=%u\\n", '
            f'(unsigned)({slot}), _sc, _lw); '
            f'if (R19_target < 0 && _lw == 2 && (_sc == _sv)) fprintf(stderr, '
            f'"R19SV leg={leg} i=%u slot=%u lo=%d\\n", '
            f'(unsigned)i, (unsigned)({slot}), (i == span_lo)); }}')


def mk_span_elide(ind, tbl, slot, val, leg):
    wt = wtname(tbl)
    return (f'{ind}{{ uint32_t _sv = (uint32_t){val}; uint32_t _sc = '
            f'{tbl}[{slot}]; unsigned char _lw = {wt}[{slot}]; '
            f'R19_span_tot[{leg}]++; R19_span_lw[_lw][{leg}]++; '
            f'if (i == span_lo) {{ R19_span_lo_tot[{leg}]++; }} '
            f'if (_sc == _sv) {{ R19_span_same[{leg}]++; '
            f'R19_span_same_lw[_lw][{leg}]++; '
            f'if (i == span_lo) R19_span_same_lo[{leg}]++; }} else {{ '
            f'{tbl}[{slot}] = _sv; R19_cnt[2][{leg}]++; '
            f'{wt}[{slot}] = 2u; }} }}')


def mk_span_loonly(ind, tbl, slot, val, leg):
    # R19 lo-only fusion: check+maybe-skip ONLY at i==span_lo (99% hit);
    # unconditional stores elsewhere. ship-candidate shape.
    wt = wtname(tbl)
    return (f'{ind}{{ uint32_t _sv = (uint32_t){val}; '
            f'if (i == span_lo) {{ uint32_t _sc = {tbl}[{slot}]; '
            f'unsigned char _lw = {wt}[{slot}]; '
            f'R19_span_tot[{leg}]++; R19_span_lw[_lw][{leg}]++; '
            f'R19_span_lo_tot[{leg}]++; '
            f'if (_sc == _sv) {{ R19_span_same[{leg}]++; '
            f'R19_span_same_lw[_lw][{leg}]++; '
            f'R19_span_same_lo[{leg}]++; }} else {{ '
            f'{tbl}[{slot}] = _sv; R19_cnt[2][{leg}]++; '
            f'{wt}[{slot}] = 2u; }} }} else {{ '
            f'{tbl}[{slot}] = _sv; R19_cnt[2][{leg}]++; '
            f'{wt}[{slot}] = 2u; R19_span_tot[{leg}]++; }} }}')


def mk_g6fast(ind, tbl, slot, val, w, leg):
    wt = wtname(tbl)
    return (f'{ind}{{ uint32_t _gs = (uint32_t)({slot}); '
            f'{tbl}[_gs] = {val}; R19_cnt[{w}][{leg}]++; '
            f'{wt}[_gs] = {w}u; R19_TCHK({w}, {leg}, _gs, ({val})); }}')


n_patch = 0
for (ln, w, leg, kind) in SITES:
    idx = (ln - 1) + nl_inj
    m = pat.match(lines[idx])
    assert m, f'site @{ln} no match: {lines[idx]!r}'
    ind, tbl, slot, val = m.group(1), m.group(2), m.group(3), m.group(4)
    if kind == 'span':
        if ELIDE == 2:
            lines[idx] = mk_span_loonly(ind, tbl, slot, val, leg)
        elif ELIDE == 1:
            lines[idx] = mk_span_elide(ind, tbl, slot, val, leg)
        else:
            lines[idx] = mk_span_count(ind, tbl, slot, val, leg)
    elif kind == 'g6fast':
        lines[idx] = mk_g6fast(ind, tbl, slot, val, w, leg)
    elif kind == 'storeD':
        # branchless h1 leg: writes s1 slot iff h1 on, else re-stores h2 slot
        lines[idx] = (f'{ind}{{ {tbl}[{slot}] = {val}; '
                      f'R19_cnt[{w}][md->h1 ? 2 : 1]++; '
                      f'{wtname(tbl)}[{slot}] = {w}u; '
                      f'R19_TCHK({w}, md->h1 ? 2 : 1, ({slot}), ({val})); }}')
    else:
        lines[idx] = mk_store(ind, tbl, slot, val, w, leg)
    n_patch += 1

text = '\n'.join(lines)

# multi-line g6 tails (appear 2x each: g6_store + g6_store_big share h2/h1 text)
for (old, w, leg, tbl, wt, slot, val) in G6TAILS:
    new = (f'        {{ uint32_t _gs = (uint32_t)({slot}); {tbl}[_gs] = {val}; '
           f'R19_cnt[{w}][{leg}]++; {wt}[_gs] = {w}u; }}')
    c = text.count(old)
    assert c >= 1, f'g6tail missing: {old[:60]!r}'
    text = text.replace(old, new)
    n_patch += c

print(f'patched {n_patch} sites (elide={ELIDE})')
with open(DST, 'w') as f:
    f.write(text)
