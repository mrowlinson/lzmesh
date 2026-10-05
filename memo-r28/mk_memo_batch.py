#!/usr/bin/env python3
# mk_memo_batch.py: H1-only / N1-only / H1N1 / F1 / F2 vehicles at R28 base.
# H-parts: banked anchors from mk_h1n1_banked.py (93a567ba3, own code).
# F-parts: 3 fast-inline SFX sites in lzmesh_dec.c (memo audited).
import re, sys
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from mk_h1n1_banked import ANCHOR_H1, PATCH_H1, ANCHOR_N1A, PATCH_N1A, ANCHOR_N1B, PATCH_N1B

WT = '/Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-memo'
ENC = open(WT + '/port/src/lzmesh_enc.c').read()
DEC = open(WT + '/port/src/lzmesh_dec.c').read()

def w(name, content):
    open(WT + '/memo-r28/' + name, 'w').write(content)
    print('WROTE', name)

# H1-only / N1-only / H1N1
assert ENC.count(ANCHOR_H1) == 1 and ENC.count(ANCHOR_N1A) == 1 and ENC.count(ANCHOR_N1B) == 1
w('enc-h1.c', ENC.replace(ANCHOR_H1, PATCH_H1))
w('enc-n1.c', ENC.replace(ANCHOR_N1A, PATCH_N1A).replace(ANCHOR_N1B, PATCH_N1B))
h1n1 = ENC.replace(ANCHOR_H1, PATCH_H1).replace(ANCHOR_N1A, PATCH_N1A).replace(ANCHOR_N1B, PATCH_N1B)
w('enc-h1n1.c', h1n1)
banked = open(WT + '/memo-r28/enc-h1n1-banked.c').read()
print('H1N1-vs-banked:', 'IDENT' if h1n1 == banked else 'DIFF!!')

# F1: fuse suffix+dist at all 3 fast sites (u32 types load-bearing).
SUF = 'suffix = (uint32_t)(w64 >> ssh) &'
TAIL = re.compile(r'\n\s+\(\(\(uint32_t\)1 << sb\) - \(uint32_t\)1\);')
SDECL = 'uint32_t suffix = (uint32_t)0;'
DCALL = 'd = lz_u3_dist(sb, slow3, suffix);'
assert DEC.count(SUF) == 3 and DEC.count(SDECL) == 3 and DEC.count(DCALL) == 3, (
    DEC.count(SUF), DEC.count(SDECL), DEC.count(DCALL))
f1 = DEC.replace(SDECL, SDECL + '\n            uint32_t t_f1 = (uint32_t)0;\n            int d_ready = 0;')
# match full 2-line suffix block with indent capture
pat = re.compile(r'(?m)^([ \t]*)suffix = \(uint32_t\)\(w64 >> ssh\) &\n\s+\(\(\(uint32_t\)1 << sb\) - \(uint32_t\)1\);')
f1, n = pat.subn(lambda m: (m.group(1) + 't_f1 = (uint32_t)8 << sb;\n'
    + m.group(1) + 'd = t_f1 + slow3 +\n'
    + m.group(1) + '    (uint32_t)(((w64 >> ssh) << 3) & (uint64_t)(t_f1 - (uint32_t)8)) -\n'
    + m.group(1) + '    (uint32_t)7;\n'
    + m.group(1) + 'd_ready = 1;'), f1)
assert n == 3, n
f1 = f1.replace(DCALL, 'if (!d_ready) ' + DCALL)
assert f1.count('d_ready = 1;') == 3 and f1.count('if (!d_ready)') == 3
w('dec-f1.c', f1)

# F2: double-shift extract, drop-in at all 3 sites.
f2, n = pat.subn(lambda m: (m.group(1) + 'suffix = (uint32_t)((w64 >> ssh) << (32u - sb)) >> (32u - sb);'), DEC)
assert n == 3, n
w('dec-f2.c', f2)
print('F1/F2 vehicles OK (3 sites each)')
