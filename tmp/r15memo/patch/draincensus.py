#!/usr/bin/env python3
# draincensus.py — t4_drain + i5_flood census (mL9 Q2). usage: cp enc.c OUT; ./this OUT
import sys

src = open(sys.argv[1]).read()
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long dcalls,dent,dpmok,dspan0,dspan1,dspan2,dspan3;
  long qn0,qn1,qn24,qn5p; long fcalls,fspan,ftrh,fclean; } R15_D;
__attribute__((destructor)) static void r15d_dump(void) {
  fprintf(stderr,"R15D dcalls=%ld dent=%ld dpmok=%ld dspan0_15=%ld dspan16_63=%ld dspan64_255=%ld dspan256p=%ld qn0=%ld qn1=%ld qn24=%ld qn5p=%ld fcalls=%ld fspan=%ld ftrh=%ld fclean=%ld\\n",
    R15_D.dcalls,R15_D.dent,R15_D.dpmok,R15_D.dspan0,R15_D.dspan1,R15_D.dspan2,R15_D.dspan3,
    R15_D.qn0,R15_D.qn1,R15_D.qn24,R15_D.qn5p,R15_D.fcalls,R15_D.fspan,R15_D.ftrh,R15_D.fclean);
}''')
# drain loop: count entries, pmok, span hist, qn hist
a = """    lzmesh_t4_in_drain = 1;
    for (k = 0u; k < q->n; k++) {
        lzmesh_t4_pend *p = &q->v[k];
        if (p->pmok)"""
assert src.count(a) == 1, src.count(a)
src = src.replace(a, """    lzmesh_t4_in_drain = 1;
    R15_D.dcalls++;
    if (q->n == 0u) R15_D.qn0++; else if (q->n == 1u) R15_D.qn1++;
    else if (q->n <= 4u) R15_D.qn24++; else R15_D.qn5p++;
    for (k = 0u; k < q->n; k++) {
        lzmesh_t4_pend *p = &q->v[k];
        { size_t _sp = (p->end > p->ins) ? p->end - p->ins : 0u;
          R15_D.dent++;
          if (_sp <= 15u) R15_D.dspan0++; else if (_sp <= 63u) R15_D.dspan1++;
          else if (_sp <= 255u) R15_D.dspan2++; else R15_D.dspan3++; }
        if (p->pmok) {
            R15_D.dpmok++;""")
# close the pmok brace: original block is
#   if (p->pmok)
#       lzmesh_i5_direct(...NULL, NULL);
b = """            lzmesh_i5_direct(big, small, src, size, p->pm, hb, 0u, md,
                               NULL, NULL);"""
assert src.count(b) == 1, src.count(b)
src = src.replace(b, b + "\n        }")

# flood: calls + span + arm
c = """    size_t i;
    /* R6-T9: trace-split + size-split. Trace arm = stock verbatim."""
assert src.count(c) == 1, src.count(c)
src = src.replace(c, """    size_t i;
    R15_D.fcalls++;
    R15_D.fspan += (ins > fup) ? (long)(ins - fup) : 0L;
    if (md->ho_trh) R15_D.ftrh++; else R15_D.fclean++;
    /* R6-T9: trace-split + size-split. Trace arm = stock verbatim.""")

open(sys.argv[1], "w").write(src)
print("drain census patched OK")
