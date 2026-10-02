#!/usr/bin/env python3
# mkcensus.py — COPY rig: instrumented enc.c clone for L1 census (bed-only).
# NEVER touches port/. Output: enc_census.c + census_counters.h + census_main.c
import re, sys, pathlib

SRC = pathlib.Path(sys.argv[1])          # port/src/lzmesh_enc.c
OUT = pathlib.Path(sys.argv[2])          # out dir
txt = SRC.read_text()
lines = txt.split('\n')

def rng(lo, hi):
    return range(lo - 1, hi)              # 1-based inclusive -> 0-based

L1MX = (19496, 19570)                    # lzmesh_r6_l1_mx_r0
S2MX = (11538, 11665)                    # lzmesh_s2_mx_best (approx end)
NOWIN = (19574, 19586)                   # lzmesh_h1_l1_nowin
CUP = (12192, 12263)                     # lzmesh_h1_catchup
BEST = (12002, 12076)                    # lzmesh_u37_best
R8P = (11407, 11424)                     # r8_rep_probe
REPB = (11360, 11403)                    # rep_best
PARSE = (13509, 14359)                   # u37_parse

ins = {}                                 # idx -> [code lines to insert BEFORE]
app = {}                                 # idx -> [code lines to insert AFTER]

def pre(needle, code, lo=0, hi=10**9, count=None):
    global ins
    hits = [i for i in range(lo - 1 if lo else 0, min(hi, len(lines)))
            if needle in lines[i]]
    if count is not None:
        assert len(hits) == count, (needle, len(hits))
    for i in hits:
        ins.setdefault(i, []).append(code)
    return len(hits)

def post(needle, code, lo=0, hi=10**9, count=None):
    global app
    hits = [i for i in range(lo - 1 if lo else 0, min(hi, len(lines)))
            if needle in lines[i]]
    if count is not None:
        assert len(hits) == count, (needle, len(hits))
    for i in hits:
        app.setdefault(i, []).append(code)
    return len(hits)

def rep(needle, new, lo=0, hi=10**9, count=None):
    global lines
    hits = [i for i in range(lo - 1 if lo else 0, min(hi, len(lines)))
            if needle in lines[i]]
    if count is not None:
        assert len(hits) == count, (needle, len(hits))
    for i in hits:
        lines[i] = lines[i].replace(needle, new)
    return len(hits)

# --- dispatch ---
pre('unsigned nrep = (level == 1) ? 1u : 3u;', '    C_BEST++;', *BEST, count=1)
pre('*bdist = r;', '    C_REPHIT++;', *R8P, count=1)
pre('*bdist = r;', '        C_REPHIT_S++;', *REPB, count=1)
# --- mx twins ---
pre('uint32_t k5_flen = 0u, k5_fdist = 0u;', '    C_MXQ++;', *L1MX, count=1)
pre('uint32_t k5_flen = 0u, k5_fdist = 0u;', '    C_MXQ_S2++;', *S2MX, count=1)
post('q = prev[qq];', '        C_LINK++;', *L1MX, count=1)
post('q = prev[qq];', '        C_LINK_S2++;', *S2MX, count=1)
rep('return 0; /* D3 shadow: non-verifying blocks older */',
    '{ C_D3++; return 0; }', *L1MX, count=1)
rep('return 0; /* D3 shadow: non-verifying blocks older */',
    '{ C_D3_S2++; return 0; }', *S2MX, count=1)
post('k5_have = 1;', '                    C_K5SET++;', *L1MX, count=1)
post('k5_have = 1;', '                    C_K5SET_S2++;', *S2MX, count=1)
pre('*bdist = dist;', '        C_MXHIT++;', *L1MX, count=1)
pre('*bdist = dist;', '        C_MXHIT_S2++;', *S2MX, count=1)
_exth = [i for i in range(L1MX[0] - 1, L1MX[1])
          if 'LZMESH_S2_MXHEAD);' in lines[i]]
assert len(_exth) == 2, _exth
app.setdefault(_exth[0], []).append('        C_EXT++; C_EXTB += ln;')
app.setdefault(_exth[1], []).append(
    '        C_EXT++; C_EXTB += ln;'
    ' if (ln <= 8u) C_E8++; else if (ln <= 14u) C_E14++;'
    ' else if (ln <= 22u) C_E22++; else C_EGT++;')
post('LZMESH_S2_MXHEAD);', '        C_EXT_S2++;', *S2MX, count=3)
post('ln = lzmesh_u37_extend(src, size, pos, qq, need);', '    C_REPEXT++;', *R8P, count=1)
post('ln = lzmesh_u37_extend(src, size, pos, qq, need);', '        C_REPEXT_S++;', *REPB, count=1)
# K5 defer/take legs
post('return 0; /* K5: defer to rep@P+1 */', '        C_K5DEF++;', *L1MX, count=1)
# --- stores ---
post('h1_l1_nowin(head, prev, src, size, span_lo, end, hb);',
     '        C_CUPFAST++;', *CUP, count=1)
pre('size_t v = ins, i, nextv;', '    C_CUP++;', *CUP, count=1)
rep('lzmesh_s2_mx_link_ng(head, prev, src, size, i, hb);',
    '{ lzmesh_s2_mx_link_ng(head, prev, src, size, i, hb); C_SPAN_NG++; }',
    *NOWIN, count=1)
# stock arm inside nowin: the mx_link line (not _ng)
n_stock = 0
for i in range(NOWIN[0] - 1, NOWIN[1]):
    if 'lzmesh_s2_mx_link(head, prev, src, size, i, hb);' in lines[i]:
        lines[i] = lines[i].replace(
            'lzmesh_s2_mx_link(head, prev, src, size, i, hb);',
            '{ lzmesh_s2_mx_link(head, prev, src, size, i, hb);'
            ' C_SPAN_STOCK++; }')
        n_stock += 1
assert n_stock == 1, n_stock
# catchup stock span + gap loops (expect 0 at L1-nowin)
_hits = [i for i in range(CUP[0] - 1, CUP[1])
        if 'lzmesh_s2_mx_link(head, prev, src, size, i, hb);' in lines[i]]
assert len(_hits) == 2, _hits
app.setdefault(_hits[0], []).append('                C_SPAN_CUP++;')
app.setdefault(_hits[1], []).append('                C_GAP_CUP++;')
post('lzmesh_u37_g6_store(big, small, src, size, i, hb);',
     '                C_G6_CUP++;', *CUP, count=1)
# --- parse loop ---
pre('F1: global run (tiling)', '            C_TAKE++;', *PARSE, count=1)
pre('if (chave && !cis_rep && (level == 5 || level == 1', '        C_J4EVAL++;', *PARSE, count=1)
post('j4_hit = 1;', '                C_J4HIT++;', *PARSE, count=1)
rep('nh++;', '{ nh++; C_CUTSCAN++; }', *PARSE, count=1)
post('size_t step = (size_t)1u + (litrun >> 8);',
     '            C_SKIP++; C_SKIPB += step;', *PARSE, count=1)
# --- v2: extend buckets need ln (done above); backext/k5take/stale/parse ---
post('uint32_t lzmesh_u3_backext(const uint8_t *s, size_t pos, uint32_t dist) {',
     '    C_BACKEXT++;', 632, 632, count=1)
pre('*blen = k5_flen;', '        C_K5TAKE++;', *L1MX, count=1)
rep('break;', '{ C_STALE++; break; }', *L1MX, count=1)
pre('ntok = lzmesh_u37_parse(src, size, head, prev, big, small, hb, toks,',
    '    C_PARSE1++;', 18431, 18431, count=1)
pre('nn = lzmesh_u37_parse(src, size, head, prev, big,',
    '                    C_PARSE2++;', 18613, 18613, count=1)
pre('int32_t *head = NULL, *prev = NULL;', '    C_BUILD++;',
    18375, 18375, count=1)

hdr = '#include "lzmesh.h"'
hi = next(i for i, ln in enumerate(lines) if ln == hdr)
lines.insert(hi + 1, '#include "census_counters.h"')
# header insert shifts every later line by +1 (all anchors are below).
ins = {i + 1: v for i, v in ins.items()}
app = {i + 1: v for i, v in app.items()}
out = []
for i, ln in enumerate(lines):
    out.extend(ins.get(i, []))
    out.append(ln)
    out.extend(app.get(i, []))
NAMES = ['BEST', 'REPHIT', 'REPHIT_S', 'REPEXT', 'REPEXT_S', 'MXQ',
         'MXQ_S2', 'LINK', 'LINK_S2', 'D3', 'D3_S2', 'K5SET', 'K5SET_S2',
         'K5DEF', 'MXHIT', 'MXHIT_S2', 'EXT', 'EXT_S2', 'EXTB', 'CUP',
         'CUPFAST', 'SPAN_NG', 'SPAN_STOCK', 'SPAN_CUP', 'GAP_CUP', 'G6_CUP', 'TAKE',
         'J4EVAL', 'J4HIT', 'CUTSCAN', 'SKIP', 'SKIPB', 'E8', 'E14', 'E22',
         'EGT', 'BACKEXT', 'K5TAKE', 'STALE', 'PARSE1', 'PARSE2', 'BUILD']
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'enc_census.c').write_text('\n'.join(out) + '\n')
decls = ''.join('extern unsigned long long C_%s;\n' % n for n in NAMES)
defs = ''.join('unsigned long long C_%s;\n' % n for n in NAMES)
prints = ''.join('    printf("%s %%llu\\n", C_%s);\n' % (n.lower(), n)
                 for n in NAMES)
(OUT / 'census_counters.h').write_text(
    '#pragma once\n#include <stdio.h>\n' + decls
    + 'static void census_dump(void) {\n' + prints + '}\n')
(OUT / 'census_main.c').write_text('''#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include "lzmesh.h"
#include "census_counters.h"
''' + defs + '''
int main(int argc, char **argv) {
    const char *path = argv[1];
    int level = (int)strtol(argv[2], 0, 0);
    FILE *f = fopen(path, "rb");
    uint8_t *src, *dst;
    size_t n = 0, cap = 1 << 20, r, w, sc;
    void *scr;
    if (!f) { fprintf(stderr, "open fail\\n"); return 1; }
    src = malloc(cap); dst = malloc(cap + 65536);
    if (!src || !dst) return 1;
    while ((r = fread(src + n, 1, cap - n, f)) > 0) n += r;
    fclose(f);
    sc = lzmesh_encode_scratch_size(level);
    scr = malloc(sc ? sc : 1);
    w = lzmesh_encode(dst, n + 65536, src, n, scr, level);
    printf("outlen %zu\\n", w);
    census_dump();
    f = fopen(argv[3], "wb");
    if (f) { fwrite(dst, 1, w, f); fclose(f); }
    return 0;
}
''')
print('wrote', OUT)
