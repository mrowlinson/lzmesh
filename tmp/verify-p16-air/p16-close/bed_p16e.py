#!/usr/bin/env python3
"""p16-close rig E: qlink read-trap (R1+R2) + grep-lock.
Memo ANSWER-p16-close-2 dynamic half, bench level. Air-copy only.
Expects 0 reads on bench-6 under default env (gates input-dead).
Grep-lock: sprev[ refs MUST be exactly the 4 trapped lines.
Env: P16E_FILE=<append-path>; P16E_STDERR=1. Unset = silent."""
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
# grep-lock: exactly 4 sprev[ refs in the file, all trapped below
nref = src.count("sprev[")
assert nref == 4, "grep-lock: sprev[ refs = %d, want 4" % nref
rep("#include <stdlib.h>\n", """#include <stdlib.h>
/* P16E */
static unsigned long long p16e_r1 = 0, p16e_r2 = 0;
__attribute__((destructor)) static void p16e_dump(void) {
    const char *p = getenv("P16E_FILE");
    FILE *f = NULL;
    if (p != NULL && *p != 0)
        f = fopen(p, "a");
    else if (getenv("P16E_STDERR") != NULL)
        f = stderr;
    if (f == NULL)
        return;
    fprintf(f, "P16E r1=%llu r2=%llu\\n", p16e_r1, p16e_r2);
    if (f != stderr)
        fclose(f);
}
""", 1, "hdr")
rep("""            uint32_t c = sprev[q];
            size_t steps = 0u;
            while (c != LZMESH_U2_EMPTY && (size_t)c < pos
                && (size_t)c < size && steps < size) {
                steps++;
                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {""",
    """            uint32_t c = sprev[q];
            p16e_r1++;
            size_t steps = 0u;
            while (c != LZMESH_U2_EMPTY && (size_t)c < pos
                && (size_t)c < size && steps < size) {
                steps++;
                if (lzmesh_u2_head_eq(src + pos, src + c, 3u)) {""",
    1, "r1head")
rep("""                c = sprev[c];
            }
        }
        if ((long)pos == lzmesh_w9_qtrace()) {""",
    """                p16e_r1++;
                c = sprev[c];
            }
        }
        if ((long)pos == lzmesh_w9_qtrace()) {""",
    1, "r1walk")
rep("""            if (sprev != NULL && q != LZMESH_U2_EMPTY && (size_t)q < size)
                c = sprev[q];""",
    """            if (sprev != NULL && q != LZMESH_U2_EMPTY && (size_t)q < size) {
                p16e_r2++;
                c = sprev[q];
            }""",
    1, "r2head")
rep("                c = sprev[c];\n            }\n            fprintf(stderr, ",
    "                p16e_r2++;\n                c = sprev[c];\n            }\n            fprintf(stderr, ",
    1, "r2walk")
open(P, "w").write(src)
print("BED-P16E-OK anchors=%d refs=4" % NTOT[0])
