#!/usr/bin/env python3
# h5_rebase.py — H5 (d4afc1676 logic verbatim) onto tip. usage: cp enc.c OUT; ./this OUT
import sys
src = open(sys.argv[1]).read()
a1 = "    int h4_lazy = lzmesh_u3_lazy_on(level);"
assert src.count(a1) == 1
src = src.replace(a1, a1 + """
    /* R13-TL1-H5: wpins L1J4LONG snapshot (cached env gate, read-once;
     * R6-T9 precedent: env fixed per run, snapshot invisible). */
    int h5_l1j4long = lzmesh_wpins_l1j4long_on();""")
j4old = """        if (chave && !cis_rep && (level == 5 || level == 1
                || (level == 9 && r6_wj4))
            && litrun >= 1u
            && (!lzmesh_m1_long_take(level, clen)
                || (level == 1 && lzmesh_wpins_l1j4long_on()))
            && (size_t)cdist + 8u <= pos) {"""
assert src.count(j4old) == 1
src = src.replace(j4old, """        /* R13-TL1-H5: J4 L1-spec gate (level const per parse; m1(1,.)
         * == u3_long_take; default wpins-ON makes the long-arm TRUE so
         * the local is tested first and short-circuits). L1 saves the
         * level-dispatch + m1/wpins calls; L5 +1 predictable dispatch,
         * L9 same count, stock order otherwise. Same predicate value. */
        if (chave && !cis_rep
            && (level == 1
                ? (litrun >= 1u
                   && (h5_l1j4long || !lzmesh_u3_long_take(clen))
                   && (size_t)cdist + 8u <= pos)
                : ((level == 5 || (level == 9 && r6_wj4))
                   && litrun >= 1u
                   && !lzmesh_m1_long_take(level, clen)
                   && (size_t)cdist + 8u <= pos))) {""")
open(sys.argv[1], 'w').write(src)
print('H5 applied OK')
