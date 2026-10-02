#!/usr/bin/env python3
# span_inline.py — caller2 span_hide-inline diet. usage: cp enc.c OUT; ./this OUT
import sys
src = open(sys.argv[1]).read()
old = """        if (p11_hide
            && lzmesh_i3_l1_span_hide(1, pos, qq, last_m,
                                      last_end, last_rep)) {"""
assert src.count(old) == 1
src = src.replace(old, """        { size_t span_lo = last_rep ? last_m : last_m + 1u;
          if (p11_hide && qq >= span_lo && qq < last_end) {""")
a = "        if (!lzmesh_mf_head_eq_r0(w8, src + qq, LZMESH_S2_MXHEAD))"
assert src.count(a) == 1
src = src.replace(a, "        }\n" + a)
open(sys.argv[1], 'w').write(src)
print('spanvar patched')
