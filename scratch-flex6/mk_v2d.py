#!/usr/bin/env python3
# mk_v2d.py: generate enc-v2d.c (B-v2d writeback-micro vehicle) from base port/src/lzmesh_enc.c.
# FORMAL(b) verbatim: local acc[8] seeded from bitc + main x8-loop converted + single writeback pre-tail.
# tail loop + empty-lane check untouched. usage: python3 mk_v2d.py (run from worktree root)
import sys

SRC = "port/src/lzmesh_enc.c"
DST = "scratch-flex6/enc-v2d.c"

OLD = """        unsigned n8 = (unsigned)n, m8 = n8 & ~7u;
        uint8_t L0, L1, L2, L3, L4, L5, L6, L7;
        for (i = 0u; i < m8; i += 8u) {"""

NEW = """        unsigned n8 = (unsigned)n, m8 = n8 & ~7u;
        uint8_t L0, L1, L2, L3, L4, L5, L6, L7;
        /* R28-FLEX6 B-v2d: local acc[8] + single writeback (ANSWER-r28-flex3-2-FORMAL(b)).
         * bitc is a caller pointer: compiler must write-through [x19] 4 stp/iter (aliasing).
         * local acc removes the aliasing question; accumulation order IDENTICAL => bytes-identical
         * by construction (no commute claim). seeded from bitc (bitc[0]=65 pre-set above). */
        unsigned vacc[8];
        for (k = 0u; k < 8u; k++)
            vacc[k] = bitc[k];
        for (i = 0u; i < m8; i += 8u) {"""

OLD2 = """            bitc[0] += L0;
            bitc[1] += L1;
            bitc[2] += L2;
            bitc[3] += L3;
            bitc[4] += L4;
            bitc[5] += L5;
            bitc[6] += L6;
            bitc[7] += L7;
        }
        for (i = m8; i < n8; i++) {"""

NEW2 = """            vacc[0] += L0;
            vacc[1] += L1;
            vacc[2] += L2;
            vacc[3] += L3;
            vacc[4] += L4;
            vacc[5] += L5;
            vacc[6] += L6;
            vacc[7] += L7;
        }
        for (k = 0u; k < 8u; k++)
            bitc[k] = vacc[k];
        for (i = m8; i < n8; i++) {"""

src = open(SRC).read()
assert src.count(OLD) == 1, "OLD anchor not unique: %d" % src.count(OLD)
assert src.count(OLD2) == 1, "OLD2 anchor not unique: %d" % src.count(OLD2)
src = src.replace(OLD, NEW).replace(OLD2, NEW2)
open(DST, "w").write(src)
print("wrote", DST)
