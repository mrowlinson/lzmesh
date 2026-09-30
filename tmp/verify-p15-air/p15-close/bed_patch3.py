#!/usr/bin/env python3
"""p15-close overlap bed: per-pos flood-count + span-count (memo routed).
Applies to an Air COPY of port/src/lzmesh_enc.c (never committed to port/).
Usage: python3 bed_patch3.py <enc.c path>. Asserts every anchor (fail-loud).
Env: P15O_FILE=<path> per-process dump (destructor); unset = silent.
Fuse rule (memo): fuse iff overlap-coverage x hash-share >= bar.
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
/* P15O */
static unsigned long long p15o_span_calls = 0, p15o_flood_calls = 0;
static unsigned long long p15o_flood_it = 0;
static unsigned char *p15o_s = NULL, *p15o_f = NULL;
static size_t p15o_n = 0;
static void p15o_ensure(size_t n) {
    if (p15o_n == n && p15o_s != NULL && p15o_f != NULL)
        return;
    free(p15o_s);
    free(p15o_f);
    p15o_s = (unsigned char *)calloc(n ? n : 1, 1);
    p15o_f = (unsigned char *)calloc(n ? n : 1, 1);
    p15o_n = (p15o_s != NULL && p15o_f != NULL) ? n : 0;
}
__attribute__((destructor)) static void p15o_dump(void) {
    const char *p = getenv("P15O_FILE");
    FILE *f = NULL;
    size_t i, both = 0, sonly = 0, fonly = 0, neither = 0;
    if (p == NULL || *p == 0)
        return;
    f = fopen(p, "a");
    if (f == NULL)
        return;
    for (i = 0; i < p15o_n; i++) {
        int s = p15o_s[i] ? 1 : 0, fl = p15o_f[i] ? 1 : 0;
        if (s && fl)
            both++;
        else if (s)
            sonly++;
        else if (fl)
            fonly++;
        else
            neither++;
    }
    fprintf(f, "P15O n=%lu spans=%llu floods=%llu floodit=%llu both=%lu sonly=%lu fonly=%lu neither=%lu\\n",
            (unsigned long)p15o_n, p15o_span_calls, p15o_flood_calls,
            p15o_flood_it, (unsigned long)both, (unsigned long)sonly,
            (unsigned long)fonly, (unsigned long)neither);
    fclose(f);
}
'''
rep(HDR, HDR_NEW, 1, "hdr")

rep("""                           const lzmesh_i5_mode *md) {
    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))""",
    """                           const lzmesh_i5_mode *md) {
    p15o_span_calls++;
    p15o_ensure(size);
    if (i < size && p15o_s != NULL)
        p15o_s[i] = 1;
    if (((md->run) & 2) && lzmesh_i5_isrun(src, size, i))""",
    1, "span")

rep("""                              const unsigned char *i5ts) {
    size_t i;
    for (i = fup; i < ins; i++) {""",
    """                              const unsigned char *i5ts) {
    size_t i;
    p15o_flood_calls++;
    p15o_ensure(size);
    for (i = fup; i < ins; i++) {
        p15o_flood_it++;
        if (i < size && p15o_f != NULL)
            p15o_f[i] = 1;""",
    1, "flood")

open(P, "w").write(src)
print("BED3-PATCH-OK anchors=%d" % NTOT[0])
