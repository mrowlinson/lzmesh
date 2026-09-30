#!/usr/bin/env python3
"""p16-close candidate A: always_inline u19_runs. Air-copy only."""
import sys
P = sys.argv[1]
src = open(P).read()
old = "unsigned lzmesh_u19_runs(const uint8_t *src, size_t size, unsigned *minr) {"
new = "__attribute__((always_inline)) unsigned lzmesh_u19_runs(const uint8_t *src, size_t size, unsigned *minr) {"
assert src.count(old) == 1, "anchor: found %d" % src.count(old)
open(P, "w").write(src.replace(old, new))
print("AI-PATCH-OK")
