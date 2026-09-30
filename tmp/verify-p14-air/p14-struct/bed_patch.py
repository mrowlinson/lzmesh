#!/usr/bin/env python3
"""P14-STRUCT bed: instrument a COPY of lzmesh_enc.c with build/parse census.
Air-only bed. Never applied to the shipped tree. Usage: bed_patch.py <file>."""
import sys

P = sys.argv[1]
s = open(P).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor x{s.count(old)}: {old[:70]!r}"
    s = s.replace(old, new)


# 1. globals after stdlib include
rep("""#include <stdio.h>
#include <stdlib.h>
""", """#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>
/* P14-STRUCT BED (temp copy only): build/parse census. */
long p14_bed_enc = 0, p14_bed_bw = 0, p14_bed_be = 0;
long p14_bed_parse = 0, p14_bed_pfix = 0, p14_bed_owned = 0;
long p14_bed_h3n = 0, p14_bed_h3multi = 0;
long long p14_bed_tw = 0, p14_bed_te = 0;
static long long p14_now_us(void) {
    struct timeval tv; gettimeofday(&tv, NULL);
    return (long long)tv.tv_sec * 1000000 + tv.tv_usec;
}
static void p14_bed_report(void) {
    fprintf(stderr,
        "P14BED enc=%ld build_want=%ld build_emit=%ld parse=%ld parse_fix=%ld "
        "owned=%ld h3multi=%ld twant_us=%lld temit_us=%lld\\n",
        p14_bed_enc, p14_bed_bw, p14_bed_be, p14_bed_parse,
        p14_bed_pfix, p14_bed_owned, p14_bed_h3n > 0 ? p14_bed_h3multi : -1,
        p14_bed_tw, p14_bed_te);
}
""")

# 2. encode entry: count + atexit once
rep("""    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */
""", """    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */
    if (p14_bed_enc++ == 0) atexit(p14_bed_report);
""")

# 3. parse entry
rep("""                               int level, const size_t *cuts,
                               size_t ncut) {
    uint32_t recent[4];
""", """                               int level, const size_t *cuts,
                               size_t ncut) {
    p14_bed_parse++;
    if (cuts != NULL) p14_bed_pfix++;
    uint32_t recent[4];
""")

# 4. owned entry
rep("""static int lzmesh_u37_owned(const uint8_t *src, size_t size) {
    unsigned char seen[256];
""", """static int lzmesh_u37_owned(const uint8_t *src, size_t size) {
    p14_bed_owned++;
    unsigned char seen[256];
""")

# 5. build entry (unique 4-line signature)
rep("""static size_t lzmesh_u37_build(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level) {
    int32_t *head = NULL, *prev = NULL;
""", """static size_t lzmesh_u37_build(const uint8_t *src, size_t size,
                               uint8_t *dst, size_t dst_capacity,
                               int level) {
    long long p14_t0 = p14_now_us();
    if (dst == NULL) p14_bed_bw++; else p14_bed_be++;
    int32_t *head = NULL, *prev = NULL;
""")

# 6. h3n census
rep("""        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1);
""", """        h3n = lzmesh_h3_split(toks, h3nr, h3tr, size, level, &h3b, f1);
        p14_bed_h3n++;
        if (h3n > 1u) p14_bed_h3multi++;
""")

# 7. build exit timing (verify single 'return need;')
rep("""    if (dsym != NULL)
        free(dsym);
    return need;
""", """    if (dsym != NULL)
        free(dsym);
    if (dst == NULL) p14_bed_tw += p14_now_us() - p14_t0;
    else p14_bed_te += p14_now_us() - p14_t0;
    return need;
""")

open(P, "w").write(s)
print("BED-PATCH-OK")
