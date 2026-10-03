#!/usr/bin/env python3
# flood_leg.py — flood leg on/off bed (R17 tL9-1 FORMAL Q2).
# usage: cp enc_tip.c OUT; ./flood_leg.py OUT; build; FLL_OFF=0(all)|1(noh1)|2(noh2)|3(h3only: h1+h2 off).
# gates flood-leg stores only (i5_flood region); trace+clean arms.
import sys, re
path = sys.argv[1]
src = open(path).read()
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
#include <stdlib.h>
static int FLL_INIT = 0;
static int FLL_H1 = 1, FLL_H2 = 1, FLL_H3 = 1;
static void fll_init(void) {
    if (FLL_INIT) return; FLL_INIT = 1;
    const char *e = getenv("FLL_OFF");
    int o = e ? atoi(e) : 0;
    if (o == 1) FLL_H1 = 0;
    else if (o == 2) FLL_H2 = 0;
    else if (o == 3) { FLL_H1 = 0; FLL_H2 = 0; }
}
''')
g0 = src.index('static size_t lzmesh_i5_flood(')
g1 = src.index('/* I5 walk-skip backfill (L9)')
sl = src[g0:g1]
sl = sl.replace('''    size_t i;
    /* R6-T9: trace-split''', '''    size_t i;
    fll_init();
    /* R6-T9: trace-split''', 1)
# h3 stores: preceded by u2_h3 within 3 lines
sl2 = re.sub(r'(lzmesh_u2_h3\([^;]*;\s*\n(\s*[^\n]*\n){0,2}?)(\s*)small\[s\] = \(uint32_t\)i;',
             r'\1\3if (FLL_H3) small[s] = (uint32_t)i;', sl)
n3 = len(re.findall(r'if \(FLL_H3\)', sl2))
# h2 stores: big[s]=i preceded by u2_h2
sl3 = re.sub(r'(lzmesh_u2_h2\([^;]*;\s*\n(\s*[^\n]*\n){0,2}?)(\s*)big\[s\] = \(uint32_t\)i;',
             r'\1\3if (FLL_H2) big[s] = (uint32_t)i;', sl2)
n2 = len(re.findall(r'if \(FLL_H2\)', sl3))
# h1 stores: big[s]/big[s1] preceded by u2_h1 (preserve subscript)
sl4 = re.sub(r'(lzmesh_u2_h1\([^;]*;\s*\n(\s*[^\n]*\n){0,2}?)(\s*)big\[(s1?)\] = \(uint32_t\)i;',
             r'\1\3if (FLL_H1) big[\4] = (uint32_t)i;', sl3)
n1 = len(re.findall(r'if \(FLL_H1\)', sl4))
print('leg gates: h3=%d h2=%d h1=%d' % (n3, n2, n1))
assert n3 >= 4 and n2 >= 3 and n1 >= 1, (n3, n2, n1)
src = src[:g0] + sl4 + src[g1:]
open(path, 'w').write(src)
print('flood leg patched OK')
