#!/usr/bin/env python3
"""P15-PACK bed: pack/emit-side ceiling census (counts only, no timing).
Air-only bed on a COPY. Never applied to the shipped tree.
Usage: bed_p15_pack.py <lzmesh_enc.c copy>.
Counters out via atexit to stderr, tag P15BED."""
import sys

P = sys.argv[1]
s = open(P).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor x{s.count(old)}: {old[:70]!r}"
    s = s.replace(old, new)


# 1. globals + report after stdlib include
rep("""#include <stdio.h>
#include <stdlib.h>
""", """#include <stdio.h>
#include <stdlib.h>
/* P15-PACK BED (temp copy only): pack/emit ceiling census. */
long p15_n = 0, p15_h3 = 0, p15_g1 = 0;
long p15_m2s = 0; long long p15_m2n = 0, p15_lastn = 0;
long long p15_zero = 0, p15_raw = 0, p15_rawn = 0;
long p15_suf3 = 0, p15_sufg = 0, p15_sufm = 0;
long long p15_sufb = 0; long p15_sufmax = 0;
long long p15_used = 0;
static void p15_rep(void) {
    fprintf(stderr,
        "P15BED h3=%ld g1=%ld m2streams=%ld m2n=%lld lastLn=%lld "
        "zero=%lld rawstreams=%lld rawn=%lld used=%lld "
        "suf_h3=%ld suf_g1=%ld suf_h3m=%ld sufb=%lld sufmax=%ld\\n",
        p15_h3, p15_g1, p15_m2s, p15_m2n, p15_lastn,
        p15_zero, p15_raw, p15_rawn, p15_used,
        p15_suf3, p15_sufg, p15_sufm, p15_sufb, p15_sufmax);
}
""")

# 2a. h3_huf_block entry (unique opener)
rep("""size_t dst_capacity) {
    const uint8_t *str[4];
    size_t strn[4];
    lzmesh_g1_huff h[4];""", """size_t dst_capacity) {
    if (p15_n++ == 0) atexit(p15_rep);
    p15_h3++;
    const uint8_t *str[4];
    size_t strn[4];
    lzmesh_g1_huff h[4];""")

# 2b. g1_emit entry (unique opener)
rep("""uint32_t distc, uint32_t ds) {
    const uint8_t *str[4];""", """uint32_t distc, uint32_t ds) {
    if (p15_n++ == 0) atexit(p15_rep);
    p15_g1++;
    const uint8_t *str[4];""")

# 3. mode-2 bitc walk x2 (twins): count streams + bytes
rep("""        for (i = 0u; i < strn[s]; i++)
            bitc[i & 7u] += h[s].lens[sp[i]];""",
    """        { p15_m2s++; p15_m2n += (long long)strn[s]; }
        for (i = 0u; i < strn[s]; i++)
            bitc[i & 7u] += h[s].lens[sp[i]];""", n=2)

# 4. used walk x2 (twins)
rep("""for (i = 0u; i < h[s].used; i++)
            bitc[i & 7u] += h[s].mlens[h[s].vals[i]];""",
    """{ p15_used += (long long)h[s].used; }
        for (i = 0u; i < h[s].used; i++)
            bitc[i & 7u] += h[s].mlens[h[s].vals[i]];""", n=2)

# 5. lastL walk x2 (twins): P1 bytes
rep("""        for (i = 0u; i < strn[s]; i++)
            lastL[i & 7u] = h[s].lens[sp[i]];""",
    """        { p15_lastn += (long long)strn[s]; }
        for (i = 0u; i < strn[s]; i++)
            lastL[i & 7u] = h[s].lens[sp[i]];""", n=2)

# 6. payload zero x2 (twins): P2a bytes
rep("""    for (i = 0u; i < payload; i++)
        dst[bo + i] = 0u;""",
    """    { p15_zero += (long long)payload; }
    for (i = 0u; i < payload; i++)
        dst[bo + i] = 0u;""", n=2)

# 7. h3_multi RAW zero x1
rep("""                    for (t = 0u; t < payload; t++)
                        dst[s + bo + t] = 0u;""",
    """                    { p15_zero += (long long)payload; }
                    for (t = 0u; t < payload; t++)
                        dst[s + bo + t] = 0u;""")

# 8. raw copy x2 (twins): P2b bytes
rep("""        else {
            for (i = 0u; i < strn[s]; i++)
                dst[b++] = sp[i];
        }""",
    """        else {
            { p15_raw++; p15_rawn += (long long)strn[s]; }
            for (i = 0u; i < strn[s]; i++)
                dst[b++] = sp[i];
        }""", n=2)

# 9a. huf_block suffix u35_put x1: P5 takes+bits
rep("""            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);""",
    """            { p15_suf3++; p15_sufb += (long long)sb;
              if ((long)sb > p15_sufmax) p15_sufmax = (long)sb; }
            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);""")

# 9b. g1_emit suffix bit loop x1
rep("""            for (bb = 0u; bb < sb; bb++) {
                unsigned p = pos[kk]++;""",
    """            { p15_sufg++; p15_sufb += (long long)sb;
              if ((long)sb > p15_sufmax) p15_sufmax = (long)sb; }
            for (bb = 0u; bb < sb; bb++) {
                unsigned p = pos[kk]++;""")

# 9c. h3_multi RAW suffix bit loop x1
rep("""                        for (bb = 0u; bb < sb; bb++) {
                            unsigned pp = posb[kk]++;""",
    """                        { p15_sufm++; p15_sufb += (long long)sb;
                          if ((long)sb > p15_sufmax) p15_sufmax = (long)sb; }
                        for (bb = 0u; bb < sb; bb++) {
                            unsigned pp = posb[kk]++;""")

open(P, "w").write(s)
print("BED-PATCHED", P)
