#!/usr/bin/env python3
# flood_bisect.py — per-flood-call skip bed (R17 tL9-1 FORMAL).
# usage: cp enc_tip.c OUT; ./flood_bisect.py OUT; build loop; SKIP_FLOOD_CALL=k ./loop -n1 -l9 input.
# logs FLOODCALL idx fup ins per call (stderr); call k skipped (returns ins, zero writes).
import sys
path = sys.argv[1]
src = open(path).read()
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
#include <stdlib.h>
static long FLB_N = 0;
static long FLB_SKIP = -1;
static int FLB_INIT = 0;
''')
defn = 'static size_t lzmesh_i5_flood(uint32_t *big, uint32_t *small,'
assert src.count(defn) == 1, ("FLOODDEF", src.count(defn))
src = src.replace(defn, 'static size_t lzmesh_i5_flood_inner(uint32_t *big, uint32_t *small,')
call = 'i5_fup = lzmesh_i5_flood(big, small, src, size,'
assert src.count(call) == 1, ("FLOODCALL", src.count(call))
src = src.replace(call, 'i5_fup = lzmesh_i5_flood_wrap(big, small, src, size,')
inner = 'static size_t lzmesh_i5_flood_inner('
assert src.count(inner) == 1
wrapper = '''static size_t lzmesh_i5_flood_inner(uint32_t *big, uint32_t *small,
                              const uint8_t *src, size_t size,
                              size_t fup, size_t ins, unsigned hb,
                              const lzmesh_i5_mode *md,
                              const unsigned char *i5m,
                              const unsigned char *i5ts);
static size_t lzmesh_i5_flood_wrap(uint32_t *big, uint32_t *small,
                              const uint8_t *src, size_t size,
                              size_t fup, size_t ins, unsigned hb,
                              const lzmesh_i5_mode *md,
                              const unsigned char *i5m,
                              const unsigned char *i5ts) {
    if (!FLB_INIT) { const char *e = getenv("SKIP_FLOOD_CALL"); FLB_SKIP = e ? atol(e) : -1; FLB_INIT = 1; }
    long my = FLB_N++;
    fprintf(stderr, "FLOODCALL idx=%ld fup=%zu ins=%zu\\n", my, fup, ins);
    if (my == FLB_SKIP || FLB_SKIP < -1) return ins;
    { const char *f = getenv("SKIP_FLOOD_FROM"), *t = getenv("SKIP_FLOOD_TO");
      if (f && t && my >= atol(f) && my < atol(t)) return ins; }
    return lzmesh_i5_flood_inner(big, small, src, size, fup, ins, hb, md, i5m, i5ts);
}

'''
src = src.replace(inner, wrapper + inner)
open(path, 'w').write(src)
print("flood bisect patched OK")
