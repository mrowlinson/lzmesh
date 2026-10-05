#!/usr/bin/env python3
# mk_hist.py: generate enc-hist2.c / enc-hist8.c (B-hist lane-dial arms) from base.
# 2-lane: freq+f1, x2 unroll. 8-lane: freq+f1..f7, x8 unroll (7KB extra stack noted).
# N-gate: MEASURED per-arm (land-tail, Q1b FORMAL): 2048 (2-lane) / 4096 (8-lane),
# skewed-input XOVER (hist-x.c v2, hist-x2.out). re-tuned post-generation
# (1 line/arm in enc-hist*.c; generator emits arms only, gate is base line).
# 1-lane == existing scalar path (no new code). sums-commute => bytes-identical family.
# usage: python3 mk_hist.py (run from worktree root)
SRC = "port/src/lzmesh_enc.c"

ELSE4 = """    } else {
        for (i = 0u; i < 256u; i++) {
            freq[i] = 0u;
            f1[i] = 0u;
            f2[i] = 0u;
            f3[i] = 0u;
        }
        {
            unsigned n4 = (unsigned)n, m4 = n4 & ~3u;
            for (i = 0u; i < m4; i += 4u) {
                freq[s[i]]++;
                f1[s[i + 1u]]++;
                f2[s[i + 2u]]++;
                f3[s[i + 3u]]++;
            }
            for (; i < n4; i++)
                freq[s[i]]++;
            for (i = 0u; i < 256u; i++)
                freq[i] += f1[i] + f2[i] + f3[i];
        }
    }"""

ELSE2 = """    } else {
        /* R28-FLEX6 B-hist 2-lane arm (N-gate PLACEHOLDER, Q1b pending). */
        for (i = 0u; i < 256u; i++) {
            freq[i] = 0u;
            f1[i] = 0u;
        }
        {
            unsigned n2 = (unsigned)n, m2 = n2 & ~1u;
            for (i = 0u; i < m2; i += 2u) {
                freq[s[i]]++;
                f1[s[i + 1u]]++;
            }
            for (; i < n2; i++)
                freq[s[i]]++;
            for (i = 0u; i < 256u; i++)
                freq[i] += f1[i];
        }
    }"""

ELSE8 = """    } else {
        /* R28-FLEX6 B-hist 8-lane arm (N-gate PLACEHOLDER, Q1b pending;
         * +7KB stack tables; reg-spill risk noted per flex3 drop). */
        for (i = 0u; i < 256u; i++) {
            freq[i] = 0u;
            f1[i] = 0u;
            f2[i] = 0u;
            f3[i] = 0u;
            f4[i] = 0u;
            f5[i] = 0u;
            f6[i] = 0u;
            f7[i] = 0u;
        }
        {
            unsigned n8h = (unsigned)n, m8h = n8h & ~7u;
            for (i = 0u; i < m8h; i += 8u) {
                freq[s[i]]++;
                f1[s[i + 1u]]++;
                f2[s[i + 2u]]++;
                f3[s[i + 3u]]++;
                f4[s[i + 4u]]++;
                f5[s[i + 5u]]++;
                f6[s[i + 6u]]++;
                f7[s[i + 7u]]++;
            }
            for (; i < n8h; i++)
                freq[s[i]]++;
            for (i = 0u; i < 256u; i++)
                freq[i] += f1[i] + f2[i] + f3[i] + f4[i] + f5[i] + f6[i] + f7[i];
        }
    }"""

DECL = "    uint32_t f1[256], f2[256], f3[256];"
DECL8 = "    uint32_t f1[256], f2[256], f3[256];\n    uint32_t f4[256], f5[256], f6[256], f7[256];"

src = open(SRC).read()
assert src.count(ELSE4) == 1, "ELSE4 anchor: %d" % src.count(ELSE4)
assert src.count(DECL) == 1, "DECL anchor: %d" % src.count(DECL)
open("scratch-flex6/enc-hist2.c", "w").write(src.replace(ELSE4, ELSE2))
open("scratch-flex6/enc-hist8.c", "w").write(
    src.replace(DECL, DECL8).replace(ELSE4, ELSE8))
print("wrote enc-hist2.c enc-hist8.c")
