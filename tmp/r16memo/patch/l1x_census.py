#!/usr/bin/env python3
# l1x_census.py — L1-interaction path census (R16 bisection bed).
# usage: cp enc_<tip|mrun|mg1|mfull>.c OUT; ./l1x_census.py OUT; build loop; run; read R16L stderr.
# counts: g1_build entries + n-sum + n>=1024; u29/30/32 entries + shared-path; runs14 scans.
# shape autodetect: 3-arg want (tip/mg1) vs 4-arg (mrun/mfull).
import sys

path = sys.argv[1]
src = open(path).read()
runlike = "lzmesh_runs14_t" in src

h = '#include "lzmesh.h"'
assert src.count(h) == 1
src = src.replace(h, h + '''
#include <stdio.h>
static struct { long g1e,g1n,g1g,w29,w30,w32,w29s,w30s,w32s,scans; } R16_L;
__attribute__((destructor)) static void r16l_dump(void) {
  fprintf(stderr,"R16L g1e=%ld g1n=%ld g1g=%ld w29=%ld w30=%ld w32=%ld w29s=%ld w30s=%ld w32s=%ld scans=%ld\\n",
    R16_L.g1e,R16_L.g1n,R16_L.g1g,R16_L.w29,R16_L.w30,R16_L.w32,R16_L.w29s,R16_L.w30s,R16_L.w32s,R16_L.scans);
}''')

# --- g1_build (slice to s3_huff_ord) -----------------------------------
g0 = src.index("static int lzmesh_g1_build(")
g1 = src.index("static int lzmesh_s3_huff_ord(")
sl = src[g0:g1]
f = "    uint32_t freq[256];\n"
assert sl.count(f) == 1, ("G1F", sl.count(f))
sl = sl.replace(f, f + "    R16_L.g1e++; R16_L.g1n += (long)n; if (n >= 1024u) R16_L.g1g++;\n")
src = src[:g0] + sl + src[g1:]

# --- u29/u30/u32 entries (+ shared in run-like) --------------------------
for w, c, cs in (("u29", "w29", "w29s"), ("u30", "w30", "w30s"), ("u32", "w32", "w32s")):
    if runlike:
        d = "int lzmesh_%s_want(const uint8_t *src, size_t size, int level,\n                    const lzmesh_runs14_t *runs14) {" % w
        assert src.count(d) == 1, (w, src.count(d))
        src = src.replace(d, d + "\n    R16_L.%s++; if (runs14 != NULL) R16_L.%s++;" % (c, cs))
    else:
        d = "int lzmesh_%s_want(const uint8_t *src, size_t size, int level) {" % w
        assert src.count(d) == 1, (w, src.count(d))
        src = src.replace(d, d + "\n    R16_L.%s++;" % c)

# --- runs14 scan calls (run-like only) ------------------------------------
if runlike:
    s = "lzmesh_runs14_scan(src, size, &runs14);"
    assert src.count(s) == 1, ("SCAN", src.count(s))
    src = src.replace(s, "R16_L.scans++; " + s)

open(path, "w").write(src)
print("l1x census patched OK", "runlike" if runlike else "tiplike")
