#!/usr/bin/env python3
"""p15-close B2 bed: P9-B2 W9/S2 chain-depth histograms + extend-len dist.
Applies to an Air COPY of port/src/lzmesh_enc.c (never committed to port/).
Usage: python3 bed_patch2.py <enc.c path>. Asserts every anchor (fail-loud).
Env: P15B2_FILE=<append-path> per-process dump (destructor); unset = silent.
Decides: F2 cap ladder (takes-divergence proxy) + F4 row K (p99 vs K=4/8).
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
/* P15B2 */
static unsigned long long p15b_wprobes = 0;
static unsigned long long p15b_wwin[9] = {0}, p15b_wloss[9] = {0};
static unsigned long long p15b_wexh[9] = {0};
static unsigned long long p15b_wwln[8] = {0}, p15b_wlln[8] = {0};
static unsigned long long p15b_sprobes = 0;
static unsigned long long p15b_swin[9] = {0}, p15b_sd3[9] = {0};
static unsigned long long p15b_sexh[9] = {0}, p15b_sk5 = 0;
static unsigned long long p15b_swln[8] = {0};
static int p15b_bin(size_t d) {
    if (d <= 1) return 0;
    if (d == 2) return 1;
    if (d <= 4) return 2;
    if (d <= 8) return 3;
    if (d <= 16) return 4;
    if (d <= 32) return 5;
    if (d <= 64) return 6;
    if (d <= 256) return 7;
    return 8;
}
static int p15b_lbin(unsigned ln) {
    if (ln <= 2) return 0;
    if (ln == 3) return 1;
    if (ln <= 5) return 2;
    if (ln <= 7) return 3;
    if (ln <= 15) return 4;
    if (ln <= 31) return 5;
    if (ln <= 63) return 6;
    return 7;
}
__attribute__((destructor)) static void p15b_dump(void) {
    const char *p = getenv("P15B2_FILE");
    FILE *f = NULL;
    int i;
    if (p == NULL || *p == 0)
        return;
    f = fopen(p, "a");
    if (f == NULL)
        return;
    fprintf(f, "P15B2 wprobes=%llu", p15b_wprobes);
    for (i = 0; i < 9; i++)
        fprintf(f, " ww%d=%llu", i, p15b_wwin[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " wl%d=%llu", i, p15b_wloss[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " we%d=%llu", i, p15b_wexh[i]);
    for (i = 0; i < 8; i++)
        fprintf(f, " wln%d=%llu", i, p15b_wwln[i]);
    for (i = 0; i < 8; i++)
        fprintf(f, " wll%d=%llu", i, p15b_wlln[i]);
    fprintf(f, " sprobes=%llu", p15b_sprobes);
    for (i = 0; i < 9; i++)
        fprintf(f, " sw%d=%llu", i, p15b_swin[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " sd%d=%llu", i, p15b_sd3[i]);
    for (i = 0; i < 9; i++)
        fprintf(f, " se%d=%llu", i, p15b_sexh[i]);
    for (i = 0; i < 8; i++)
        fprintf(f, " sln%d=%llu", i, p15b_swln[i]);
    fprintf(f, " sk5=%llu\\n", p15b_sk5);
    fclose(f);
}
'''
rep(HDR, HDR_NEW, 1, "hdr")

# W9 walk entry
rep("""            uint32_t c = sprev[q];
            size_t steps = 0u;""",
    """            uint32_t c = sprev[q];
            size_t steps = 0u;
            p15b_wprobes++;""",
    1, "wentry")

# W9 loss-fail (E4 miss)
rep("""                    if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0))
                        return 0;""",
    """                    if (ln < 3u || !lzmesh_u37_loss_ok(ln, dist, 0)) {
                        p15b_wloss[p15b_bin(steps)]++;
                        p15b_wlln[p15b_lbin(ln)]++;
                        return 0;
                    }""",
    1, "wloss")

# W9 win
rep("""                    if (lzmesh_w9_taketrace_on())
                        fprintf(stderr, "W9TAKE pos=%u young=%u win=%u depth=%u len=%u\\n",
                                (unsigned)pos, q, c, (unsigned)steps,
                                ln);
                    return 1;""",
    """                    if (lzmesh_w9_taketrace_on())
                        fprintf(stderr, "W9TAKE pos=%u young=%u win=%u depth=%u len=%u\\n",
                                (unsigned)pos, q, c, (unsigned)steps,
                                ln);
                    p15b_wwin[p15b_bin(steps)]++;
                    p15b_wwln[p15b_lbin(ln)]++;
                    return 1;""",
    1, "wwin")

# W9 exhaust (loop exit, no verdict)
rep("""                c = sprev[c];
            }
        }
        if ((long)pos == lzmesh_w9_qtrace()) {""",
    """                c = sprev[c];
            }
            p15b_wexh[p15b_bin(steps)]++;
        }
        if ((long)pos == lzmesh_w9_qtrace()) {""",
    1, "wexh")

# S2: link counter decl + probes
rep("""        int p11_hide = (level == 1 && pos == last_end);""",
    """        int p11_hide = (level == 1 && pos == last_end);
        size_t p15d = 0u;
        p15b_sprobes++;""",
    1, "sdecl")
rep("""        while (q >= 0) { /* J1: uncapped (deep writers visible) */""",
    """        while (q >= 0) { /* J1: uncapped (deep writers visible) */
            p15d++;""",
    1, "siter")

# S2: D3-shadow stop
rep("""        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD))
            return 0; /* D3 shadow: non-verifying blocks older */""",
    """        if (!lzmesh_u2_head_eq(src + pos, src + qq, LZMESH_S2_MXHEAD)) {
            p15b_sd3[p15b_bin(p15d)]++;
            return 0; /* D3 shadow: non-verifying blocks older */
        }""",
    1, "sd3")

# S2: win + exhaust (tail shared with while/block close)
rep("""        *blen = ln;
        *bdist = dist;
        return 1;
        }
    }""",
    """        p15b_swin[p15b_bin(p15d)]++;
        p15b_swln[p15b_lbin(ln)]++;
        *blen = ln;
        *bdist = dist;
        return 1;
        }
        p15b_sexh[p15b_bin(p15d)]++;
    }""",
    1, "swin")

# S2: K5 fallback win
rep("""        *blen = k5_flen;
        *bdist = k5_fdist;
        return 1;""",
    """        p15b_sk5++;
        *blen = k5_flen;
        *bdist = k5_fdist;
        return 1;""",
    1, "sk5")

open(P, "w").write(src)
print("BED2-PATCH-OK anchors=%d" % NTOT[0])
