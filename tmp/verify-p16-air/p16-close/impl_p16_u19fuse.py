#!/usr/bin/env python3
"""p16-close candidate A: fuse u19_runs call into the per-site rescan.

The 3 HOT layout sites (u29/u30/u32, bench-reached: rig C runs=2-3/enc,
PGO graph) called u19_runs (full O(n) scan for k), gated on k, then
RE-scanned src to fill buf (bounded by k) and asserted nb==k. The
rescan alone computes k exactly when run to end; capping it at 21846
binds nb above the 21845 gate, so kk=nb reproduces the old gates on
all inputs with one scan instead of two. The 6 cold sites (wants,
emits, mn-sites) are left untouched (0 bench hits; follow-up).

Equivalence (by case on true k): k<=21845 -> loop ends pos==size,
nb==k, gates/buf/nl identical. k>21845 -> loop exits nb==21846
(cap), kk==21846>21845 -> return 0, same arm as old kk>21845.
k==21846 exactly with pos==size -> kk==21846 -> return 0, same.
buf[21846] holds nb<=21846 writes (max index 21845). nb!=kk below
is dead-by-construction (kept as witness).

Usage: python3 impl_p16_u19fuse.py <enc.c path>. Fail-loud asserts.
"""
import sys
P = sys.argv[1]
src = open(P).read()
NTOT = [0]
def rep(old, new, expect, tag):
    global src
    n = src.count(old)
    assert n == expect, "anchor %s: found %d, want %d" % (tag, n, expect)
    src = src.replace(old, new)
    NTOT[0] += 1

LOOP4 = """    nb = 0u;
    pos = 0u;
    while (pos < size && nb < KKBOUND) {
        buf[nb++] = pos;
        q = pos + 1u;
        while (q < size && src[q] == src[pos])
            q++;
        pos = q;
    }
"""
LOOP8 = LOOP4.replace("\n    ", "\n        ").replace("\n        buf", "\n            buf").replace("\n            q =", "\n            q =")
# fix inner indent precisely below instead
LOOP8 = """        nb = 0u;
        pos = 0u;
        while (pos < size && nb < KKBOUND) {
            buf[nb++] = pos;
            q = pos + 1u;
            while (q < size && src[q] == src[pos])
                q++;
            pos = q;
        }
"""

S1_OLD = ("""    kk = lzmesh_u19_runs(src, size, NULL);
    if (kk < 2u)
        return 0;
    if (kk > 21845u)
        return 0;
""" + LOOP4.replace("KKBOUND", "kk") + """    if (nb != kk)
        return 0;
""")
S1_NEW = ("""    /* P16-A: u19 rescan fuse (one scan, not two; see script). */
""" + LOOP4.replace("KKBOUND", "21846u") + """    kk = nb;
    if (kk < 2u)
        return 0;
    if (kk > 21845u)
        return 0;
    if (nb != kk)
        return 0;
""")
rep(S1_OLD, S1_NEW, 3, "S1-layouts")

open(P, "w").write(src)
print("U19FUSE-OK sites=%d" % NTOT[0])
