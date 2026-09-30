#!/usr/bin/env python3
"""p16-close rig D2: dump L5 takes (m,mlen) + k2 entry spans (plo,phi).
C1 join: every entry-span MUST sit inside a take interior with
len in {mlen, mlen-1} (memo span rule). Air-copy only.
Env: P16D2_FILE=<append-path> (required for dump).
"""
import sys
P = sys.argv[1]
src = open(P).read()
NTOT = [0]
def rep(old, new, expect=1, tag=""):
    global src
    n = src.count(old)
    assert n == expect, "anchor %s: found %d, want %d" % (tag, n, expect)
    src = src.replace(old, new)
    NTOT[0] += 1
rep("#include <stdlib.h>\n", """#include <stdlib.h>
/* P16D2 */
static FILE *p16d2_f(void) {
    static FILE *f = NULL;
    static int init = 0;
    if (!init) {
        const char *p = getenv("P16D2_FILE");
        if (p != NULL && *p != 0)
            f = fopen(p, "a");
        init = 1;
    }
    return f;
}
""", 1, "hdr")
rep("        if (f1 && h3n > 1u) {",
    """        if (f1 && h3n > 1u) {
            { FILE *_f = p16d2_f();
              if (_f != NULL) {
                size_t _d, _cur = 1u;
                for (_d = 0u; _d < ntok; _d++) {
                    size_t _st = _cur + (size_t)toks[_d].litrun;
                    size_t _en = _st + (size_t)toks[_d].mlen;
                    fprintf(_f, "T %zu %zu\\n", _st,
                            (size_t)toks[_d].mlen);
                    _cur = _en;
                }
              } }""",
    1, "takes")
rep("    if (p->pok) {\n        for (i = p->plo; i < p->phi; i++)",
    """    if (p->pok) {
        { FILE *_f = p16d2_f();
          if (_f != NULL)
              fprintf(_f, "E %zu %zu\\n", p->plo, p->phi); }
        for (i = p->plo; i < p->phi; i++)""",
    1, "entries")
open(P, "w").write(src)
print("BED-P16D2-OK anchors=%d" % NTOT[0])
