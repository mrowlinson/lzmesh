#!/usr/bin/env python3
"""P14-STRUCT bed3: slow/fast counters in p14_u37_try (temp copy only)."""
import sys

P = sys.argv[1]
s = open(P).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor x{s.count(old)}: {old[:70]!r}"
    s = s.replace(old, new)


rep("""    size_t w = lzmesh_u37_build(src, size, dst, dst_capacity, level);
    if (w != 0u) {
""", """    size_t w = lzmesh_u37_build(src, size, dst, dst_capacity, level);
    if (getenv("P14_SLOWLOG") != NULL)
        fprintf(stderr, "P14PATH %s\\n", w != 0u ? "fast" : "slow");
    if (w != 0u) {
""")

open(P, "w").write(s)
print("BED3-PATCH-OK")
