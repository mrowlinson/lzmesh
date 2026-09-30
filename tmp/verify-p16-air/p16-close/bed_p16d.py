#!/usr/bin/env python3
"""p16-close rig D: C1 (ntok + take-len mean) + C2 (gap>256 census).
Memo ANSWER-p16-close-1 cross-checks. Air-copy only.
C1: mean mlen MUST equal rig-A span/entry (7.04/18.12) to 3 decimals.
C2: text gap mass 100% <=256; mixed mass >256 concentrated on win takes.
Env: P16D_FILE=<append-path>; P16D_STDERR=1. Unset = silent."""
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
/* P16D */
static unsigned long long p16d_nt = 0, p16d_msum = 0;
static unsigned long long p16d_gapbig = 0, p16d_gapmax = 0;
__attribute__((destructor)) static void p16d_dump(void) {
    const char *p = getenv("P16D_FILE");
    FILE *f = NULL;
    if (p != NULL && *p != 0)
        f = fopen(p, "a");
    else if (getenv("P16D_STDERR") != NULL)
        f = stderr;
    if (f == NULL)
        return;
    fprintf(f, "P16D ntok=%llu msum=%llu gapbig=%llu gapmax=%llu\\n",
            p16d_nt, p16d_msum, p16d_gapbig, p16d_gapmax);
    if (f != stderr)
        fclose(f);
}
""", 1, "hdr")
rep("        if (f1 && h3n > 1u) {",
    """        if (f1 && h3n > 1u) {
            { size_t _d; for (_d = 0u; _d < ntok; _d++) {
                p16d_nt++;
                p16d_msum += (unsigned long long)toks[_d].mlen;
                if ((size_t)toks[_d].litrun > 256u)
                    p16d_gapbig++;
                if ((size_t)toks[_d].litrun > p16d_gapmax)
                    p16d_gapmax = (size_t)toks[_d].litrun;
            } }""",
    1, "takes")
open(P, "w").write(src)
print("BED-P16D-OK anchors=%d" % NTOT[0])
