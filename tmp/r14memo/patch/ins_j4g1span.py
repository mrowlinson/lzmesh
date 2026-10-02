#!/usr/bin/env python3
# ins_j4g1span.py — J4/g1/span instrumented census. usage: cp enc.c OUT; ./this OUT
import sys
src = open(sys.argv[1]).read()
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long j4eval,m1short,wpins_eval,wpins_true,distpass,litok,backext,fire;
  long g1n[7], g1site1, g1site2, sh1, sh1t, shR, shRt; } R14_C;
static int r14_g1site = 0, r14_shsite = 0;
__attribute__((destructor)) static void r14_dump(void) {
  fprintf(stderr, "R14C j4eval=%ld m1short=%ld wpins_eval=%ld wpins_true=%ld litok=%ld distpass=%ld backext=%ld fire=%ld\\n",
    R14_C.j4eval,R14_C.m1short,R14_C.wpins_eval,R14_C.wpins_true,R14_C.litok,R14_C.distpass,R14_C.backext,R14_C.fire);
  fprintf(stderr, "R14C g1n16=%ld g1n64=%ld g1n256=%ld g1n1k=%ld g1n4k=%ld g1n64k=%ld g1big=%ld site1=%ld site2=%ld\\n",
    R14_C.g1n[0],R14_C.g1n[1],R14_C.g1n[2],R14_C.g1n[3],R14_C.g1n[4],R14_C.g1n[5],R14_C.g1n[6],R14_C.g1site1,R14_C.g1site2);
  fprintf(stderr, "R14C sh1=%ld sh1t=%ld shR=%ld shRt=%ld\\n", R14_C.sh1,R14_C.sh1t,R14_C.shR,R14_C.shRt);
}''')
j4old = """        if (chave && !cis_rep && (level == 5 || level == 1
                || (level == 9 && r6_wj4))
            && litrun >= 1u
            && (!lzmesh_m1_long_take(level, clen)
                || (level == 1 && lzmesh_wpins_l1j4long_on()))
            && (size_t)cdist + 8u <= pos) {"""
assert src.count(j4old) == 1
src = src.replace(j4old, """        { int _lv=(level==5||level==1||(level==9&&r6_wj4));
          if (chave && !cis_rep && _lv) { R14_C.j4eval++;
            int _m1=lzmesh_m1_long_take(level,clen);
            if (!_m1) R14_C.m1short++;
            else { R14_C.wpins_eval++; if (level==1 && lzmesh_wpins_l1j4long_on()) R14_C.wpins_true++; }
            if (litrun>=1u) R14_C.litok++;
            if ((size_t)cdist+8u<=pos) R14_C.distpass++; } }
""" + j4old[:-2] + "{\n            R14_C.backext++;")
fold = "                j4_hit = 1; /* extended: skip lazy, take now */"
assert src.count(fold) == 1
src = src.replace(fold, fold + " R14_C.fire++;")
gold = """    if (s == NULL || h == NULL || n == 0u || n > 65535u)
        return 0;"""
assert src.count(gold) == 1
src = src.replace(gold, gold + """
    { int _b = n<=16?0:n<=64?1:n<=256?2:n<=1024?3:n<=4096?4:n<=65535?5:6; R14_C.g1n[_b]++;
      if (r14_g1site==1) R14_C.g1site1++; else R14_C.g1site2++; }""")
s1 = "        if (!lzmesh_g1_build(sp, n, &h[s]))"
assert src.count(s1) == 2
src = src.replace(s1, "        r14_g1site=(__LINE__<17000?1:2);\n" + s1)
shold = """    lo = last_rep ? last_m : last_m + 1u;
    return qq >= lo && qq < last_end;"""
assert src.count(shold) == 1
src = src.replace(shold, """    if (r14_shsite==1) R14_C.sh1++; else R14_C.shR++;
    lo = last_rep ? last_m : last_m + 1u;
    { int _r = (level!=1||pos!=last_end)?0:(qq >= lo && qq < last_end);
      if (r14_shsite==1) { if (_r) R14_C.sh1t++; } else { if (_r) R14_C.shRt++; }
      return _r; }""")
a1old = """            if (p11_hide
                && lzmesh_i3_l1_span_hide(level, pos, qq, last_m,
                                          last_end, last_rep)) {"""
assert src.count(a1old) == 1
src = src.replace(a1old, a1old.replace("&& lzmesh_i3", "&& (r14_shsite=1, lzmesh_i3").replace("last_rep)) {", "last_rep))) {"))
a2old = """        if (p11_hide
            && lzmesh_i3_l1_span_hide(1, pos, qq, last_m,
                                      last_end, last_rep)) {"""
assert src.count(a2old) == 1
src = src.replace(a2old, a2old.replace("&& lzmesh_i3", "&& (r14_shsite=2, lzmesh_i3").replace("last_rep)) {", "last_rep))) {"))
open(sys.argv[1], 'w').write(src)
print('ins patched OK')
