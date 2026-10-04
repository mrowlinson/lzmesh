#!/usr/bin/env python3
"""R21-mL9 MICRO-1: delete provably-dead post-extend floor checks.
Proof: u37_extend (scalar+NEON) returns len>=need always (len inits to
need, only grows). Every patched check tests ln<K with K<=need.
/// Usage: mk_micro1.py <src-enc.c> <dst-enc.c>"""
import re
import sys

SRC, DST = sys.argv[1], sys.argv[2]
t = open(SRC).read()

# V1a r8: floor dead (callers pass need 2/4, MINREP=2)
a = ('    ln = lzmesh_u37_extend(src, size, pos, qq, need);\n'
     '    if (ln < LZMESH_U37_MINREP)\n'
     '        return 0;')
assert t.count(a) == 1, t.count(a)
t = t.replace(a, '    ln = lzmesh_u37_extend(src, size, pos, qq, need); /* R21-M1 */')

# V1b rep_best loop: floor dead (need 2/4)
b = ('        ln = lzmesh_u37_extend(src, size, pos, qq, need);\n'
     '        if (ln < LZMESH_U37_MINREP)\n'
     '            continue;')
assert t.count(b) == 1, t.count(b)
t = t.replace(b, '        ln = lzmesh_u37_extend(src, size, pos, qq, need); /* R21-M1 */')

# V2 slot sites: ln<K dead (K==need at all 10 sites)
pat = re.compile(r'^(\s*)if \(ln < ([357])u\n\s*\|\| (dist >= lzmesh_p3_filt_maxd\[ln < 6u \? ln : 6u\])\)',
                 re.M)
ms = pat.findall(t)
assert len(ms) == 10, len(ms)
t = pat.sub(r'\1if (\3) /* R21-M1: ln<\2 dead */', t)

# V3 MX L1 chain: ln<6 dead (need MXHEAD=6)
c = ('        ln = lzmesh_u37_extend(src, size, pos, qq, LZMESH_S2_MXHEAD);\n'
     '        if (ln < 6u)\n'
     '            continue;')
assert t.count(c) == 1, t.count(c)
t = t.replace(c, '        ln = lzmesh_u37_extend(src, size, pos, qq, LZMESH_S2_MXHEAD); /* R21-M1 */')

open(DST, 'w').write(t)
print('micro1 patched OK ->', DST)
