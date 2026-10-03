#!/usr/bin/env python3
# flood_overlap.py — flood vs skipback range-overlap census (R17 tL9-1 Q3).
# usage: cp enc_tip.c OUT; ./flood_overlap.py OUT; build; run; read R17OV stderr.
import sys
path = sys.argv[1]
src = open(path).read()
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
''')
defn = 'static size_t lzmesh_i5_flood(uint32_t *big, uint32_t *small,'
assert src.count(defn) == 1
src = src.replace(defn, 'static size_t lzmesh_i5_flood_inner(uint32_t *big, uint32_t *small,')
call = 'i5_fup = lzmesh_i5_flood(big, small, src, size,'
assert src.count(call) == 1
src = src.replace(call, 'i5_fup = lzmesh_i5_flood_wrap(big, small, src, size,')
sb = 'static void lzmesh_i5_skipback(uint32_t *big,'
assert src.count(sb) == 1
src = src.replace(sb, 'static void lzmesh_i5_skipback_inner(uint32_t *big,')
sbcall = 'lzmesh_i5_skipback(big, src, size, pos + 1u,'
assert src.count(sbcall) == 1
src = src.replace(sbcall, 'lzmesh_i5_skipback_wrap(big, src, size, pos + 1u,')
inner = 'static size_t lzmesh_i5_flood_inner('
wrappers = '''static size_t lzmesh_i5_flood_inner(uint32_t *big, uint32_t *small,
                              const uint8_t *src, size_t size,
                              size_t fup, size_t ins, unsigned hb,
                              const lzmesh_i5_mode *md,
                              const unsigned char *i5m,
                              const unsigned char *i5ts);
static void lzmesh_i5_skipback_inner(uint32_t *big,
                               const uint8_t *src, size_t size,
                               size_t lo, size_t hi, unsigned hb,
                               const lzmesh_i5_mode *md);
static size_t lzmesh_i5_flood_wrap(uint32_t *big, uint32_t *small,
                              const uint8_t *src, size_t size,
                              size_t fup, size_t ins, unsigned hb,
                              const lzmesh_i5_mode *md,
                              const unsigned char *i5m,
                              const unsigned char *i5ts) {
    fprintf(stderr, "R17OV F fup=%zu ins=%zu\\n", fup, ins);
    return lzmesh_i5_flood_inner(big, small, src, size, fup, ins, hb, md, i5m, i5ts);
}
static void lzmesh_i5_skipback_wrap(uint32_t *big,
                               const uint8_t *src, size_t size,
                               size_t lo, size_t hi, unsigned hb,
                               const lzmesh_i5_mode *md) {
    fprintf(stderr, "R17OV S lo=%zu hi=%zu\\n", lo, hi);
    lzmesh_i5_skipback_inner(big, src, size, lo, hi, hb, md);
}

'''
src = src.replace(inner, wrappers + inner)
open(path, 'w').write(src)
print("overlap census patched OK")
