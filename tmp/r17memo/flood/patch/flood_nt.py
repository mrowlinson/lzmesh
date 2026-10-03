#!/usr/bin/env python3
# flood_nt.py — nontemporal big[] flood stores (R17 tL9-1 Q2 candidate).
# usage: cp enc_tip.c OUT; ./flood_nt.py OUT; build; bytes-compare vs tip.
# exactness: same addresses+values single-threaded; ordering unobservable (no
# query observes mid-flood tables per C1 comment (c)).
import sys, re
path = sys.argv[1]
src = open(path).read()
g0 = src.index('static size_t lzmesh_i5_flood(')
g1 = src.index('/* I5 walk-skip backfill (L9)')
sl = src[g0:g1]
sl2, n = re.subn(r'big\[s\] = \(uint32_t\)i;',
                 r'__builtin_nontemporal_store((uint32_t)i, &big[s]);', sl)
print('nt stores: %d' % n)
assert n >= 4, n
src = src[:g0] + sl2 + src[g1:]
open(path, 'w').write(src)
print('flood nt patched OK')
