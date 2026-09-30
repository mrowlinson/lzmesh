#!/usr/bin/env python3
"""p17-close rig C2: P0 split-stability (f1mid=2) agree census.
Usage: python3 bed_p17_c2.py <enc.c path>. Env: P17C2_FILE=<append-path>.
"""
import sys

P = sys.argv[1]
src = open(P).read()
NTOT = [0]


def rep(old, new, expect=1, tag=""):
    global src
    n = src.count(old)
    assert n == expect, "anchor %s: found %d, want %d\n---\n%s" % (tag, n, expect, old[:300])
    src = src.replace(old, new)
    NTOT[0] += 1


HDR = '''#include <stdlib.h>
'''
HDR_NEW = '''#include <stdlib.h>
/* P17C2 */
static unsigned long long p17_p0ok = 0, p17_p0stab = 0;
static unsigned long long p17_pok = 0, p17_pdis = 0, p17_pfull = 0;
__attribute__((destructor)) static void p17c2_dump(void) {
    const char *p = getenv("P17C2_FILE");
    FILE *f = NULL;
    if (p == NULL || *p == 0)
        return;
    f = fopen(p, "a");
    if (f == NULL)
        return;
    fprintf(f, "P17C2 p0ok=%llu stab=%llu pok=%llu pdis=%llu pfull=%llu\\n",
            p17_p0ok, p17_p0stab, p17_pok, p17_pdis, p17_pfull);
    fclose(f);
}
'''
rep(HDR, HDR_NEW, 1, "hdr")

rep("""                if (p0ok) {
                    if (level == 9) {""",
    """                if (p0ok) {
                    p17_p0ok++;
                    if (level == 9) {""",
    1, "p0ok")

rep("""                        size_t p0n2 = lzmesh_h3_split(toks, h3nr, h3tr,
                                                     size, level, &p0b2,
                                                     2);""",
    """                        p17_p0stab++;
                        size_t p0n2 = lzmesh_h3_split(toks, h3nr, h3tr,
                                                     size, level, &p0b2,
                                                     2);""",
    1, "stab")

rep("""                            if (pok) {
                                free(h3b);
                                h3b = p0b2;
                                h3n = p0n2;
                                p0skip = 1;
                            } else {
                                free(p0b2);
                            }""",
    """                            if (pok) {
                                size_t _k;
                                int _full = 1;
                                p17_pok++;
                                for (_k = 0u; _k < h3n; _k++) {
                                    if (p0b2[_k].bs != h3b[_k].bs
                                        || p0b2[_k].start != h3b[_k].start
                                        || p0b2[_k].end != h3b[_k].end
                                        || p0b2[_k].term_run != h3b[_k].term_run) {
                                        _full = 0;
                                        break;
                                    }
                                }
                                if (_full)
                                    p17_pfull++;
                                free(h3b);
                                h3b = p0b2;
                                h3n = p0n2;
                                p0skip = 1;
                            } else {
                                p17_pdis++;
                                free(p0b2);
                            }""",
    1, "pok")

rep("""                        } else {
                            if (p0b2 != NULL)
                                free(p0b2);
                        }""",
    """                        } else {
                            p17_pdis++;
                            if (p0b2 != NULL)
                                free(p0b2);
                        }""",
    1, "pdis")

open(P, "w").write(src)
print("BED-P17C2-OK anchors=%d" % NTOT[0])
