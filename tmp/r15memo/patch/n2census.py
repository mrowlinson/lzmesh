#!/usr/bin/env python3
# lazy_peek.py — 48-cell lazy peek-win census (L9). usage: cp enc.c OUT; ./this OUT
import sys
L = open(sys.argv[1]).read().splitlines(keepends=True)
sites = {14124: 0, 14134: 1, 14151: 2, 14161: 3, 14189: 4, 14244: 5}
for ln, sid in sites.items():
    assert 'chal_win = 1;' in L[ln - 1], (ln, L[ln - 1])
    ind = L[ln - 1].split('chal_win')[0]
    L[ln - 1] = L[ln - 1] + ind + 'if (level==9) R15_N.w[%d][_L9I]++;\n' % sid
src = ''.join(L)
a = "            if (level == 9 && r6_m4 && !chal_win) {"
assert src.count(a) == 1
src = src.replace(a, a + "\n                if (1) R15_N.n2e[_L9I]++;")
b = """            uint32_t r0len = 0u, r0dist = 0u, hlen = 0u, hdist = 0u;
            int64_t sc = lzmesh_u3_score(clen, cdist, litrun);
            int r0have, hhave;"""
assert src.count(b) == 1
src = src.replace(b, b + """
            int _L9L = clen<=6u?0:clen<=16u?1:clen<=38u?2:3;
            int _L9D = cdist<=19u?0:cdist<=256u?1:cdist<=4096u?2:3;
            int _L9T = litrun==0u?0:litrun<=7u?1:2;
            int _L9I = _L9L*12+_L9D*3+_L9T;
            if (level==9) { R15_N.ev[_L9I]++; if (cis_rep) R15_N.repcur++; }""")
c = "            /* F5-F1rep: L5/L9 rep0 challenger with L1>=3 wins"
assert src.count(c) == 1
src = src.replace(c, "            if (level==9){ if(r0have)R15_N.r0h[_L9I]++; if(hhave)R15_N.hh[_L9I]++; }\n" + c)
h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long ev[48],r0h[48],hh[48],w[6][48],n2e[48],n2h[48],n2wl[3],repcur; } R15_N;
__attribute__((destructor)) static void r15n_dump(void) {
  int i;
  fprintf(stderr,"R15N repcur=%ld n2wl=%ld/%ld/%ld\\n",R15_N.repcur,R15_N.n2wl[0],R15_N.n2wl[1],R15_N.n2wl[2]);
  for(i=0;i<48;i++) if(R15_N.ev[i])
    fprintf(stderr,"R15N c=%d ev=%ld r0h=%ld hh=%ld L5r0=%ld L5h=%ld r0w=%ld hw=%ld n2w=%ld J3=%ld n2e=%ld n2h=%ld\\n",
      i,R15_N.ev[i],R15_N.r0h[i],R15_N.hh[i],R15_N.w[0][i],R15_N.w[1][i],R15_N.w[2][i],R15_N.w[3][i],R15_N.w[4][i],R15_N.w[5][i],R15_N.n2e[i],R15_N.n2h[i]);
}''')
open(sys.argv[1], 'w').write(src)
print('lazy patched OK')

# --- r15 additions: n2 have + win-len hist (mL9 Q1) ---
src = open(sys.argv[1]).read()
a = "                if (r6_n2\n                    && lzmesh_j3_p2_win(clen, cdist, n2len)) {"
assert src.count(a) == 1, src.count(a)
src = src.replace(a, "                if (level==9 && r6_n2) R15_N.n2h[_L9I]++;\n" + a +
  "\n                    R15_N.n2wl[n2len<=6u?0:n2len<=16u?1:2]++;")
open(sys.argv[1], 'w').write(src)
print('n2census extras patched OK')
