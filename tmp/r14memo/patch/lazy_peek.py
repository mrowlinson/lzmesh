#!/usr/bin/env python3
# lazy_peek.py — 48-cell lazy peek-win census (L9). usage: cp enc.c OUT; ./this OUT
import sys
L = open(sys.argv[1]).read().splitlines(keepends=True)
sites = {14124: 0, 14134: 1, 14151: 2, 14161: 3, 14189: 4, 14244: 5}
for ln, sid in sites.items():
    assert 'chal_win = 1;' in L[ln - 1], (ln, L[ln - 1])
    ind = L[ln - 1].split('chal_win')[0]
    L[ln - 1] = L[ln - 1] + ind + 'if (level==9) R14_L.w[%d][_L9I]++;\n' % sid
src = ''.join(L)
a = "            if (level == 9 && r6_m4 && !chal_win) {"
assert src.count(a) == 1
src = src.replace(a, a + "\n                if (1) R14_L.n2e[_L9I]++;")
b = """            uint32_t r0len = 0u, r0dist = 0u, hlen = 0u, hdist = 0u;
            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);
            int r0have, hhave;"""
assert src.count(b) == 1
src = src.replace(b, b + """
            int _L9L = clen<=6u?0:clen<=16u?1:clen<=38u?2:3;
            int _L9D = cdist<=19u?0:cdist<=256u?1:cdist<=4096u?2:3;
            int _L9T = litrun==0u?0:litrun<=7u?1:2;
            int _L9I = _L9L*12+_L9D*3+_L9T;
            if (level==9) { R14_L.ev[_L9I]++; if (cis_rep) R14_L.repcur++; }""")
c = "            /* F5-F1rep: L5/L9 rep0 challenger with L1>=3 wins"
assert src.count(c) == 1
src = src.replace(c, "            if (level==9){ if(r0have)R14_L.r0h[_L9I]++; if(hhave)R14_L.hh[_L9I]++; }\n" + c)
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long ev[48],r0h[48],hh[48],w[6][48],n2e[48],repcur; } R14_L;
__attribute__((destructor)) static void r14l_dump(void) {
  int i;
  fprintf(stderr,"R14L repcur=%ld\\n",R14_L.repcur);
  for(i=0;i<48;i++) if(R14_L.ev[i])
    fprintf(stderr,"R14L c=%d ev=%ld r0h=%ld hh=%ld L5r0=%ld L5h=%ld r0w=%ld hw=%ld n2w=%ld J3=%ld n2e=%ld\\n",
      i,R14_L.ev[i],R14_L.r0h[i],R14_L.hh[i],R14_L.w[0][i],R14_L.w[1][i],R14_L.w[2][i],R14_L.w[3][i],R14_L.w[4][i],R14_L.w[5][i],R14_L.n2e[i]);
}''')
open(sys.argv[1], 'w').write(src)
print('lazy patched OK')
