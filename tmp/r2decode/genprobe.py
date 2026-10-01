#!/usr/bin/env python3
# genprobe.py — stamp R2PROBE counters onto any lzmesh_dec.c variant.
# Usage: python3 genprobe.py <in-dec.c> <out-probe.c>; compile with -DR2PROBE.
# Fails loudly if any anchor is missing (keeps counts honest across variants).
import sys

src = open(sys.argv[1]).read()

PROBE_HDR = '''#include "lzmesh.h"

/* R2PROBE: load-robust counter bed (counts only, never timing). Probe-only
 * file; ship dec.c untouched. Dump goes to stderr, stdout bytes identical. */
#ifdef R2PROBE
#include <stdio.h>
static unsigned long long r2_sub = 0;
static unsigned long long r2_round[2] = {0, 0};
static unsigned long long r2_tail[2] = {0, 0};
static unsigned long long r2_hlen[2][11] = {{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
                                            {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0}};
static unsigned long long r2_npre[2] = {0, 0};
static unsigned long long r2_tot[2] = {0, 0};
static unsigned long long r2_ph[2] = {0, 0};
static unsigned long long r2_build = 0;
static unsigned long long r2_buildsyms = 0;
static unsigned long long r2_bud0 = 0;
#define R2_MI(m) (((m) == (uint32_t)5) ? 0 : 1)
__attribute__((destructor)) static void r2_fini(void) {
    int m;
    int l;
    fprintf(stderr, "R2PROBE sub=%llu build=%llu buildsyms=%llu bud0=%llu\\n",
            r2_sub, r2_build, r2_buildsyms, r2_bud0);
    for (m = 0; m < 2; m++) {
        fprintf(stderr, "R2PROBE %s round=%llu tail=%llu npre=%llu tot=%llu ph=%llu\\n",
                m == 0 ? "meta" : "main", r2_round[m], r2_tail[m], r2_npre[m],
                r2_tot[m], r2_ph[m]);
        for (l = 1; l <= 10; l++) {
            fprintf(stderr, "R2PROBE %s len%d=%llu\\n", m == 0 ? "meta" : "main",
                    l, r2_hlen[m][l]);
        }
    }
}
#endif
'''

ROUND_HOOK = '''#ifdef R2PROBE
    r2_round[R2_MI(maxlen)]++;
    if (len >= (uint32_t)1 && len <= (uint32_t)10) {
        r2_hlen[R2_MI(maxlen)][len]++;
    }
#endif
    '''

TAIL_HOOK = '''#ifdef R2PROBE
    r2_tail[R2_MI(maxlen)]++;
    if (len >= (uint32_t)1 && len <= (uint32_t)10) {
        r2_hlen[R2_MI(maxlen)][len]++;
    }
#endif
    '''

edits = [
    ('#include "lzmesh.h"\n', PROBE_HDR, 1),
    # unchecked (either generation): anchor on the shared tab-peek line.
    ('    uint32_t e = tab[(w >> sh) & mask];\n    uint32_t len = e >> 8;\n    ',
     '    uint32_t e = tab[(w >> sh) & mask];\n    uint32_t len = e >> 8;\n' + ROUND_HOOK, 1),
    # checked tail.
    ('    e = tab[peek];\n    len = e >> 8;\n    ',
     '    e = tab[peek];\n    len = e >> 8;\n' + TAIL_HOOK, 1),
    # budget zero legs (both margin generations: match the returns).
    ('    if (p == NULL || cap_bytes <= (size_t)margin || start >= cap_bits) {\n        return (size_t)0;',
     '    if (p == NULL || cap_bytes <= (size_t)margin || start >= cap_bits) {\n#ifdef R2PROBE\n        r2_bud0++;\n#endif\n        return (size_t)0;', 1),
    ('    if (room <= start) {\n        return (size_t)0;',
     '    if (room <= start) {\n#ifdef R2PROBE\n        r2_bud0++;\n#endif\n        return (size_t)0;', 1),
    # build entry.
    ('                        uint16_t *tab, uint32_t tab_n) {\n    uint8_t lens[256];',
     '                        uint16_t *tab, uint32_t tab_n) {\n#ifdef R2PROBE\n    r2_build++;\n    r2_buildsyms += nsym;\n#endif\n    uint8_t lens[256];', 1),
    # substream entry.
    ('    if (lanes == NULL || out == NULL || count == (uint32_t)0) {\n        return LZ_U3_FAIL;\n    }\n    li = (uint32_t)0;',
     '    if (lanes == NULL || out == NULL || count == (uint32_t)0) {\n        return LZ_U3_FAIL;\n    }\n#ifdef R2PROBE\n    r2_sub++;\n#endif\n    li = (uint32_t)0;', 1),
    # npre accounting, meta + main (V1 margin-4 call shape).
    ('                                        cap_bytes[k], (uint32_t)5,\n                                        (uint32_t)4);\n            if (lim < npre) {\n                npre = lim;\n            }\n        }\n        nrounds = npre / (size_t)8;',
     '                                        cap_bytes[k], (uint32_t)5,\n                                        (uint32_t)4);\n            if (lim < npre) {\n                npre = lim;\n            }\n        }\n#ifdef R2PROBE\n        r2_npre[0] += npre;\n        r2_tot[0] += used;\n        r2_ph[0]++;\n#endif\n        nrounds = npre / (size_t)8;', 1),
    ('                                        cap_bytes[k], (uint32_t)10,\n                                        (uint32_t)4);\n            if (lim < npre) {\n                npre = lim;\n            }\n        }\n        nrounds = npre / (size_t)8;',
     '                                        cap_bytes[k], (uint32_t)10,\n                                        (uint32_t)4);\n            if (lim < npre) {\n                npre = lim;\n            }\n        }\n#ifdef R2PROBE\n        r2_npre[1] += npre;\n        r2_tot[1] += count;\n        r2_ph[1]++;\n#endif\n        nrounds = npre / (size_t)8;', 1),
]

for old, new, want in edits:
    n = src.count(old)
    assert n == want, f'anchor x{n} want x{want}: {old[:70]!r}'
    src = src.replace(old, new)

open(sys.argv[2], 'w').write(src)
print(f'probe stamped: {sys.argv[2]}')
