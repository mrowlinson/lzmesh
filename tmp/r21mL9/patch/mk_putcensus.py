#!/usr/bin/env python3
"""R21-mL9 put census: n==0 fires at acc_put_huff sites? (MICRO-2 precondition).
Usage: mk_putcensus.py <src-enc.c> <dst-enc.c>"""
import sys

SRC, DST = sys.argv[1], sys.argv[2]
t = open(SRC).read()
HDR = ('#include <stdio.h>\n'
       'static unsigned long long LC_H_puts, LC_H_n0, LC_H_meta, LC_H_stream;\n'
       '__attribute__((destructor)) static void hc_dump(void) {\n'
       '    fprintf(stderr, "LC_H_puts %llu\\n", LC_H_puts);\n'
       '    fprintf(stderr, "LC_H_n0 %llu\\n", LC_H_n0);\n'
       '    fprintf(stderr, "LC_H_meta %llu\\n", LC_H_meta);\n'
       '    fprintf(stderr, "LC_H_stream %llu\\n", LC_H_stream);\n'
       '}\n')
a = ('    uint64_t v;\n    if (n == 0u)\n        return;\n    v = (uint64_t)(val & ((1u << n) - 1u));')
assert t.count(a) == 1, t.count(a)
t = t.replace(a, ('    uint64_t v;\n    LC_H_puts++; if (n == 0u) { LC_H_n0++; return; }\n'
                  '    v = (uint64_t)(val & ((1u << n) - 1u));'))
s = 'lzmesh_u35_acc_put_huff(&uacc[i & 7u], &pos[i & 7u],\n                                    h[s].codes[sp[i]],\n                                    h[s].lens[sp[i]]);'
assert t.count(s) == 1, t.count(s)
t = t.replace(s, 'LC_H_stream++; ' + s)
open(DST, 'w').write(HDR + t)
print('putcensus patched OK ->', DST)
