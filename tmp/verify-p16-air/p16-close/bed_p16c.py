#!/usr/bin/env python3
"""p16-close rig C: u19_runs/gate call counts. Air-copy only."""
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
/* P16C */
static unsigned long long p16c_runs = 0, p16c_gate = 0, p16c_gate1 = 0;
__attribute__((destructor)) static void p16c_dump(void) {
    const char *p = getenv("P16C_FILE");
    FILE *f = NULL;
    if (p != NULL && *p != 0)
        f = fopen(p, "a");
    else if (getenv("P16C_STDERR") != NULL)
        f = stderr;
    if (f == NULL)
        return;
    fprintf(f, "P16C runs=%llu gate=%llu gate1=%llu\\n",
            p16c_runs, p16c_gate, p16c_gate1);
    if (f != stderr)
        fclose(f);
}
""", 1, "hdr")
rep("""unsigned lzmesh_u19_runs(const uint8_t *src, size_t size, unsigned *minr) {
    unsigned k, cur, mn;""", """unsigned lzmesh_u19_runs(const uint8_t *src, size_t size, unsigned *minr) {
    unsigned k, cur, mn;
    p16c_runs++;""", 1, "runs")
rep("""int lzmesh_u19_gate(const uint8_t *src, size_t size, unsigned *k,
                    unsigned *mn) {
    unsigned kk, cur, m;""", """int lzmesh_u19_gate(const uint8_t *src, size_t size, unsigned *k,
                    unsigned *mn) {
    unsigned kk, cur, m;
    p16c_gate++;""", 1, "gate")
rep("""    if (k != NULL)
        *k = kk;
    if (mn != NULL)
        *mn = m;
    return 1;
}""", """    if (k != NULL)
        *k = kk;
    if (mn != NULL)
        *mn = m;
    p16c_gate1++;
    return 1;
}""", 1, "gate1")
open(P, "w").write(src)
print("BED-P16C-OK anchors=%d" % NTOT[0])
