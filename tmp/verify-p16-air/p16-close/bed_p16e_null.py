#!/usr/bin/env python3
"""p16-close rig E-NULL: skip qlink alloc+memset (qlink=NULL everywhere).
Memo ANSWER-p16-close-2 test 2, bench level (FULL-level proof routes on).
Expects 12/12 byte-ident under default env (record NULL-safe, readers
gated). Air-copy only."""
import sys
P = sys.argv[1]
src = open(P).read()
NTOT = [0]
def rep(old, new, expect=1, tag=""):
    global src
    n = src.count(old)
    assert n == expect, "anchor %s: found %d, want %d" % (tag, n, expect)
    src = src.replace(old, new)
    NTOT[0] += 1
rep("""        qlink = (uint32_t *)malloc((size > 0u ? size : 1u) *
                                   sizeof *qlink);""",
    """        qlink = NULL; /* P16E-NULL bed: skip alloc */""",
    1, "alloc")
rep("""        if (i5v == NULL || i5m == NULL || i5ts == NULL
            || qlink == NULL || ysp == NULL) {""",
    """        if (i5v == NULL || i5m == NULL || i5ts == NULL
            || ysp == NULL) {""",
    1, "check")
rep("""        memset(qlink, 0xFF, size * sizeof *qlink);""",
    """        /* P16E-NULL bed: no memset (qlink NULL) */""",
    1, "memset")
open(P, "w").write(src)
print("BED-P16E-NULL-OK anchors=%d" % NTOT[0])
